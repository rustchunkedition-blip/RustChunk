# RustChunk — Starling Source Review Ledger 0026–0050

**Source pin:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976  
**Checkpoint:** 2 of 8; Global authorization = 200 files in 8 checkpoints of 25.  
**Scope:** static review only. No Starling source was copied or modified. No workflow was executed. No build, test, APK, device launch or gameplay is claimed.

## 0026 — `.github/scripts/board-sync.js`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `ea7fd44ac3978f7ee9c60d65a161150ad3ead404`
3. **Size:** 8813 bytes (pinned Git tree)
4. **Coverage:** 1–130 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Syncs a GitHub Projects v2 board with Horizon issues and pull requests, deriving Status, Owner and Phase and creating missing board items.
6. **Dependencies / cross-references:** GitHub GraphQL; ProjectV2 fields; repository issues, PRs, labels, assignees and closing references; project token.
7. **Implementation / logic:** Node.js module; paginates project/repository data, maps state to board values, retries selected transient failures, batches item creation and field updates, and preserves populated manual Owner/Phase fields.
8. **Findings:** This is administrative automation, not game runtime. It writes project items and relies on the caller's token scopes, which are not declared in this file.
9. **RustChunk relevance:** No direct game-client role; only the project-tracking pattern could be reused.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional/future; Reference; **Reason:** Minecraft-version-neutral project tooling; no 1.20.1 behavior.
11. **Target-version implications:** No action for first playable. If later adopted, inspect the calling workflow, token scopes, rate limits, retries and project permissions.
12. **Follow-up checks:** Project planning/administration only.
13. **RustChunk implementation mapping:** Test against a dummy project; restrict token scopes; test pagination, duplicate additions, rate limits and protection of manually set fields.
14. **Evidence required before adoption:** Before any reuse, test GraphQL pagination, retry/rate-limit behavior, duplicate-item prevention and preservation of manual fields against a disposable project; verify the caller's exact token scopes and file provenance.
15. **Completion state:** COMPLETE_STATIC


## 0027 — `.github/scripts/roadmap-progress.js`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `42112d4e8051ee1325bf8bc4cc15b1056cb02bfd`
3. **Size:** 3879 bytes (pinned Git tree)
4. **Coverage:** 1–62 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Recalculates a progress block in a pinned roadmap issue from ProjectV2 phase/status totals.
6. **Dependencies / cross-references:** ProjectV2 Phase/Status; GitHub GraphQL; issue #771 marker block; separate read and issue-write token objects.
7. **Implementation / logic:** Paginates board items, counts Done vs total by phase, renders bars and replaces only the text between explicit markers; retries selected GraphQL failures.
8. **Findings:** Credential separation and bounded marker-based editing are positive patterns. Project and issue numbers are upstream-specific; no run was verified.
9. **RustChunk relevance:** No direct game-client role; an administrative reference only.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional/future; Reference; **Reason:** Minecraft-version-neutral tooling.
11. **Target-version implications:** No first-milestone action. A RustChunk implementation would need its own project/issue IDs, token scopes and idempotence tests.
12. **Follow-up checks:** Project reporting only.
13. **RustChunk implementation mapping:** Test marker failure handling, token separation, pagination, issue body preservation and least-privilege permissions.
14. **Evidence required before adoption:** Before reuse, test malformed/missing marker blocks, issue-body preservation, pagination and token separation; prove the bot cannot edit text outside its designated block and review its file license.
15. **Completion state:** COMPLETE_STATIC


## 0028 — `.github/trusted-reviewers.txt`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `9f1c062025d94cd1010e8b08c03ab6c84302bf70`
3. **Size:** 1427 bytes (pinned Git tree)
4. **Coverage:** 1–15 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Defines a numeric-ID allowlist for upstream users allowed to run selected privileged issue/PR commands or bypass claim limits.
6. **Dependencies / cross-references:** GitHub numeric account IDs and logins; claim, triage and nightly selection scripts.
7. **Implementation / logic:** Line-based allowlist; numeric ID is authoritative and login is informational; a `paused` marker disables reviewer actions.
8. **Findings:** Contains real upstream identities and privilege assignments. It must not transfer authority to RustChunk or be copied as a user list.
9. **RustChunk relevance:** Only the general numeric-ID allowlist pattern may be useful.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Security-sensitive; Project-specific; **Reason:** Version-independent but identity policy is repository-specific.
11. **Target-version implications:** Do not reuse names, IDs or permissions. Any RustChunk reviewer roles require independent explicit approval.
12. **Follow-up checks:** Repository authorization boundary only.
13. **RustChunk implementation mapping:** Require verified account IDs, explicit owner approval, audit history, revocation tests and least-privilege handling before designing a RustChunk allowlist.
14. **Evidence required before adoption:** Before reuse, independently verify every numeric account ID and explicit role grant, exercise revocation and audit logging, and ensure no upstream identity or permission is copied into RustChunk.
15. **Completion state:** COMPLETE_STATIC


