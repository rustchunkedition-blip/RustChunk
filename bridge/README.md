# RustChunk Codespaces Bridge

This bridge uses the existing RustChunk Codespace and the existing GitHub repository. It does not create another repository, another Codespace, or another clone of the project.

## Layout

- Repository: `rustchunkedition-blip/RustChunk`
- Control branch: `bridge/control`
- Jobs: `bridge/jobs/<job-id>.json`
- Claims: `bridge/claims/<job-id>.json`
- Results: `bridge/results/<job-id>.json`
- Existing project checkout: normally `/workspaces/RustChunk` on `audit/initial-review`
- Bridge worktree: `/workspaces/RustChunk-bridge-control` on `bridge/control`

The bridge worktree is a second Git worktree in the same local clone. It has a separate working directory and branch, but shares Git objects with the project checkout. The runner runs from the bridge worktree and operates on the original project checkout passed with `--workspace`.

## One-time setup in the existing Codespace

Restart the existing RustChunk Codespace. In its terminal, run:

```bash
cd /workspaces/RustChunk
git fetch origin bridge/control
if [ -d /workspaces/RustChunk-bridge-control ]; then
  git -C /workspaces/RustChunk-bridge-control fetch origin bridge/control
  git -C /workspaces/RustChunk-bridge-control merge --ff-only origin/bridge/control
else
  git worktree add --track -b bridge/control /workspaces/RustChunk-bridge-control origin/bridge/control
fi
```

If the directory exists but the update fails, stop and inspect `git worktree list` and `git -C /workspaces/RustChunk-bridge-control status --short --branch`; do not delete a worktree or reset it blindly.

Before starting the runner, validate the bridge code and run its five unit tests from the bridge worktree (the tests are not part of the `audit/initial-review` project workspace):

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -c "import ast, pathlib; ast.parse(pathlib.Path('/workspaces/RustChunk-bridge-control/bridge/runner.py').read_text(encoding='utf-8'))"
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s /workspaces/RustChunk-bridge-control/bridge -v
```

If both commands pass, start the runner:

```bash
python3 /workspaces/RustChunk-bridge-control/bridge/runner.py \
  --workspace /workspaces/RustChunk \
  --interval 5
```

Keep the process running while ChatGPT submits jobs. Press `Ctrl+C` after the requested work is complete, then stop the Codespace from GitHub.

The runner supplies a bridge-specific identity only to its own commits. It does not change the main worktree's Git configuration.

## Job format

Create each job as a new JSON file in `bridge/jobs/` on branch `bridge/control`. The filename must be `<id>.json`, and the `id` field must match it.

```json
{
  "id": "job-20261204-0001",
  "action": "workspace_info",
  "args": {}
}
```

The runner polls every five seconds by default. It records a claim before starting an action and commits the result to `bridge/results/<id>.json`. If the process stops after the claim but before the result, the job is marked `interrupted` rather than automatically repeated. Check the workspace before submitting a retry with a new ID.

## Supported actions

- `ping`
- `workspace_info`
- `git_status`
- `git_diff`
- `git_log` with optional `count` from 1 to 100
- `list_files` with optional relative `path`
- `read_file` with relative `path`
- `write_file` to replace an existing UTF-8 file
- `create_file` to create a new UTF-8 file
- `delete_file` to delete an existing regular file
- `python_tests` with optional `start_dir` and timeout
- `gradle` with an array of Gradle task names and optional timeout

Examples:

```json
{"id":"job-0002","action":"git_status","args":{}}
{"id":"job-0003","action":"list_files","args":{"path":"."}}
{"id":"job-0004","action":"read_file","args":{"path":"AUDIT_PROTOCOL.md"}}
{"id":"job-0005","action":"python_tests","args":{"start_dir":"bridge"}}
{"id":"job-0006","action":"gradle","args":{"tasks":["tasks"]}}
```

The `python_tests` job action runs tests inside the selected project workspace. The bridge-specific unit tests are run from the bridge worktree using the commands above.

## Workspace and Git behavior

File changes from `write_file`, `create_file`, or `delete_file` occur in the existing project workspace. They remain uncommitted there. `git_status` and `git_diff` let ChatGPT inspect them. The runner commits only queue claims and results to `bridge/control`; it never commits project changes or switches the project's current branch.

## Operational notes

- Run exactly one runner process.
- The runner requires Git fetch and push access to the same RustChunk repository. This is not yet proven by the earlier read-only `git ls-remote` test; it must be confirmed by the first end-to-end job.
- Job files, claims, and results are visible to anyone who can read this public repository.
- The runner does not expose arbitrary shell execution. It provides file operations, Git diagnostics, Python unittest discovery, and explicit Gradle tasks.
- Paths are confined to the selected workspace. Parent traversal, escaping symlinks, Git internals, and common credential/config locations are rejected.
- Test and Gradle subprocesses receive a reduced environment rather than the Codespace's full environment.
- File, job, result, output, and execution-time limits are enforced.

## Verification status

Runner source, test file, and this setup guide have been committed to `bridge/control`. The bridge is not operationally verified yet. The remaining proof is to start the runner in the existing Codespace, confirm it can push a claim and result, and complete a ping plus workspace read/status round trip.

Do not start source audit IDs 0901–1000 through this bridge until the user separately authorizes that audit batch.
