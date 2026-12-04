#!/usr/bin/env python3
"""RustChunk Codespaces bridge runner.

Runs from a dedicated Git worktree of branch bridge/control while operating
on a separately selected project workspace (normally /workspaces/RustChunk).
Uses only the Python standard library and Git CLI.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import platform
import re
import subprocess
import sys
import time
from pathlib import Path, PurePosixPath
from typing import Any

BRANCH = "bridge/control"
QUEUE = "bridge/jobs"
CLAIMS = "bridge/claims"
RESULTS = "bridge/results"
RUNNER_VERSION = "0.1.0"
MAX_JOB_BYTES = 64 * 1024
MAX_FILE_BYTES = 512 * 1024
MAX_RESULT_BYTES = 700 * 1024
MAX_LIST_ITEMS = 1500
MAX_OUTPUT_BYTES = 160 * 1024
DEFAULT_TIMEOUT = 300
MAX_TIMEOUT = 1800

BLOCKED_PARTS = {
    ".git", ".ssh", ".gnupg", ".aws", ".azure", ".config",
    ".local", ".ci-signing", ".venv", "venv", "node_modules",
    "__pycache__", ".gradle",
}
BLOCKED_NAMES = {
    ".env", ".netrc", ".npmrc", ".pypirc", "credentials",
    "credentials.json", "secrets.json", "local.properties",
    "id_rsa", "id_ed25519", "known_hosts",
}
BLOCKED_SUFFIXES = {
    ".pem", ".key", ".p12", ".pfx", ".jks", ".keystore",
    ".mobileprovision",
}
ACTIONS = {
    "ping", "workspace_info", "git_status", "git_diff", "git_log",
    "list_files", "read_file", "write_file", "create_file", "delete_file",
    "python_tests", "gradle",
}


class BridgeError(Exception):
    pass


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat()


def run(argv: list[str], cwd: Path, timeout: int = DEFAULT_TIMEOUT,
        env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(
            argv, cwd=str(cwd), text=True, encoding="utf-8", errors="replace",
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout,
            check=False, env=env,
        )
    except subprocess.TimeoutExpired as exc:
        output = exc.stdout or ""
        if isinstance(output, bytes):
            output = output.decode("utf-8", "replace")
        raise BridgeError(f"Command timed out after {timeout}s: {' '.join(argv)}\n{output[-4000:]}") from exc
    except OSError as exc:
        raise BridgeError(f"Could not start command: {exc}") from exc


def git(cwd: Path, *args: str, timeout: int = 60) -> str:
    cp = run(["git", *args], cwd, timeout=timeout)
    if cp.returncode != 0:
        raise BridgeError(f"git {' '.join(args)} failed ({cp.returncode}):\n{cp.stdout[-8000:]}")
    return cp.stdout.strip()


def is_blocked(rel: PurePosixPath) -> bool:
    for part in rel.parts:
        low = part.lower()
        if low in BLOCKED_PARTS or low in BLOCKED_NAMES:
            return True
        if low.startswith(".env.") or low.endswith(tuple(BLOCKED_SUFFIXES)):
            return True
        if low in {"token", "token.txt", "secrets", "secret"}:
            return True
    return False


def safe_path(root: Path, value: Any, *, allow_root: bool = False) -> Path:
    if not isinstance(value, str) or not value or "\x00" in value:
        raise BridgeError("A non-empty relative path is required.")
    raw = PurePosixPath(value.replace("\\", "/"))
    if raw.is_absolute() or any(p in {"..", ""} for p in raw.parts):
        raise BridgeError("Absolute paths and parent traversal are not allowed.")
    if is_blocked(raw):
        raise BridgeError("This path is excluded from bridge access.")
    candidate = (root / Path(*raw.parts)).resolve(strict=False)
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise BridgeError("Path escapes the selected workspace.") from exc
    if candidate == root and not allow_root:
        raise BridgeError("The workspace root is not a file target.")
    # Reject symlinks in any existing path component.
    probe = root
    for part in raw.parts:
        probe = probe / part
        if probe.is_symlink():
            raise BridgeError("Symlinks are not allowed as bridge path components.")
    return candidate


def checked_git_root(workspace: Path) -> tuple[str, str]:
    root = git(workspace, "rev-parse", "--show-toplevel")
    branch = git(workspace, "branch", "--show-current")
    return root, branch


def workspace_status(workspace: Path) -> dict[str, Any]:
    root, branch = checked_git_root(workspace)
    head = git(workspace, "rev-parse", "HEAD")
    status = git(workspace, "status", "--short", "--branch")
    porcelain = git(workspace, "status", "--porcelain")
    return {
        "path": str(workspace),
        "git_root": root,
        "branch": branch,
        "head": head,
        "clean": not bool(porcelain),
        "status": status,
    }


def list_files(workspace: Path, args: dict[str, Any]) -> dict[str, Any]:
    sub = args.get("path", ".")
    if sub == ".":
        base = workspace
    else:
        base = safe_path(workspace, sub, allow_root=True)
    if not base.exists() or not base.is_dir():
        raise BridgeError("Requested directory does not exist.")
    rows: list[dict[str, Any]] = []
    for current, dirs, files in os.walk(base, topdown=True, followlinks=False):
        current_path = Path(current)
        rel_dir = PurePosixPath(current_path.relative_to(workspace).as_posix())
        dirs[:] = [
            d for d in dirs
            if not is_blocked(rel_dir / d) and not (current_path / d).is_symlink()
        ]
        for name in sorted(files):
            full = current_path / name
            rel = PurePosixPath(full.relative_to(workspace).as_posix())
            if is_blocked(rel) or full.is_symlink():
                continue
            try:
                size = full.stat().st_size
            except OSError:
                continue
            rows.append({"path": rel.as_posix(), "size": size})
            if len(rows) >= MAX_LIST_ITEMS:
                return {"items": rows, "truncated": True, "limit": MAX_LIST_ITEMS}
    return {"items": rows, "truncated": False, "count": len(rows)}


def read_file(workspace: Path, args: dict[str, Any]) -> dict[str, Any]:
    target = safe_path(workspace, args.get("path"))
    if not target.is_file():
        raise BridgeError("Requested path is not a regular file.")
    size = target.stat().st_size
    if size > MAX_FILE_BYTES:
        raise BridgeError(f"File is {size} bytes; limit is {MAX_FILE_BYTES} bytes.")
    raw = target.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise BridgeError("File is not valid UTF-8 text.") from exc
    return {
        "path": target.relative_to(workspace).as_posix(),
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": text,
    }


def write_file(workspace: Path, args: dict[str, Any], *, create_only: bool) -> dict[str, Any]:
    target = safe_path(workspace, args.get("path"))
    text = args.get("content")
    if not isinstance(text, str):
        raise BridgeError("content must be a UTF-8 string.")
    raw = text.encode("utf-8")
    if len(raw) > MAX_FILE_BYTES:
        raise BridgeError(f"Content exceeds {MAX_FILE_BYTES} bytes.")
    exists = target.exists()
    if create_only and exists:
        raise BridgeError("File already exists; use write_file to replace it.")
    if not create_only and not exists:
        raise BridgeError("File does not exist; use create_file to add it.")
    if exists and not target.is_file():
        raise BridgeError("Target is not a regular file.")
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_name(target.name + ".bridge-tmp")
    if tmp.exists():
        tmp.unlink()
    tmp.write_bytes(raw)
    tmp.replace(target)
    return {
        "path": target.relative_to(workspace).as_posix(),
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "created": not exists,
        "workspace_changes_are_uncommitted": True,
    }


def delete_file(workspace: Path, args: dict[str, Any]) -> dict[str, Any]:
    target = safe_path(workspace, args.get("path"))
    if not target.is_file() or target.is_symlink():
        raise BridgeError("Only an existing regular file can be deleted.")
    old_size = target.stat().st_size
    target.unlink()
    return {
        "path": target.relative_to(workspace).as_posix(),
        "deleted_bytes": old_size,
        "workspace_changes_are_uncommitted": True,
    }


def safe_child_env() -> dict[str, str]:
    """Environment for project tests/builds without forwarding GitHub credentials."""
    home = Path("/workspaces/.rustchunk-bridge-home")
    gradle_home = Path("/workspaces/.rustchunk-bridge-gradle-cache")
    home.mkdir(parents=True, exist_ok=True)
    gradle_home.mkdir(parents=True, exist_ok=True)
    allowed = (
        "PATH", "JAVA_HOME", "ANDROID_HOME", "ANDROID_SDK_ROOT",
        "ANDROID_NDK_HOME", "TMPDIR", "LANG", "LC_ALL", "TERM",
    )
    env = {key: os.environ[key] for key in allowed if os.environ.get(key)}
    env["HOME"] = str(home)
    env["GRADLE_USER_HOME"] = str(gradle_home)
    env["PYTHONUNBUFFERED"] = "1"
    return env


def bounded_output(text: str, limit: int = MAX_OUTPUT_BYTES) -> dict[str, Any]:
    raw = text.encode("utf-8", "replace")
    if len(raw) <= limit:
        return {"text": text, "truncated": False, "bytes": len(raw)}
    clipped = raw[:limit].decode("utf-8", "ignore")
    return {"text": clipped, "truncated": True, "bytes": len(raw), "limit": limit}


def execute(workspace: Path, job: dict[str, Any]) -> dict[str, Any]:
    action = job["action"]
    args = job.get("args", {})
    if not isinstance(args, dict):
        raise BridgeError("args must be a JSON object.")

    if action == "ping":
        return {"message": "pong", "runner_version": RUNNER_VERSION}

    if action == "workspace_info":
        root, branch = checked_git_root(workspace)
        return {
            "workspace": str(workspace),
            "git_root": root,
            "branch": branch,
            "head": git(workspace, "rev-parse", "HEAD"),
            "python": sys.version,
            "platform": platform.platform(),
        }

    if action == "git_status":
        return workspace_status(workspace)

    if action == "git_diff":
        stat = run(["git", "diff", "--stat"], workspace, timeout=60)
        diff = run(["git", "diff", "--"], workspace, timeout=60)
        if stat.returncode or diff.returncode:
            raise BridgeError((stat.stdout + "\n" + diff.stdout)[-8000:])
        return {"stat": bounded_output(stat.stdout, 20000), "diff": bounded_output(diff.stdout)}

    if action == "git_log":
        count = args.get("count", 20)
        if not isinstance(count, int) or not 1 <= count <= 100:
            raise BridgeError("count must be an integer from 1 to 100.")
        return {"log": bounded_output(git(workspace, "log", f"-{count}", "--oneline", "--decorate"), 30000)}

    if action == "list_files":
        return list_files(workspace, args)

    if action == "read_file":
        return read_file(workspace, args)

    if action == "write_file":
        return write_file(workspace, args, create_only=False)

    if action == "create_file":
        return write_file(workspace, args, create_only=True)

    if action == "delete_file":
        return delete_file(workspace, args)

    if action == "python_tests":
        start = args.get("start_dir", ".")
        test_dir = workspace if start == "." else safe_path(workspace, start, allow_root=True)
        if not test_dir.is_dir():
            raise BridgeError("Test start_dir must be a directory.")
        timeout = args.get("timeout", DEFAULT_TIMEOUT)
        if not isinstance(timeout, int):
            raise BridgeError("timeout must be an integer.")
        timeout = min(max(timeout, 1), MAX_TIMEOUT)
        cp = run([sys.executable, "-m", "unittest", "discover", "-v"], test_dir, timeout=timeout, env=safe_child_env())
        return {"returncode": cp.returncode, "passed": cp.returncode == 0,
                "output": bounded_output(cp.stdout)}

    if action == "gradle":
        wrapper = workspace / "gradlew"
        if not wrapper.is_file():
            raise BridgeError("No Gradle wrapper (gradlew) exists at the workspace root.")
        tasks = args.get("tasks")
        if not isinstance(tasks, list) or not tasks or any(
            not isinstance(t, str) or not re.fullmatch(r"[A-Za-z0-9_:.-]{1,120}", t)
            for t in tasks
        ):
            raise BridgeError("tasks must be a non-empty array of Gradle task names.")
        timeout = args.get("timeout", 900)
        if not isinstance(timeout, int):
            raise BridgeError("timeout must be an integer.")
        timeout = min(max(timeout, 1), MAX_TIMEOUT)
        cp = run([str(wrapper), "--no-daemon", *tasks], workspace, timeout=timeout, env=safe_child_env())
        return {"returncode": cp.returncode, "passed": cp.returncode == 0,
                "tasks": tasks, "output": bounded_output(cp.stdout)}

    raise BridgeError(f"Unsupported action: {action}")


def git_path_exists(repo: Path, ref: str, path: str) -> bool:
    cp = run(["git", "cat-file", "-e", f"{ref}:{path}"], repo, timeout=30)
    return cp.returncode == 0


def commit_and_push(repo: Path, relpath: str, content: str, message: str) -> None:
    target = repo / relpath
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    git(repo, "add", "--", relpath)
    cp = run(["git", "-c", "user.name=RustChunk Bridge Runner", "-c", "user.email=362100079+rustchunkedition-blip@users.noreply.github.com", "commit", "-m", message], repo, timeout=90)
    if cp.returncode != 0:
        raise BridgeError(f"Could not commit {relpath}:\n{cp.stdout[-6000:]}")
    for attempt in range(3):
        cp = run(["git", "push", "origin", f"HEAD:refs/heads/{BRANCH}"], repo, timeout=120)
        if cp.returncode == 0:
            return
        fetch = run(["git", "fetch", "origin", BRANCH], repo, timeout=120)
        if fetch.returncode != 0:
            raise BridgeError(f"Push failed and fetch retry failed:\n{cp.stdout}\n{fetch.stdout}")
        rebase = run(["git", "rebase", f"origin/{BRANCH}"], repo, timeout=120)
        if rebase.returncode != 0:
            run(["git", "rebase", "--abort"], repo, timeout=30)
            run(["git", "reset", "--hard", f"origin/{BRANCH}"], repo, timeout=60)
            raise BridgeError("Bridge branch changed concurrently; local write was not pushed. Retry after checking the branch.")
    raise BridgeError("Could not push after three attempts.")


def pull_control_branch(repo: Path) -> None:
    fetch = run(["git", "fetch", "origin", BRANCH], repo, timeout=120)
    if fetch.returncode != 0:
        raise BridgeError(f"git fetch failed:\n{fetch.stdout[-6000:]}")
    merge = run(["git", "merge", "--ff-only", f"origin/{BRANCH}"], repo, timeout=60)
    if merge.returncode != 0:
        raise BridgeError(f"Could not fast-forward bridge worktree:\n{merge.stdout[-6000:]}")


def load_remote_jobs(repo: Path) -> list[str]:
    cp = run(["git", "ls-tree", "-r", "--name-only", "HEAD", QUEUE], repo, timeout=60)
    if cp.returncode != 0:
        raise BridgeError(cp.stdout[-4000:])
    return [p for p in cp.stdout.splitlines() if p.endswith(".json")]


def read_git_text(repo: Path, path: str) -> str:
    return git(repo, "show", f"HEAD:{path}", timeout=60)


def parse_job(raw: str, expected_path: str) -> dict[str, Any]:
    if len(raw.encode("utf-8")) > MAX_JOB_BYTES:
        raise BridgeError("Job file exceeds the maximum permitted size.")
    try:
        job = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise BridgeError(f"Invalid job JSON: {exc}") from exc
    if not isinstance(job, dict):
        raise BridgeError("Job must be a JSON object.")
    job_id = job.get("id")
    if not isinstance(job_id, str) or not re.fullmatch(r"[A-Za-z0-9._-]{1,100}", job_id):
        raise BridgeError("Invalid job id.")
    if expected_path != f"{QUEUE}/{job_id}.json":
        raise BridgeError("Job ID does not match its filename.")
    action = job.get("action")
    if action not in ACTIONS:
        raise BridgeError(f"Unsupported action: {action}")
    if not isinstance(job.get("args", {}), dict):
        raise BridgeError("args must be an object.")
    job["args"] = job.get("args", {})
    return job


def process_one(repo: Path, workspace: Path, job_path: str) -> bool:
    raw = read_git_text(repo, job_path)
    job_id = Path(job_path).stem
    result_path = f"{RESULTS}/{job_id}.json"
    claim_path = f"{CLAIMS}/{job_id}.json"

    if git_path_exists(repo, "HEAD", result_path):
        return False

    if git_path_exists(repo, "HEAD", claim_path):
        result = {
            "id": job_id, "status": "interrupted",
            "finished_at": now(),
            "error": "A claim exists without a result. The runner will not repeat this job automatically.",
            "recovery": "Submit a new job with a new ID after reviewing the workspace state.",
        }
        commit_and_push(repo, result_path, json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                        f"bridge: mark interrupted job {job_id}")
        return True

    try:
        job = parse_job(raw, job_path)
    except Exception as exc:
        result = {"id": job_id, "status": "rejected", "finished_at": now(), "error": str(exc)}
        commit_and_push(repo, result_path, json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                        f"bridge: reject job {job_id}")
        return True

    claim = {"id": job_id, "claimed_at": now(), "runner_version": RUNNER_VERSION, "status": "started"}
    commit_and_push(repo, claim_path, json.dumps(claim, ensure_ascii=False, indent=2) + "\n",
                    f"bridge: claim job {job_id}")

    started = now()
    try:
        output = execute(workspace, job)
        action_status = "failed" if isinstance(output, dict) and output.get("passed") is False else "ok"
        result = {"id": job_id, "status": action_status, "started_at": started,
                  "finished_at": now(), "action": job["action"], "output": output}
    except Exception as exc:
        result = {"id": job_id, "status": "error", "started_at": started,
                  "finished_at": now(), "action": job.get("action"), "error": str(exc)}
    serialized = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if len(serialized.encode("utf-8")) > MAX_RESULT_BYTES:
        result = {"id": job_id, "status": "error", "started_at": started,
                  "finished_at": now(), "error": "Result exceeded the size limit; output was not committed."}
        serialized = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    commit_and_push(repo, result_path, serialized, f"bridge: result for {job_id}")
    print(f"[{now()}] job={job_id} status={result['status']}", flush=True)
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="RustChunk job-polling bridge runner")
    parser.add_argument("--workspace", required=True, help="Absolute path to the actual RustChunk workspace")
    parser.add_argument("--interval", type=float, default=5.0, help="Polling interval in seconds")
    parser.add_argument("--once", action="store_true", help="Process at most one available job, then exit")
    args = parser.parse_args()

    repo = Path(__file__).resolve().parents[1]
    workspace = Path(args.workspace).expanduser().resolve()
    if not workspace.is_dir():
        print(f"Workspace does not exist: {workspace}", file=sys.stderr)
        return 2
    if not (repo / ".git").exists() and not (repo / ".git").is_file():
        print("Runner must be inside a Git worktree.", file=sys.stderr)
        return 2
    branch = git(repo, "branch", "--show-current")
    if branch != BRANCH:
        print(f"Runner worktree must be on {BRANCH}; found {branch!r}.", file=sys.stderr)
        return 2
    if workspace == repo or workspace.is_relative_to(repo):
        print("Project workspace must be separate from the bridge-control worktree.", file=sys.stderr)
        return 2
    checked_git_root(workspace)
    status = git(repo, "status", "--porcelain")
    if status:
        print("Bridge worktree must be clean before starting.", file=sys.stderr)
        return 2
    if args.interval < 2 or args.interval > 300:
        print("--interval must be between 2 and 300 seconds.", file=sys.stderr)
        return 2

    print(f"RustChunk Bridge Runner {RUNNER_VERSION}", flush=True)
    print(f"bridge_worktree={repo}", flush=True)
    print(f"workspace={workspace}", flush=True)
    print(f"poll_interval={args.interval}s branch={BRANCH}", flush=True)
    print("Press Ctrl+C to stop the runner.", flush=True)

    processed = 0
    try:
        while True:
            pull_control_branch(repo)
            jobs = load_remote_jobs(repo)
            did_work = False
            for path in sorted(jobs):
                job_id = Path(path).stem
                if git_path_exists(repo, "HEAD", f"{RESULTS}/{job_id}.json"):
                    continue
                pull_control_branch(repo)
                if process_one(repo, workspace, path):
                    processed += 1
                    did_work = True
                    break
            if args.once and (did_work or not jobs):
                return 0
            time.sleep(args.interval)
    except KeyboardInterrupt:
        print("\nRunner stopped by user.", flush=True)
        return 0
    except Exception as exc:
        print(f"Runner error: {exc}", file=sys.stderr, flush=True)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