## 0029 — `.github/workflows/android-sdk.yml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `b340b057ae8c6665a77a0baac1d78dcd402eea82`
3. **Size:** 10043 bytes (pinned Git tree)
4. **Coverage:** 1–198 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Experiments with Android dynamic-library linking for a native-mod SDK, then builds a preview APK and selected native mods for arm64-v8a.
6. **Dependencies / cross-references:** GitHub Actions; Android SDK/build-tools/platform 36 and NDK 28.2.13676358; Rust toolchain and cargo-ndk 3.5.4; `android_native_sdk.py`; remote mod catalog and release packages; optional keystore and release token.
7. **Implementation / logic:** Compares a custom std built with `RUSTC_BOOTSTRAP`/nightly TLS flags against toolchain std; inspects ELF dependencies/TLS symbols; prepares game/mod API as dylibs; hashes game libraries before/after mod compilation; verifies remote mod SHA-256; optionally publishes a prerelease.
8. **Findings:** This is an experiment and native-mod path, not a vanilla compatibility result. The toy uses Android platform 26; APK job uses platform 36. It targets a dedicated branch/arm64. No workflow run or artifact was checked.
9. **RustChunk relevance:** Useful as an Android native-library research reference, but not reusable as-is and not proof of A22 or 1.20.1 support.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific; Optional/future; Security-review-required; **Reason:** Targets Starling's current workspace and mod ABI. The compile platform does not establish the app minimum API or A22 compatibility.
11. **Target-version implications:** Trace the actual NativeActivity/runtime path and compare with a minimal vanilla 1.20.1 client. Defer native mods; verify toolchain, NDK, dynamic loading and release permissions before reuse.
12. **Follow-up checks:** Android packaging/native shared-library boundary; optional native-mod extension.
13. **RustChunk implementation mapping:** Require reproducible ARM64 builds, ELF/TLS inspection, APK/signature/content scan, exact 1.20.1 runtime proof, A22 install/launch, and review of fetched-mod provenance, credentials and release permissions.
14. **Evidence required before adoption:** Before reuse, reproduce the Android ARM64 build, inspect ELF/TLS dependencies, verify downloaded catalog hashes and APK contents, test on the A22, verify 1.20.1 behavior, and review release-token/keystore isolation and all component licenses.
15. **Completion state:** COMPLETE_STATIC


## 0030 — `.github/workflows/android.yml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `f5a43b390b516575a01011a07c384137eeb4c361`
3. **Size:** 11403 bytes (pinned Git tree)
4. **Coverage:** 1–214 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Builds Starling APKs for four ABIs, uploads artifacts/symbols and conditionally signs/publishes releases and native-mod builds.
6. **Dependencies / cross-references:** GitHub Actions; Android build-tools 35/platform 36/NDK 28.2.13676358; JDK 25; Rust Android targets; cargo-ndk 3.5.4; keystore secrets/release environment; APK scripts; optional native mods and WASM probe.
7. **Implementation / logic:** Matrix covers arm64-v8a, armeabi-v7a, x86 and x86_64. Separates preview/debug from release signing; aggregates artifacts, visual assets and release notes; optionally builds native mods and a WASM probe.
8. **Findings:** Workflow comments claim game files are not embedded and players prepare their own copy; this has not been verified by inspecting an APK. Release safety depends on external environment/ref settings; no build/release run was checked.
9. **RustChunk relevance:** Strong Android packaging reference: ABI matrix, preview/release signing separation and artifact hygiene. Still specific to Starling and 26.3.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific; Security-review-required; **Reason:** SDK/NDK/ABI choices do not prove 1.20.1 runtime or Android 13 support on the A22.
11. **Target-version implications:** Inspect build script, lifecycle, signing and release controls. Define RustChunk API/ABI and build chain from target 1.20.1/device; never copy Starling signing secrets.
12. **Follow-up checks:** Android build/package, ABI, signing and release boundary.
13. **RustChunk implementation mapping:** Require reproducible clean builds; per-ABI validation; signature verification; APK scan proving no private/Mojang data; isolated signing keys; release environment audit; A22 install/launch and 1.20.1 gameplay/parity.
14. **Evidence required before adoption:** Require reproducible builds for every intended ABI; inspect APK contents and signatures; prove no Mojang/user data is embedded; audit release-environment permissions and signing-key isolation; install and run the 1.20.1 build on the A22.
15. **Completion state:** COMPLETE_STATIC


## 0031 — `.github/workflows/cancel-on-close.yml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `6e170f2c9398935ac9b7841e18360227159252dc`
3. **Size:** 1669 bytes (pinned Git tree)
4. **Coverage:** 1–31 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Cancels queued/running Actions checks after a pull request closes or merges.
6. **Dependencies / cross-references:** `pull_request_target`; Actions API; token with `actions: write`; PR branch and head-repository metadata.
7. **Implementation / logic:** No checkout; queries run states and cancels after filtering by both branch name and head repository, avoiding same-named branches in forks.
8. **Findings:** It uses a write-capable token but does not execute or checkout PR code; permission is narrowed to cancelling Actions runs. No execution was tested.
9. **RustChunk relevance:** An administrative security pattern, not game functionality.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Security-sensitive; Reference; **Reason:** Version-neutral GitHub workflow.
11. **Target-version implications:** Only consider if RustChunk later needs CI cleanup. Preserve the no-checkout/no-PR-code behavior and fork-aware filtering.
12. **Follow-up checks:** CI lifecycle automation only.
13. **RustChunk implementation mapping:** Test fork branch collisions, API states, permission scope, and confirm no untrusted code is checked out or evaluated.
14. **Evidence required before adoption:** Test closed/merged fork PRs with identical branch names, verify the run filter selects only that PR's runs, confirm the token can only cancel Actions runs, and prove no PR code is executed.
15. **Completion state:** COMPLETE_STATIC


## 0032 — `.github/workflows/ci.yml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `7213202a382f49e54beb53b1ecc1f643f9817cfe`
3. **Size:** 8852 bytes (pinned Git tree)
4. **Coverage:** 1–145 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Defines lint and verification CI jobs: public-tree hygiene, Python tooling tests, formatting, Clippy, Rust tests and generated API-signature checks.
6. **Dependencies / cross-references:** GitHub Actions; Python 3.12; Rust stable/rustfmt/Clippy; Cargo workspace; ALSA/udev headers; public-tree checker; telemetry setting; artifact/cache services.
7. **Implementation / logic:** Runs on push/PR/dispatch; separates lint from verify; skips Rust checks when changed paths do not require them; telemetry is disabled in tests; runner logic excludes fork PRs from self-hosted workers.
8. **Findings:** The workflow specifies checks but is not evidence they have passed. Fork-safe runner routing is visible; action references use version tags and need a deliberate supply-chain policy.
9. **RustChunk relevance:** Useful model for RustChunk automated quality checks and public-tree hygiene.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference; Security-review-required; **Reason:** Tests/builds target Starling/Horizon 26.3, not RustChunk 1.20.1.
11. **Target-version implications:** Design RustChunk CI after its minimal code and test strategy exist. Separate host/Rust/Android jobs, scan private inputs and artifacts, and adopt explicit action pinning.
12. **Follow-up checks:** Build/test gates, repository hygiene and supply-chain controls.
13. **RustChunk implementation mapping:** Require fork-safe/ephemeral runners, least privilege, pinned action SHAs or equivalent controls, successful clean CI runs, artifact/secret scans and proof private game files cannot leak.
14. **Evidence required before adoption:** Run the entire workflow from a clean checkout; inspect successful test logs and uploaded artifacts; test fork routing and token scopes; scan for secrets/private game data; establish an action-pinning and license policy.
15. **Completion state:** COMPLETE_STATIC


## 0033 — `.github/workflows/claim-command.yml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `40f162fda0a85228fb08ca97c03af24c47c8aad5`
3. **Size:** 4556 bytes (pinned Git tree)
4. **Coverage:** 1–89 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Handles `/claim` and `/unclaim` issue comments and periodically releases stale claims.
6. **Dependencies / cross-references:** Issue-comment/schedule events; GitHub issue API; trusted-reviewers list; main-branch scripts; token limited to contents read and issue writes.
7. **Implementation / logic:** Runs the command from main, never from PR code; passes comment/author as environment data; limits writes to issue metadata; scheduled job releases stale claims.
8. **Findings:** Source shows controls against PR-code execution and shell interpolation. It is issue administration, not app runtime; no command execution was tested.
9. **RustChunk relevance:** No game-client role; input/permission handling offers a general security pattern.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional/future; Security-sensitive; **Reason:** Minecraft-version-neutral contributor tooling.
11. **Target-version implications:** No first-milestone action. Any future claim bot needs independent role policy, command syntax and issue permissions.
12. **Follow-up checks:** Contributor workflow/authorization only.
13. **RustChunk implementation mapping:** Test hostile comments, bot users, fork PRs, reviewer revocation, race conditions and token scope; verify no PR code execution.
14. **Evidence required before adoption:** Test malicious issue comments, bot identities, fork PR comments, role revocation and concurrent claims; verify no PR code runs and the token has only the required issue permissions.
15. **Completion state:** COMPLETE_STATIC


## 0034 — `.github/workflows/hnmod-compat.yml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `302a055478411b770a3bcfaf69b0daf1add65a0b`
3. **Size:** 4655 bytes (pinned Git tree)
4. **Coverage:** 1–118 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Checks whether catalogued native mods still compile against a Starling commit for arm64-v8a, sharding builds and comparing against a baseline.
6. **Dependencies / cross-references:** GitHub Actions; external mod catalog/packages; Python fetch/split/summary tools; Android NDK 28.2; Rust Android target and cargo-ndk; build artifacts.
7. **Implementation / logic:** Manual/reusable workflow; downloads package inputs, builds each shard with cargo-ndk, uploads results and summarizes regressions. Declares contents-read and no secrets.
8. **Findings:** Compilation may execute mod build scripts, so the no-secrets/hosted-runner boundary matters. This is extension compatibility, not vanilla client validation; no run was checked.
9. **RustChunk relevance:** A possible later regression-test pattern for an approved mod ecosystem; unnecessary for first vanilla playability.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional/future; Security-review-required; **Reason:** Bound to Starling's current mod API and 26.3 release/ABI.
11. **Target-version implications:** Defer until vanilla 1.20.1 is stable and mod support is explicitly scoped. If used, isolate mod builds and keep secrets/private data unavailable.
12. **Follow-up checks:** Optional mod compatibility testing.
13. **RustChunk implementation mapping:** Verify catalog provenance/hash checks, ephemeral runners, no credentials/private inputs, stable baseline and reproducible results.
14. **Evidence required before adoption:** Use ephemeral, credential-free runners to compile fetched mod packages; verify catalog integrity and baseline reproducibility; audit all package licenses and confirm no player data or secrets are accessible.
15. **Completion state:** COMPLETE_STATIC


## 0035 — `.github/workflows/mod-registry.yml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `234d12588a0ec862bef43f796ead0cf125b68ef8`
3. **Size:** 1689 bytes (pinned Git tree)
4. **Coverage:** 1–40 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Runs format, Clippy and tests for the separate Horizon mod-registry workspace when relevant files change.
6. **Dependencies / cross-references:** GitHub Actions pull_request/push; `crates/horizon-mod-registry`; Rust stable/rustfmt/Clippy/Cargo; cache; `SELF_HOSTED_CI` variable.
7. **Implementation / logic:** Path-filtered job with contents-read permission; runs fmt, locked Clippy and locked tests in the registry workspace.
8. **Findings:** Runner expression may choose self-hosted while the trigger includes pull_request; the visible workflow does not explicitly exclude fork PRs. Cargo builds may execute contributor-controlled build scripts. This is a trust-boundary concern, not proof of compromise.
9. **RustChunk relevance:** Mod registry is not required for vanilla playability; only an isolated-crate CI reference.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional/future; Security-review-required; **Reason:** No direct client-version implication.
11. **Target-version implications:** Do not adopt the registry now. Any future CI must prove untrusted forks cannot access privileged self-hosted machines and build with no secrets.
12. **Follow-up checks:** Optional mod distribution/registry CI.
13. **RustChunk implementation mapping:** Test fork PR routing, inspect runner configuration/isolation, confirm no secrets or persistent sensitive workspace, and verify locked tests in a clean runner.
14. **Evidence required before adoption:** Verify fork pull requests cannot reach a persistent self-hosted runner; inspect runner isolation and cleanup; run locked fmt/Clippy/tests from a clean workspace and keep secrets/private inputs inaccessible.
15. **Completion state:** COMPLETE_STATIC


## 0036 — `.github/workflows/mojang-republish.yml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `c7eebbd37947505c017b14edf9247bc1c130ebe3`
3. **Size:** 1269 bytes (pinned Git tree)
4. **Coverage:** 1–33 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Periodically checks Mojang's public version manifest for republished pinned-version metadata and opens an issue with updated hashes/lock data.
6. **Dependencies / cross-references:** Scheduled/manual workflow; public Mojang version manifest; research-lock.json; GitHub issue API; token contents-read/issues-write.
7. **Implementation / logic:** Hourly and manual run; enabled only in the Horizon upstream repository; reads public manifest and reports changed hashes without modifying source or downloading JARs.
8. **Findings:** This is upstream input-integrity monitoring, not a 1.20.1 acquisition mechanism. No manifest execution or issue was checked.
9. **RustChunk relevance:** The manifest-change detection pattern may inform a lawful 1.20.1 preparation process.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference; Version-specific; **Reason:** Current lock data refers to Minecraft 26.3, not 1.20.1.
11. **Target-version implications:** Create a separate target-specific integrity process only after lawful input acquisition and player-owned data boundaries are defined.
12. **Follow-up checks:** Game preparation/provenance monitoring.
13. **RustChunk implementation mapping:** Verify official manifest source, distinguish republishing from version changes, validate hashes and ensure proprietary JARs/assets are not stored or uploaded.
14. **Evidence required before adoption:** Compare the reported hashes against the official public Mojang manifest; test republish vs version-change classification; verify no game JAR/assets are downloaded, stored or uploaded.
15. **Completion state:** COMPLETE_STATIC


## 0037 — `.github/workflows/native-mods.yml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `2f6da8856ea0449b842ab2936fc1721b43a8f876`
3. **Size:** 12692 bytes (pinned Git tree)
4. **Coverage:** 1–279 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Builds and publishes approved combinations of Starling native mods from issue requests or manual dispatch.
6. **Dependencies / cross-references:** GitHub issue forms/Actions; allowlisted `native-mods/` packages; Git tags; Rust/NDK/cargo-ndk; optional Azure OIDC/VM; build scripts and release API.
7. **Implementation / logic:** Validates version syntax and mod IDs against existing package directories, confirms tags, creates build matrix, compiles native libraries and publishes artifacts. Request, build, publish and VM lifecycle jobs have separated permissions.
8. **Findings:** High-trust path because mod code is compiled into game libraries. Allowlist and ID validation are visible; build job separates from issue-write/Azure OIDC jobs. VM cutoff 2026-11-21 has passed as of 2026-11-29, so the workflow's condition selects hosted runners now; this code path was not executed.
9. **RustChunk relevance:** Outside the approved vanilla first-playable boundary; retain as future security reference only.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional/future; Security-review-required; Version-specific; **Reason:** Starling's current 26.3 native-mod ABI/release process, not a 1.20.1 design.
11. **Target-version implications:** Do not implement before vanilla milestone and explicit mod scope. Any future use requires full parser, allowlist, provenance, OIDC, token, runner, signing and artifact review.
12. **Follow-up checks:** Optional mod build/release subsystem, not core vanilla client.
13. **RustChunk implementation mapping:** Require malicious-input tests, allowlist review, least-privilege tokens, isolated builds, OIDC trust validation, signed artifact provenance, per-mod license review and device validation.
14. **Evidence required before adoption:** Test hostile issue input and invalid package IDs; verify allowlist/tag provenance, OIDC trust, per-job token scopes, runner isolation, artifact signing and per-mod licensing before considering any native-mod flow.
15. **Completion state:** COMPLETE_STATIC


## 0038 — `.github/workflows/overlap-note.yml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `d52ec9e4bc3c327323c514ddc0eb53d2887119af`
3. **Size:** 1947 bytes (pinned Git tree)
4. **Coverage:** 1–43 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Adds or updates a PR comment identifying other open PRs that close the same issue or change overlapping functions.
6. **Dependencies / cross-references:** `pull_request_target`; GitHub PR API; main-branch script; git diff; token contents-read/pull-requests-write.
7. **Implementation / logic:** Checks out only main's script; fetches PR heads as objects but does not checkout their worktrees; disables hooks, external diff and textconv; writes only a comment.
8. **Findings:** Carefully avoids running untrusted PR code despite a write-capable event token. This is review automation, not runtime functionality.
9. **RustChunk relevance:** May be a safe PR-tooling reference; not needed for first playable.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional/future; Reference; Security-sensitive; **Reason:** Version-neutral GitHub automation.
11. **Target-version implications:** No first-milestone action. Preserve no-PR-code execution if a comparable RustChunk tool is ever requested.
12. **Follow-up checks:** Code review collaboration only.
13. **RustChunk implementation mapping:** Test fork PRs, diff boundary handling, disabled git hooks/external diff/textconv and exact token scope.
14. **Evidence required before adoption:** Test fork PRs and malformed diffs; confirm only main's trusted script runs, PR heads are never checked out or executed, and comments are the only write action.
15. **Completion state:** COMPLETE_STATIC


## 0039 — `.github/workflows/pack-bench.yml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `c14845fd5e652a97b6849bbcaf9c38c914c3c38b`
3. **Size:** 3372 bytes (pinned Git tree)
4. **Coverage:** 1–73 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Benchmarks resource-pack loading on a branch and compares it with a base using the same runner and benchmark program.
6. **Dependencies / cross-references:** GitHub Actions pack-bench branch pushes/manual dispatch; Rust stable; Cargo benchmark example/cache; git worktrees; telemetry disabled.
7. **Implementation / logic:** Builds benchmark on branch, fetches base, copies same benchmark source to base worktree and writes side-by-side summaries.
8. **Findings:** It executes branch code and can select a self-hosted runner when configured; event model is push/dispatch rather than pull_request, but branch/dispatcher trust and runner isolation still matter. No benchmark was run.
9. **RustChunk relevance:** A useful later performance-measurement pattern, not a first-playable source or test result.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Optional/future; Security-review-required; **Reason:** Benchmark and engine are 26.3-specific; numbers cannot be treated as 1.20.1 baseline.
11. **Target-version implications:** Only design performance benchmarking after a working RustChunk client exists; use generated inputs, controlled hardware and trusted isolated runners.
12. **Follow-up checks:** Performance/resource-pack measurement only.
13. **RustChunk implementation mapping:** Use deterministic synthetic packs, repeated runs, variance, telemetry disabled and no private inputs; restrict self-hosted runner access to trusted branches.
14. **Evidence required before adoption:** Run repeated benchmarks on controlled hardware with identical generated inputs and report variance; verify trusted branch access, runner isolation, telemetry disabled and no private game files.
15. **Completion state:** COMPLETE_STATIC


## 0040 — `.github/workflows/parity-main.yml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `a402e74e6ae40d28859a9e28e62da618a389c7b3`
3. **Size:** 3600 bytes (pinned Git tree)
4. **Coverage:** 1–76 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Runs upstream vanilla parity harnesses on main, bisects regressions and comments on the PR associated with a failing merge.
6. **Dependencies / cross-references:** Main push/dispatch; persistent self-hosted macOS runner; vanilla data/prepared resources; parity harness; Actions API and PR comment permission.
7. **Implementation / logic:** Serializes runs; uses `clean:false` and retains `.local`/target state; checks changed harnesses and bisects when needed; release tooling expects this gate.
8. **Findings:** Runs only main, not PR heads, which limits untrusted execution on a runner holding vanilla reference data. Persistent runner and local game data are high-value assets; no parity run was inspected.
9. **RustChunk relevance:** A future deterministic 1.20.1 parity gate is relevant, but its harness and data are not portable.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference; Version-specific; Security-sensitive; **Reason:** Horizon 26.3 parity baseline, not a 1.20.1 oracle.
11. **Target-version implications:** Design a separate lawful 1.20.1 reference harness after runtime architecture discovery; ensure runner/data privacy and repeatability.
12. **Follow-up checks:** Future parity/correctness testing and trusted-data boundary.
13. **RustChunk implementation mapping:** Verify runner access, cleanup and log/artifact redaction; validate harness against known 1.20.1 vanilla cases; require deterministic reruns and no proprietary data publication.
14. **Evidence required before adoption:** Validate a new vanilla 1.20.1 parity oracle with known-good cases; verify runner access and data cleanup, redact logs/artifacts, and require deterministic reruns before using parity as a release gate.
15. **Completion state:** COMPLETE_STATIC


## 0041 — `.github/workflows/pr-labels.yml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `3269d6db9150890150ba736b8034cb1fd08ba8aa`
3. **Size:** 1960 bytes (pinned Git tree)
4. **Coverage:** 1–39 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Applies pull-request kind and area labels using template fields and changed paths.
6. **Dependencies / cross-references:** `pull_request_target`; GitHub PR API; main-branch label script; token with pull-requests write.
7. **Implementation / logic:** Runs a script from main only, never checks out/runs PR code; reads event data and paths; skips title-only edits.
8. **Findings:** Fork-safe pattern for metadata-only PR automation, but labels and paths are upstream-specific.
9. **RustChunk relevance:** A review-process reference only; not needed for game runtime.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional/future; Reference; **Reason:** Minecraft-version-neutral; taxonomy depends on RustChunk architecture.
11. **Target-version implications:** Define RustChunk labels only after code layers/review rules exist.
12. **Follow-up checks:** PR review classification only.
13. **RustChunk implementation mapping:** Test hostile PR text, path matching, label permission and ensure no PR code is executed.
14. **Evidence required before adoption:** Test malicious PR body data and path patterns; verify labels are the only mutation, the main-branch script is used, and no contributor code is executed.
15. **Completion state:** COMPLETE_STATIC


## 0042 — `.github/workflows/sync-check.yml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `93b584d5e6f49d08c1acefb9920cca9587f1aff9`
3. **Size:** 9153 bytes (pinned Git tree)
4. **Coverage:** 1–239 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Temporary integration workflow for a specific Horizon sync branch; runs Python, Rust workspace and Android checks with optional Clippy and Rust tests.
6. **Dependencies / cross-references:** GitHub Actions push to sync-horizon-7/manual dispatch; Python 3.12; Rust toolchain installer; NDK 28.2; cargo-ndk 3.5.4; artifact/log and cache services; telemetry disabled.
7. **Implementation / logic:** Separates Python, host Rust and Android checks; supports full/compat/tests modes; captures summaries and uploads logs; reuses hnmod-compat workflow.
8. **Findings:** Header explicitly says temporary and delete before branch merge. Commands are definitions, not evidence of successful checks; it is for the 26.3 sync branch, not target 1.20.1.
9. **RustChunk relevance:** A temporary integration-check pattern, not a pipeline to transplant.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Temporary; Reference; Version-specific; **Reason:** Horizon/Starling current workspace; no 1.20.1 build evidence.
11. **Target-version implications:** Do not adopt. Create RustChunk validation workflow from approved test plan when code exists.
12. **Follow-up checks:** Temporary integration CI only.
13. **RustChunk implementation mapping:** Verify temporary workflow removal, runner safety, reproducible logs and no private game data in CI artifacts.
14. **Evidence required before adoption:** Run the relevant checks from a clean environment; verify the temporary workflow is removed when its sync purpose ends, artifact logs are sanitized, and no private game input reaches CI.
15. **Completion state:** COMPLETE_STATIC


## 0043 — `crates/cargo-horizon-mod/Cargo.toml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `52d772ee39446ee8e7cbb870b17e73517ee8a66c`
3. **Size:** 2171 bytes (pinned Git tree)
4. **Coverage:** 1–50 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Defines the `cargo-horizon-mod` CLI package for creating, building, running and checking Horizon content mods.
6. **Dependencies / cross-references:** Local Horizon mod/address/source/package/point-emit/surface/sign/port-pack crates; serde/JSON/TOML; HTTP; SHA-2; WASM encoder/parser; wasmtime; zip and test dependencies.
7. **Implementation / logic:** Cargo manifest with target-specific binstall metadata, package features and a broad dependency set for mod packaging and verification.
8. **Findings:** Mod tooling is optional and has a significant transitive dependency/license surface; the manifest alone does not show command semantics or Android support.
9. **RustChunk relevance:** Not needed for first vanilla playable; retain as later optional extension tooling.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional/future; Dependency-review-required; **Reason:** Current graph is tied to Starling/Horizon workspace and does not prove 1.20.1 support.
11. **Target-version implications:** No adoption now. If mod tooling is separately approved, inspect CLI source, package verification, WASM sandbox and exact dependency licenses.
12. **Follow-up checks:** Optional mod/tooling layer, not vanilla client runtime.
13. **RustChunk implementation mapping:** Require source/threat-model review, reproducible signed packages/checksums, sandbox tests, SBOM/license audit and API compatibility tests against approved version.
14. **Evidence required before adoption:** Review CLI source and threat model; test package signatures/checksums and WASM isolation; audit the full transitive dependency/license graph and test against the exact approved version/API.
15. **Completion state:** COMPLETE_STATIC


## 0044 — `crates/horizon-addresses/Cargo.toml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `ef47cc6f0ab4b0e68116a70727651e64d7239cae`
3. **Size:** 279 bytes (pinned Git tree)
4. **Coverage:** 1–10 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Defines a small crate intended to centralize built-in addresses for outside services vanilla does not contact.
6. **Dependencies / cross-references:** Workspace edition/license metadata; no dependencies in this manifest.
7. **Implementation / logic:** Manifest only; edition 2024 and workspace Rust-version inheritance.
8. **Findings:** No actual endpoint, caller or transport behavior is present in this manifest; those require source and call-site review.
9. **RustChunk relevance:** Potentially relevant to service/network boundary discovery, but insufficient evidence to decide necessity.
10. **Decision:** **Primary:** Undetermined; **Qualifiers:** Reference; Source-review-required; **Reason:** No 1.20.1 implications can be established from a manifest alone.
11. **Target-version implications:** Inspect endpoint values, call sites, data flow, user consent and offline behavior before classification.
12. **Follow-up checks:** Network/service configuration boundary.
13. **RustChunk implementation mapping:** Trace every endpoint to a caller and purpose; evaluate TLS, data collection, consent, offline mode and parity with vanilla 1.20.1.
14. **Evidence required before adoption:** Trace each actual endpoint to its caller and data flow; verify TLS, consent, offline behavior, destination ownership and compatibility with vanilla 1.20.1 before including any address.
15. **Completion state:** COMPLETE_STATIC


## 0045 — `crates/horizon-android/Cargo.toml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `b2bee86a507edeae1da4503235d227b5c2f2917c`
3. **Size:** 1969 bytes (pinned Git tree)
4. **Coverage:** 1–40 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Defines the Android native library crate and Android-only dependency surface.
6. **Dependencies / cross-references:** horizon-client; engine slots; mod API/points/render/host/package; winit 0.30.13 android-native-activity; JNI 0.21.1; audio feature.
7. **Implementation / logic:** Builds a `cdylib`; library path points to client `android_lib.rs`; Android dependencies activate only for target_os=android; describes NativeActivity/JNI entry points.
8. **Findings:** Direct evidence of a Rust NativeActivity/CDylib design with JNI and mod dependencies. Package rust-version 1.90 conflicts with root workspace rust-version 1.95 and needs reconciliation. No build was run.
9. **RustChunk relevance:** High relevance for mapping Starling Android boundary, but not proof that it runs Minecraft 1.20.1.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific; Dependency-review-required; **Reason:** Current graph is Starling/Horizon 26.3-era; Rust-version mismatch and mod/audio dependencies require review.
11. **Target-version implications:** Trace android_lib.rs, lifecycle, entry points, JNI, feature activation and exact deps; define a minimal vanilla-only RustChunk Android crate.
12. **Follow-up checks:** Android native entry, cdylib packaging and platform dependency boundary.
13. **RustChunk implementation mapping:** Require cargo metadata/build across targets, minimum API/ABI tests, lifecycle tests on A22 and proof of 1.20.1 client integration.
14. **Evidence required before adoption:** Build the Android target for chosen ABIs/API levels; trace NativeActivity/JNI lifecycle; verify minimum API, native library dependencies, audio behavior, and install/launch plus 1.20.1 gameplay on the A22.
15. **Completion state:** COMPLETE_STATIC


## 0046 — `crates/horizon-anticheat/Cargo.toml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `b6c2159e7d5fb3978e0e0b10dcf014f0e3879870`
3. **Size:** 394 bytes (pinned Git tree)
4. **Coverage:** 1–14 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Defines the dedicated-server anti-cheat settings/checks crate; description says it holds no game state.
6. **Dependencies / cross-references:** Serde derive and TOML; workspace package metadata.
7. **Implementation / logic:** Manifest with two runtime dependencies and no client platform dependencies.
8. **Findings:** Server-side facility, not Android client. Manifest does not expose rule logic or protocol compatibility.
9. **RustChunk relevance:** No first-playable client role; remains accounted for in selection.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Server-side; Reference; **Reason:** The manifest does not establish Minecraft 1.20.1 behavior.
11. **Target-version implications:** No client action. A separately authorized server scope would need source and protocol testing.
12. **Follow-up checks:** Server anti-cheat configuration only.
13. **RustChunk implementation mapping:** For any server reuse, inspect each check and settings model; test exact protocol/version and false-positive behavior.
14. **Evidence required before adoption:** Inspect server anti-cheat rules and configuration, test against the exact protocol/version with false-positive cases, and review privacy implications before any server use.
15. **Completion state:** COMPLETE_STATIC


## 0047 — `crates/horizon-assets/Cargo.toml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `e0717d87bb278a032d0f46c26d5c5965436864ff`
3. **Size:** 672 bytes (pinned Git tree)
4. **Coverage:** 1–24 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Defines version-specific decoding of Horizon models and resources.
6. **Dependencies / cross-references:** horizon-core; log; flate2 with zlib-rs/runtime_detection; serde/serde_json; zip outside WASM; miniz_oxide/png in dev dependencies.
7. **Implementation / logic:** Manifest separates ZIP dependency from WASM targets and includes compression, JSON and image-decoding libraries.
8. **Findings:** The package description expressly says version-specific decoding; the manifest alone does not identify formats or prove 1.20.1 correctness.
9. **RustChunk relevance:** Potentially relevant to resource/model loading; source and fixtures are needed.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific; Dependency-review-required; **Reason:** Current format support is not proven for Minecraft 1.20.1.
11. **Target-version implications:** Inspect parsers/codecs, version assumptions and test fixtures; compare with 1.20.1 resource formats before adapting.
12. **Follow-up checks:** Asset/resource decoding layer, candidate for further discovery only.
13. **RustChunk implementation mapping:** Require real 1.20.1 fixtures, malformed-input/fuzz tests, cross-target decoding tests and dependency provenance/license review.
14. **Evidence required before adoption:** Run resource/model decoders against representative 1.20.1 fixtures and malformed inputs; fuzz critical parsers, test non-WASM/WASM behavior, and audit codec dependency provenance/licenses.
15. **Completion state:** COMPLETE_STATIC


## 0048 — `crates/horizon-bench/Cargo.toml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `51a64f3513537d98d35c64ecc6497ce026bad731`
3. **Size:** 582 bytes (pinned Git tree)
4. **Coverage:** 1–15 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Defines benchmark-report format shared by game, launcher and upload tooling, with hardware probes on non-WASM targets.
6. **Dependencies / cross-references:** Serde/serde_json; horizon-system for non-WASM hardware probes.
7. **Implementation / logic:** Manifest separates portable report types from native probes; package uses Rust edition 2021 while root defaults to 2024.
8. **Findings:** Could inform later A22 performance measurement, but report fields and probe behavior are not present in this manifest. Not required for gameplay.
9. **RustChunk relevance:** Potential later measurement reference.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Optional/future; Version-specific; **Reason:** Horizon-specific fields/probes; no 1.20.1 results.
11. **Target-version implications:** After the game runs, inspect schema and design lightweight, privacy-preserving A22 performance measurements.
12. **Follow-up checks:** Performance instrumentation/reporting only.
13. **RustChunk implementation mapping:** Validate metric meaning, repeatability, thermal/battery effects and ensure no device IDs or personal data are uploaded.
14. **Evidence required before adoption:** Validate each report field and hardware probe against known devices; measure repeatability and thermal/battery effects; minimize data and prove no device identifiers or personal data are uploaded.
15. **Completion state:** COMPLETE_STATIC


## 0049 — `crates/horizon-bots/Cargo.toml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `5a3e5e5c7b349e7add8a4dc70b3c54f2217fc14b`
3. **Size:** 346 bytes (pinned Git tree)
4. **Coverage:** 1–14 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Defines load-test bots for Minecraft Java Edition 26.3 servers.
6. **Dependencies / cross-references:** horizon-protocol and serde_json; workspace metadata.
7. **Implementation / logic:** Small manifest links a server load-test bot to the current Horizon protocol crate.
8. **Findings:** Explicitly targets 26.3 server testing; not Android client code or a 1.20.1 protocol test.
9. **RustChunk relevance:** No first-playable Android requirement.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Server-side; Version-specific; Optional/future; **Reason:** Explicit 26.3; no 1.20.1 protocol evidence.
11. **Target-version implications:** No current adoption. A separately approved server/test scope would require protocol adaptation.
12. **Follow-up checks:** Server load/performance tests only.
13. **RustChunk implementation mapping:** If considered later, validate protocol compatibility and load behavior against 1.20.1 server fixtures; do not treat bot tests as client gameplay tests.
14. **Evidence required before adoption:** Only consider after an explicit server/test scope; validate bot protocol against 1.20.1 server fixtures and distinguish server load results from Android client compatibility/gameplay tests.
15. **Completion state:** COMPLETE_STATIC


## 0050 — `crates/horizon-chat-filter/Cargo.toml`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `2b23cc344f762ec99c36fbc8814a6796de8c67d7`
3. **Size:** 548 bytes (pinned Git tree)
4. **Coverage:** 1–17 EOF; complete single-range read; returned SHA matched the pinned tree and frozen selection.
5. **Purpose:** Defines dedicated-server chat-filter settings, matching and mute data; description says it has no game state.
6. **Dependencies / cross-references:** horizon-server-files; serde derive/JSON and TOML; workspace lints.
7. **Implementation / logic:** Manifest establishes a server-side filter/config crate; actual matcher and list behavior are in source files not reviewed here.
8. **Findings:** Server moderation feature, not vanilla Android client runtime. Manifest does not show list provenance or matching semantics.
9. **RustChunk relevance:** No direct first-playable client role; retain in inventory but not a client architecture pillar.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Server-side; Reference; **Reason:** No 1.20.1 behavior established by this manifest.
11. **Target-version implications:** No client action. If server/moderation scope is later approved, inspect matcher, list provenance, language coverage and false-positive handling.
12. **Follow-up checks:** Server moderation/config boundary only.
13. **RustChunk implementation mapping:** Audit list provenance/licenses, language coverage, false positives, privacy and protocol/version test cases before server reuse.
14. **Evidence required before adoption:** Audit filter-list provenance/licenses and supported languages; test false positives, evasion, privacy and protocol behavior against the exact server version before any server-side reuse.
15. **Completion state:** COMPLETE_STATIC



## Checkpoint summary
- 25 unique source files; IDs 0026–0050; one 15-field record per file.
- All paths, blob SHAs and byte sizes match the frozen TSV and pinned Starling tree.
- Every file was read completely through EOF. The longest file is 279 logical lines; all fit within a single range capped at 400 lines.
- COMPLETE_STATIC denotes documentary/static inspection only. No workflow was executed, no build/test/device/gameplay result is claimed, no license clearance is granted and no architecture pillar or implementation is approved.
- Cumulative progress: 50/200 selected files COMPLETE_STATIC; 150 selected files remain UNREVIEWED. The 11,527 blobs outside the 200-file authorization remain queued in the master inventory.