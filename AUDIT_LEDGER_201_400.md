# RustChunk — 200-Record Source Review Ledger (IDs 0201–0400)

Source: `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
Pinned tree: `6acb102d50d80693b093ea955441659e2e438a09`
Completed grant: 100 source files, IDs 0201–0300; all four checkpoints PASS.
Active grant: 100 source files, IDs 0301–0400; user-issued 2026-11-29.
Branch: `audit/initial-review`; main is read-only during this stage.
Previous selection: `STARLING_REVIEW_SELECTION_0201_0300.tsv` (IDs 0201–0300, complete).
Active selection order: `STARLING_REVIEW_SELECTION_0301_0400.tsv`.
This single Ledger covers the full 200-ID window 0201–0400. IDs 0201–0300 are complete; the active grant authorizes IDs 0301–0400 (second half). Append completed records in 25-file checkpoints; do not reset IDs or inspect beyond the active grant.

## 0201 — `crates/horizon-game/build.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `a809ee5fef749fc59afc70ee4b7aab67c87822a3`
3. **Size:** 238 bytes (pinned Git tree)
4. **Coverage:** 1–8 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Windows-only build script delegates executable icon and stack resource configuration.
6. **Dependencies / cross-references:** packaging/windows/exe.rs and the horizon-client build target.
7. **Implementation / logic:** Invokes windows_exe::resources for horizon-client; no Android code path.
8. **Findings:** Platform-specific build resource only; applying this script to Android would be incorrect. The actual resource implementation is outside this selected file.
9. **RustChunk relevance:** No direct Android runtime relevance; documents platform separation.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Desktop-only, Build-tooling, Version-specific; **Reason:** Keep Windows executable resources isolated from Android packaging.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Confirm Android target never executes Windows resource setup; design an independent Android manifest/NDK pipeline.
13. **RustChunk implementation mapping:** Do not port. Retain only as a platform-boundary example.
14. **Evidence required before adoption:** Inspect the delegated Windows resource helper and target-specific build configuration before any desktop reuse.
15. **Completion state:** COMPLETE_STATIC

## 0202 — `crates/horizon-game/src/lib.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `4b9cb3ab4ae6a2ca260ac8dba111a0917a3b6631`
3. **Size:** 1556 bytes (pinned Git tree)
4. **Coverage:** 1–36 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Defines the game-facing executable entry API and startup sequence shared by platform launchers.
6. **Dependencies / cross-references:** horizon_guest_stack, horizon_mod_package, horizon_mod_host, horizon_client::entry, and platform hook registration.
7. **Implementation / logic:** Exports game identity; prepares the main thread stack; exits early for compile-child requests; prepares client startup; retains capability metadata; then transfers control to mod-host main_with.
8. **Findings:** The API assumes Horizon's guest-stack and mod-host architecture. Startup side effects and hook registration order are significant; no Android-specific runtime adapter is present.
9. **RustChunk relevance:** Useful architecture reference for separating platform registration, client preparation and runtime entry.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Startup-sequencing, Version-specific, Mod-host-dependent; **Reason:** The separation is reusable, but Horizon mod host and its entry ABI are not RustChunk's approved Vanilla runtime.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Define RustChunk's minimal no-mod bootstrap; verify startup failure handling, one-time initialization, lifecycle and clean shutdown.
13. **RustChunk implementation mapping:** Build a RustChunk-owned entry API around the chosen Android runtime and 1.20.1 client; omit mod-host capability machinery for Vanilla.
14. **Evidence required before adoption:** Trace all called entry functions and hook ordering; verify the matching 1.20.1 client architecture and dependency licenses.
15. **Completion state:** COMPLETE_STATIC

## 0203 — `crates/horizon-game/src/main.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `0f61f26c1a3e7c41a45c2adc7bb95fa2788eaae3`
3. **Size:** 509 bytes (pinned Git tree)
4. **Coverage:** 1–13 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Implements the native horizon-client executable's minimal main function.
6. **Dependencies / cross-references:** horizon_guest_stack::prepare_main and horizon_game::main; retains game identity for launcher import detection.
7. **Implementation / logic:** Prepares the executable main-thread stack, keeps the game identity symbol alive, then delegates to the shared game entry.
8. **Findings:** Directly inherits Horizon 26.3 startup and platform/mod-host assumptions; this is not an Android NativeActivity entry point.
9. **RustChunk relevance:** Useful example of a thin executable wrapper and linker-retained identity symbol.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Startup-sequencing, Version-specific; **Reason:** A thin launcher wrapper is portable in concept, not in the underlying startup dependencies.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Confirm RustChunk's launcher symbol/metadata contract and thread-stack requirements on Android ABIs.
13. **RustChunk implementation mapping:** Keep platform entry thin, but replace Horizon symbol and stack setup with RustChunk-owned Android/JNI bootstrap.
14. **Evidence required before adoption:** Verify linker symbol retention and startup contract on each supported Android ABI; compare against 1.20.1.
15. **Completion state:** COMPLETE_STATIC

## 0204 — `crates/horizon-game/tests/busy_launch.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `e7bdcdfe822b358b37a91cbd88e1a62eac38e4cc`
3. **Size:** 2360 bytes (pinned Git tree)
4. **Coverage:** 1–57 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Daily integration test that malformed command-line usage is rejected before a managed-install exclusive lock blocks execution.
6. **Dependencies / cross-references:** Real built horizon-client binary, temp filesystem layout, runtime lease registry and process exit/stderr behavior.
7. **Implementation / logic:** Copies the executable into a managed install, holds an exclusive lease, runs invalid/blocked options and checks status, diagnostics and absence of crash reports.
8. **Findings:** The test is marked ignore=daily, so ordinary cargo test does not run it. It depends on a built executable and host process/filesystem semantics.
9. **RustChunk relevance:** Useful test scenario for launcher lock/usage precedence, but not Android runtime implementation.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Test-only, Build-dependent, Version-specific; **Reason:** The test captures a valuable failure-ordering invariant; its harness is desktop/process-specific.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Create a RustChunk test for invalid options before lease acquisition; make daily coverage explicit in CI and test Android-specific lock semantics separately.
13. **RustChunk implementation mapping:** Port the invariant, not the process-copy/managed-install harness.
14. **Evidence required before adoption:** Run explicitly in a controlled CI job; verify test binary path, lock ownership and cleanup behavior.
15. **Completion state:** COMPLETE_STATIC

## 0205 — `crates/horizon-game/tests/compile_child.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `f4dbb43277dedfd81601f999da48bdcf465719d9`
3. **Size:** 754 bytes (pinned Git tree)
4. **Coverage:** 1–20 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Daily integration test for malformed hidden WASM compiler-child requests.
6. **Dependencies / cross-references:** Real horizon-client executable, hidden --compile-wasm-module option, temp working directory and process status.
7. **Implementation / logic:** Runs missing/short/extra argument variants with a cleared environment and asserts exit code 1 and no filesystem writes.
8. **Findings:** Marked ignore=daily; it is not default test coverage. WASM compiler-child behavior is Horizon/mod-package specific.
9. **RustChunk relevance:** Only relevant if RustChunk later adopts a WASM mod compiler or similar child process protocol.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Mod-only, Build-dependent, Version-specific; **Reason:** The approved first milestone is Vanilla without a mod compiler.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Do not add a WASM child process to the Vanilla path. If later approved, define a strict argument schema and test no-write failure paths.
13. **RustChunk implementation mapping:** Exclude from first milestone.
14. **Evidence required before adoption:** No adoption; if scope changes, inspect compiler child implementation and run all malformed-request cases.
15. **Completion state:** COMPLETE_STATIC

## 0206 — `crates/horizon-game/tests/dedicated_walk.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `656851000fe9a414562d2c6a1dc6d950ae7bf3ef`
3. **Size:** 10096 bytes (pinned Git tree)
4. **Coverage:** 1–261 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Daily end-to-end test of a real dedicated server and offline protocol bot moving through freshly generated terrain while gravity blocks tick.
6. **Dependencies / cross-references:** Built horizon-client, prepared 26.3 resources, local TCP protocol stack, server properties, stdin console and generated world.
7. **Implementation / logic:** Starts a local dedicated server, logs in an offline bot, acknowledges configuration/teleports/chunk batches, walks for 20 seconds and summons falling sand; RAII wrapper kills and reaps server.
8. **Findings:** Marked ignore=daily. If items.json is absent, the test returns successfully without starting a server, creating a possible green-but-unexecuted result. Requires real resources and process/network timing.
9. **RustChunk relevance:** Strong integration-test pattern for protocol login, chunk delivery, ticking and worldgen; dedicated server is not the Android client milestone.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Test-only, High-relevance, Resource-dependent, Version-specific; **Reason:** Reuse selected end-to-end assertions only if RustChunk later needs server-side or protocol integration coverage.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Make missing resources an explicit skipped status rather than success; add bounded startup/shutdown diagnostics and a client-side Android smoke test.
13. **RustChunk implementation mapping:** Do not port server runtime into the Android client. Adapt protocol bot/world tick test ideas to an isolated test target.
14. **Evidence required before adoption:** Run only with pinned resources and explicit daily CI; verify startup log, at least 200 moves, process remains alive and cleanup works.
15. **Completion state:** COMPLETE_STATIC

## 0207 — `crates/horizon-game/tests/launch_api.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `aa100f7947a739e76283b9627378658fe8c560dd`
3. **Size:** 6683 bytes (pinned Git tree)
4. **Coverage:** 1–183 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Daily executable-level tests for Launch API output, switch parsing, refusal statuses and crash-report paths.
6. **Dependencies / cross-references:** Real horizon-client process, temp directories, environment overrides, launch API JSON and Unix domain socket constraints.
7. **Implementation / logic:** Creates predictable per-process scratch paths, runs help/API/error cases and checks output, exit codes, paths and side effects.
8. **Findings:** All tests are ignore=daily. scratch() removes a predictable temp path containing the process ID before recreating it; concurrent or stale-path collisions could delete another test's data. No isolation/ownership token is used.
9. **RustChunk relevance:** Useful launcher API and failure-contract test matrix.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Test-only, Filesystem-risk, Build-dependent, Version-specific; **Reason:** The assertions are useful, but the temp-directory lifecycle and host-only harness need hardening.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Use tempfile::tempdir or a securely created unique directory; never recursively remove a predictable shared temp path. Ensure daily tests are run in CI.
13. **RustChunk implementation mapping:** Rebuild a RustChunk-owned launch API schema and process-level tests; separate Android intent/deep-link behavior.
14. **Evidence required before adoption:** Run in isolated CI with concurrent tests and verify cleanup cannot cross directory boundaries.
15. **Completion state:** COMPLETE_STATIC

## 0208 — `crates/horizon-core/src/biome.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `b316c59ced6fb7b88dc72e43437d9f36293b38c1`
3. **Size:** 12313 bytes (pinned Git tree)
4. **Coverage:** 1–304 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Implements 26.3 block-to-quart biome selection, obfuscated biome seed handling and eight-corner jitter.
6. **Dependencies / cross-references:** BlockPos, specialized SHA-256 seed transform in seed_hash.rs, Java-compatible coordinate wrapping and signed 64-bit mixing.
7. **Implementation / logic:** Converts block coordinates to quart coordinates, derives jitter via an optimized shared-prefix mix, chooses the nearest of eight corners with strict tie ordering; also exposes corner jitter selection and direct noise-quart lookups.
8. **Findings:** The source explicitly targets Java 26.3. Its seed obfuscation and biome zoom algorithm must not be assumed equal to 1.20.1. Both exhaustive parity tests are ignore=daily.
9. **RustChunk relevance:** High-value worldgen reference; biome selection affects terrain/climate behavior.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Worldgen, Version-specific, Daily-test-only; **Reason:** The algorithmic structure is relevant, but the target-version seed and zoom rules require a fresh 1.20.1 oracle.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Compare against the exact 1.20.1 BiomeManager/seed code, run the ignored differential tests, and add edge-coordinate/tie tests to default CI.
13. **RustChunk implementation mapping:** Implement a RustChunk 1.20.1 biome zoom only after version-specific parity; do not copy the 26.3 seed transform.
14. **Evidence required before adoption:** Use pinned 1.20.1 server/JAR reference vectors across seeds, negative coordinates and i32 extremes.
15. **Completion state:** COMPLETE_STATIC

## 0209 — `crates/horizon-core/src/biome/seed_hash.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `e88d67ae1ddc37507f074f3498bd0763ff3b901b`
3. **Size:** 2780 bytes (pinned Git tree)
4. **Coverage:** 1–66 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Computes SHA-256 of the little-endian eight-byte world seed and returns the first digest bytes as a little-endian signed long.
6. **Dependencies / cross-references:** BiomeZoom::obfuscate_seed; fixed SHA-256 constants and one-block message padding.
7. **Implementation / logic:** Specializes SHA-256 to a single 64-byte block containing the 8-byte seed, padding bit and 64-bit length; performs all 64 rounds and truncates the first eight digest bytes.
8. **Findings:** This is a specialized compatibility transform, not a general cryptographic API. The file has no local tests; correctness depends on caller-level reference vectors. It may be 26.3-specific.
9. **RustChunk relevance:** Potential worldgen seed compatibility dependency.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Worldgen, Version-specific, Cryptographic-primitive; **Reason:** Only the seed transform concept is relevant; 1.20.1 may use a different derivation.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Verify against authoritative 1.20.1 vectors and standard SHA-256 test vectors; keep private and avoid reuse for security-sensitive cryptography.
13. **RustChunk implementation mapping:** Use a standard vetted SHA-256 implementation or an explicitly parity-tested small helper only if 1.20.1 requires this exact transform.
14. **Evidence required before adoption:** Differentially verify byte order, digest truncation and signed conversion for zero, negative and extreme seeds.
15. **Completion state:** COMPLETE_STATIC

## 0210 — `crates/horizon-core/src/density/graph/compiler.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `253571c56e7856710e4d25fb6a97a8e05c8ce5f3`
3. **Size:** 20204 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–503 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Optimizes and compiles immutable density graph definitions into reusable sampler objects.
6. **Dependencies / cross-references:** DensityGraph, seeded noise context, sampler implementations, cache nodes, interval/range analysis and per-worker SamplerContext.
7. **Implementation / logic:** Caches compiled samplers by FunctionId, prepares cache nodes, rewrites child references, slices uniform axes, specializes arithmetic/noise/spline/interval operations and binds interpolation/surface samplers.
8. **Findings:** The compiler is explicitly tied to the incomplete 26.3 density implementation. It depends on graph depth/cycle invariants and a seeded context; cache identity is compiler-instance scoped. No 1.20.1 codec or full worldgen integration is shown.
9. **RustChunk relevance:** High-relevance architecture for data-driven terrain density evaluation and caching.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Worldgen, Performance-sensitive, Version-specific, Incomplete; **Reason:** Compilation/optimization boundaries are reusable, but node inventory and exact math must match 1.20.1.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Add 1.20.1 graph codec coverage, malformed graph/depth tests, cache isolation tests, multi-worker determinism and benchmark against scalar reference.
13. **RustChunk implementation mapping:** Build RustChunk's own typed density graph and compiler with 1.20.1 nodes; retain per-worker cache contexts and prove optimization parity.
14. **Evidence required before adoption:** Compare every compiled node against an unoptimized evaluator and 1.20.1 server vectors; verify cache IDs and compiler isolation.
15. **Completion state:** COMPLETE_STATIC

## 0211 — `crates/horizon-core/src/density/graph/mod.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `5ef38e91ca2ee0cdda93db3058369d2591f67c41`
3. **Size:** 27096 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–780 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Defines density graph node types, identity/interning, range and axis analysis, holders and noise/function registries.
6. **Dependencies / cross-references:** Core density samplers, spline and interval types, seeded noise registration, Axis and world fields.
7. **Implementation / logic:** Stores immutable node entries, canonicalizes child IDs, tracks Java-like equality/hash variants, rejects unknown references and depth above 256, registers named functions/noises and derives domain-axis masks/ranges.
8. **Findings:** Module comments explicitly say serialized codecs and remaining function kinds are pending. register_noise/register_function document canonical namespaced identifiers but do not validate identifier syntax here. Graph semantics are 26.3-specific.
9. **RustChunk relevance:** Central architecture reference for data-driven worldgen.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Worldgen, Incomplete, Version-specific; **Reason:** Useful graph model, but incomplete codecs and unchecked registry names prevent direct adoption.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Implement strict identifier validation at registration, serialized codec and all 1.20.1 node kinds; fuzz graph depth, equality/hash, reference and range cases.
13. **RustChunk implementation mapping:** Use as a design reference; define a complete RustChunk 1.20.1 density registry and codec before worldgen integration.
14. **Evidence required before adoption:** Test graph construction and interning against Java equality/hash behavior, then compare all graph/range/axis outputs to 1.20.1.
15. **Completion state:** COMPLETE_STATIC

## 0212 — `crates/horizon-core/src/density/mod.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `7338e1c74e13072f4cffb14bab19996376043a90`
3. **Size:** 19196 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–560 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Provides scalar and bulk density samplers, evaluation contexts, sparse-Y masks, interpolation captures and gradient/noise samplers.
6. **Dependencies / cross-references:** DensityVolume, Noise, Axis, world fields, cache, slice, interpolation and terrain-noise modules.
7. **Implementation / logic:** Defines sample_value/sample_volume/sample_needed APIs; reuses worker-local scratch buffers, tracks per-context cache/lattice data, validates output buffers and implements optimized constant, gradient, noise and shifted-noise sampling.
8. **Findings:** GradientSampler::new divides by period even when from==to; repeating modes reject zero period only at compute time, while ClampToEdge can produce NaN/inf factors. `read_needed` masks and exact buffer contracts need careful validation.
9. **RustChunk relevance:** Very high relevance to mobile worldgen CPU and allocation behavior.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Performance-sensitive, Numerical-edge-risk, Version-specific; **Reason:** The per-worker context and bulk-evaluation model is valuable; numerical edge contracts need explicit validation.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Add zero-period tests for every tiling mode, mask sizes/overflow tests, scratch reset/reuse tests and bitwise scalar-vs-bulk parity.
13. **RustChunk implementation mapping:** Port the sampler interface and worker-local scratch concept only after mapping every sampler to 1.20.1 math.
14. **Evidence required before adoption:** Run differential numerical vectors, sparse/full mask comparisons, malformed volume dimensions and concurrent worker isolation.
15. **Completion state:** COMPLETE_STATIC

## 0213 — `crates/horizon-core/src/density/terrain_noise.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `908a0657621a80f10f7e2ddfdfb0a535cfe5bba9`
3. **Size:** 7260 bytes (pinned Git tree)
4. **Coverage:** 1–220 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Builds legacy blended terrain noise, shift-noise variants, distance samplers and bounded FBM stacks.
6. **Dependencies / cross-references:** NoiseStack, SmearedPerlinNoise, RandomSource, DensitySampler and Interval.
7. **Implementation / logic:** Creates three FBM stacks for min/max/main blended noise, scales and blends them, computes range estimates, caps legacy octave work at 4096 and supports Euclidean/Manhattan/Chebyshev distance.
8. **Findings:** BlendedNoise::compile divides by xz_factor/y_factor and create_fbm_set divides by y_factor without local nonzero/finite validation; safety depends on upstream codec constraints. Parameters and octave semantics are version-bound.
9. **RustChunk relevance:** High-value world-generation math and deterministic random-consumption reference.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Worldgen, Numerical-edge-risk, Version-specific; **Reason:** Useful implementation shape, but parameter validation and 1.20.1 parity must be proven.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Validate zero, negative, NaN and infinite scale/factor inputs before noise construction; compare FBM random draw order and output against 1.20.1.
13. **RustChunk implementation mapping:** Reimplement 1.20.1 blended-noise definitions and reject invalid scale/factor data at decode time.
14. **Evidence required before adoption:** Differentially compare random state after construction, range bounds and sampled output over edge seeds/parameters.
15. **Completion state:** COMPLETE_STATIC

## 0214 — `crates/horizon-core/src/dimension.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `0b95d0fca85897035ed8dccc64f64066a0e09113`
3. **Size:** 815 bytes (pinned Git tree)
4. **Coverage:** 1–31 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Maps the three vanilla dimensions and arbitrary custom level keys to a Dimension enum.
6. **Dependencies / cross-references:** LevelKey constants and Block/World level identity.
7. **Implementation / logic:** Returns canonical keys for Overworld/Nether/End and preserves other keys as Custom; reverse mapping is based on exact LevelKey constants.
8. **Findings:** Small value mapping; custom dimensions are represented by key identity and do not establish loader support for custom dimensions.
9. **RustChunk relevance:** Useful domain model for world/dimension selection.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Core-model, Version-specific; **Reason:** The simple mapping is portable, but the exact dimension registry and custom-dimension behavior must match 1.20.1.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Verify level key constants, dimension types, height bounds and custom-dimension handling against 1.20.1.
13. **RustChunk implementation mapping:** Use a RustChunk dimension key wrapper tied to the 1.20.1 registry; do not infer mod/custom-dimension support.
14. **Evidence required before adoption:** Compare all vanilla dimension keys and unknown registry keys against 1.20.1.
15. **Completion state:** COMPLETE_STATIC

## 0215 — `crates/horizon-core/src/game_mode.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `3bcb433ed3e1c5d5bcee05b4fab031ad8a910118`
3. **Size:** 2424 bytes (pinned Git tree)
4. **Coverage:** 1–81 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Defines the four vanilla player game modes and their numeric IDs and canonical names.
6. **Dependencies / cross-references:** Command parsing, player/game state and GameType protocol mapping.
7. **Implementation / logic:** Provides fixed ALL ordering, id(), from_id(), name() and exact from_name() lookup; unit tests cover IDs and invalid inputs.
8. **Findings:** No dynamic registry or custom mode support; this matches the fixed four vanilla modes but not mod extensions.
9. **RustChunk relevance:** Directly relevant to player state and protocol serialization.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Core-model, Gameplay, Version-specific; **Reason:** The enum is simple and portable if 1.20.1 IDs/names match.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Verify packet/game-state mapping and command parser case sensitivity against 1.20.1.
13. **RustChunk implementation mapping:** Implement the four vanilla modes with 1.20.1 IDs; keep modded extensions outside first milestone.
14. **Evidence required before adoption:** Cross-check Java GameType constants and clientbound game-event/abilities handling.
15. **Completion state:** COMPLETE_STATIC

## 0216 — `crates/horizon-core/src/geometry/mod.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `f0dda7aeb85400b79dea3e7647151ee463ad2f18`
3. **Size:** 23364 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–764 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Defines double-precision vectors, AABBs, axes/directions, ray clipping and Java-compatible floating-point helpers.
6. **Dependencies / cross-references:** BlockPos, trig helpers, VoxelShape, block traversal and movement.
7. **Implementation / logic:** Implements vector arithmetic/rotation, AABB construction/intersection/containment/raycast, Java min/max semantics, saturating floor-to-i32 and next-up/down helpers.
8. **Findings:** Core math is exact-operation-order sensitive. Vec3::rotation divides by length without a zero-vector special case; extreme/NaN coordinates propagate. These may match vanilla but require oracle vectors. File comments and tests are 26.3-oriented.
9. **RustChunk relevance:** Very high relevance to entity movement, picking, collision and simulation.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Numerical-edge-risk, Version-specific; **Reason:** Core geometric primitives are reusable only after exact 1.20.1 behavior is verified.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Compare zero vectors, signed zero, NaNs, infinities, i32 bounds, AABB face ties and ray clipping against 1.20.1; profile on ARM64.
13. **RustChunk implementation mapping:** Create a RustChunk geometry layer with a single documented float/coordinate contract; do not reuse 26.3 constants blindly.
14. **Evidence required before adoption:** Differential tests against 1.20.1 for all public operations and randomized boundary cases; run ARM64 benchmarks.
15. **Completion state:** COMPLETE_STATIC

## 0217 — `crates/horizon-core/src/geometry/movement.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `21ed18302ce729502c4a02075f2f77970f2dce22`
3. **Size:** 20319 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–554 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Implements entity collision movement, step-up resolution and a no-allocation full-block collider.
6. **Dependencies / cross-references:** AABB, Axis, VoxelShape, collider providers and world/entity query ordering.
7. **Implementation / logic:** Resolves Y-first and magnitude-dependent horizontal movement, computes step candidates, performs up to two collider queries, supports fallible providers and specializes full-block collision as MovedBlock.
8. **Findings:** Caller must supply vanilla-equivalent entity/block/world-border shapes and side effects. Provider failure does not roll back prior query side effects. A non-ignored test performs 2,000,000 iterations, which may be expensive in default CI and especially on mobile.
9. **RustChunk relevance:** Very high relevance to playable movement and mobile CPU cost.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Performance-sensitive, Integration-boundary, Test-cost-risk, Version-specific; **Reason:** Movement algorithm and specialized collider are valuable, but the caller contract and test cost need explicit handling.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Differentially test block/entity/world-border query order, step-up, zero/signed-zero, provider errors and 2M-loop runtime; move stress test to a controlled slow suite if needed.
13. **RustChunk implementation mapping:** Port movement only with a complete 1.20.1 collider provider and side-effect adapter; retain a scalar reference for MovedBlock.
14. **Evidence required before adoption:** Compare against 1.20.1 Entity.collide/Shapes.collide for deterministic randomized boundary inputs and real movement scenarios.
15. **Completion state:** COMPLETE_STATIC

## 0218 — `crates/horizon-core/src/identifier.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `04c7f371cc22e10a64b1a38ee7b94c7b6e8a0da0`
3. **Size:** 4960 bytes (pinned Git tree)
4. **Coverage:** 1–159 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Implements validated resource identifiers, Java hash semantics and path-first ordering.
6. **Dependencies / cross-references:** JavaKey/Java hash maps, registries, resource paths and namespaced IDs.
7. **Implementation / logic:** Stores namespace/path in shared Arc data, precomputes Java-style hash, parses namespaced or default minecraft identifiers, and orders by path then namespace.
8. **Findings:** from_parts permits empty namespace and empty path; parse_namespaced rejects empty pieces but parse can still reach from_parts with an empty path. Confirm whether these empty identifiers are legal in 1.20.1 before using as registry keys.
9. **RustChunk relevance:** Directly relevant to resource lookup and registry identity.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Registry-boundary, Validation-edge-risk, Version-specific; **Reason:** The hashing/order model is useful, but empty-component validation needs a target-version decision.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Add tests for empty namespace/path, multiple colons, Unicode, slash rules and exact Java hash/ordering.
13. **RustChunk implementation mapping:** Build RustChunk identifiers with explicit 1.20.1 validity rules and a stable JavaKey-compatible hash.
14. **Evidence required before adoption:** Compare parser acceptance/rejection, equality, hashCode and comparator order with 1.20.1 ResourceLocation.
15. **Completion state:** COMPLETE_STATIC

## 0219 — `crates/horizon-core/src/json_nbt.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `433a861137eca7f7d120f4eeb4529c8bc8330bbe`
3. **Size:** 26506 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–693 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Converts JSON metadata to/from NBT iteratively with depth limits and explicit representation refusals.
6. **Dependencies / cross-references:** serde_json Value/Number, Tag/Compound/JavaString and Java numeric string formatting.
7. **Implementation / logic:** Preflights nested nulls/depth, builds and converts trees with explicit work stacks, preserves numeric widths where possible and refuses nonfinite numbers or unpaired UTF-16 on reverse conversion.
8. **Findings:** Conversion is intentionally lossy for typed arrays/boolean identity and NBT numeric widths. exact_long exponent arithmetic uses i32 subtraction; extreme exponents should be fuzzed to ensure no overflow/panic.
9. **RustChunk relevance:** Relevant to metadata, resource and save boundaries; not per-tick logic.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Data-boundary, Lossy-conversion, Fuzzing-needed, Version-specific; **Reason:** The iterative bounded approach is useful, but JsonOps/NbtOps semantics and parser features must match 1.20.1.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Fuzz huge exponents, signed zero, integer limits, depth 512/513, nested null, invalid UTF-16 and round-trip loss cases.
13. **RustChunk implementation mapping:** Use a RustChunk-owned iterative converter with 1.20.1 JsonOps semantics and explicit loss policy.
14. **Evidence required before adoption:** Differentially compare all numeric/string/null/depth cases against the 1.20.1 Java implementation.
15. **Completion state:** COMPLETE_STATIC

## 0220 — `crates/horizon-core/src/lib.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `8f856e33eef77c36b26c4ae4acd430863e75e751`
3. **Size:** 1131 bytes (pinned Git tree)
4. **Coverage:** 1–46 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Declares the horizon-core module surface and re-exports LevelKey and VANILLA_VERSION.
6. **Dependencies / cross-references:** All horizon-core modules including biome, density, geometry, identifier, NBT, noise, position, random and storage.
7. **Implementation / logic:** Public module declarations with forbid(unsafe_code); module-level docs explicitly state the crate is not a playable game and only listed parity operations are checked.
8. **Findings:** This is architecture metadata, not compile/runtime evidence. The module set targets 26.3 and explicitly admits broad missing vanilla behavior.
9. **RustChunk relevance:** Useful module map and explicit completeness warning.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Architecture-reference, Incomplete, Version-specific; **Reason:** Use as a map only; do not infer that all exported modules are implemented or compatible.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Generate RustChunk module/dependency map and require target-specific build/parity evidence for every exported module.
13. **RustChunk implementation mapping:** Create RustChunk's own core crate boundary around the 1.20.1 feature set needed for first boot.
14. **Evidence required before adoption:** Review every module's actual implementation and run cargo check/build; verify VANILLA_VERSION equals the approved target only in RustChunk.
15. **Completion state:** COMPLETE_STATIC

## 0221 — `crates/horizon-core/src/nbt.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `cb195d932397b0decb9bee13e1192d307fef334e`
3. **Size:** 71560 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–800; 801–1200; 1201–1600; 1601–1955 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Implements Java Edition NBT tags, bounded readers/writers, streaming and bounded entries, SNBT parsing, cursor reads and network serialization.
6. **Dependencies / cross-references:** Compound/JavaString/Tag, modified UTF-8, saved-data/resource readers, network protocol and component validation.
7. **Implementation / logic:** Uses iterative clone/discard and bounded Reader/Writer structures; enforces byte/node/depth limits, supports stream/bounded entry paths, mixed-list wrappers, disk/network NaN differences and SNBT parse/serialize helpers.
8. **Findings:** read_network uses heap=None even with Limits::network(), so it enforces max_bytes/max_nodes but not the documented exact NbtAccounter heap-charge quota. Tag::from_network_bytes does install the quota. SNBT typed arrays cast elements to u8/i32 without an explicit range/type rejection. These need targeted parity/security tests.
9. **RustChunk relevance:** Critical data boundary for network packets, saves, structures and metadata.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Security-sensitive, Data-integrity-risk, Version-specific; **Reason:** The bounded/iterative architecture is strong, but network quota and SNBT edge behavior must be resolved before reuse.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Add hostile many-empty-compound quota tests, compare read_network vs from_network_bytes, test bounded/streaming paths, malformed lengths and typed-array overflow/type cases.
13. **RustChunk implementation mapping:** Port a RustChunk-owned 1.20.1 NBT implementation; use the exact heap-accounting reader for untrusted network data and keep disk policies distinct.
14. **Evidence required before adoption:** Differentially test against 1.20.1 NbtIo/NbtAccounter/TagParser; fuzz truncation, depth, nodes, byte quotas, modified UTF-8 and duplicate keys.
15. **Completion state:** COMPLETE_STATIC

## 0222 — `crates/horizon-core/src/noise/mod.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `c211801caa623065d651a1ffd1f510af8d9089c2`
3. **Size:** 10604 bytes (pinned Git tree)
4. **Coverage:** 1–301 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Provides gradient tables, Perlin/Simplex shared constants, periodic coordinate wrap, interpolation helpers and reference parity tests.
6. **Dependencies / cross-references:** RandomSource, Axis, DensityVolume, PerlinNoise, SimplexNoise and NoiseStack.
7. **Implementation / logic:** Builds three offsets and a 256-entry permutation table with deterministic random draws; supplies gradient tables, wrap and smoothstep/lerp helpers.
8. **Findings:** Random draw order, gradient table and wrap boundary are version-specific. Module comments explicitly say complete density graphs and terrain generation remain absent.
9. **RustChunk relevance:** Core world-generation primitive and determinism reference.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Worldgen, Determinism-sensitive, Version-specific; **Reason:** Useful base noise structure, but target-version random and sampling semantics must be re-derived.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Compare permutation tables, offsets, wrap around ±2^24 and seed-zero sample vectors with 1.20.1.
13. **RustChunk implementation mapping:** Implement target-specific noise primitives and deterministic random consumption for RustChunk.
14. **Evidence required before adoption:** Use pinned 1.20.1 oracle vectors and verify exact random state after construction.
15. **Completion state:** COMPLETE_STATIC

## 0223 — `crates/horizon-core/src/noise/normal.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `1a0b8b85317eb10afecdb2042227c5cca1689225`
3. **Size:** 13116 bytes (pinned Git tree)
4. **Coverage:** 1–387 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Builds octave-based NormalNoise definitions and modern/legacy FBM stacks with normalization and bounded work.
6. **Dependencies / cross-references:** PositionalRandom, RandomSource, PerlinNoise, NoiseStack and interval range validation.
7. **Implementation / logic:** Stores octave parameters, builds nonzero octave layers, supports normalization modes and legacy Nether creation, caps builders/work at 4096 and preserves skipped-octave random consumption.
8. **Findings:** The public builder cap 4096 is much larger than the vanilla data codec's stated 32; codec-level validation must constrain untrusted data. Legacy octave behavior is tightly version-bound.
9. **RustChunk relevance:** High relevance to deterministic world generation and random stream compatibility.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Worldgen, Allocation-bound, Version-specific; **Reason:** The builder mechanics are useful, but accepted input limits and 1.20.1 octave semantics need exact matching.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Enforce 1.20.1 codec limits before allocation; compare zero/missing octave draw counts and normalization outputs.
13. **RustChunk implementation mapping:** Implement a 1.20.1-specific NormalNoise builder with codec-level bounds and exact RandomSource behavior.
14. **Evidence required before adoption:** Differentially compare octaves, amplitudes, normalization, ranges and post-build random state to 1.20.1.
15. **Completion state:** COMPLETE_STATIC

## 0224 — `crates/horizon-core/src/noise/perlin.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `ba554eaf2a6658868fb7d3bf7e718db279427554`
3. **Size:** 22014 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–576 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Implements Perlin noise scalar/derivative sampling and optimized batched, masked volume accumulation.
6. **Dependencies / cross-references:** GradientTable, DensityVolume, RandomSource, floor_i32, smoothstep, CornerTerms and DensityError.
7. **Implementation / logic:** Computes cell coordinates and corner gradients, samples values/derivatives, and adds noise to volumes with stack/heap Y buffers, optional sparse masks, four-lane batching and optional smeared Y offsets.
8. **Findings:** The optimized path is numerically sensitive and uses heap allocations when Y height exceeds 64; `fudge_y_scale` accepts zero/NaN/infinite values and relies on vanilla-like arithmetic. A large bitwise differential test exists in the file.
9. **RustChunk relevance:** Very high relevance to terrain generation performance on ARM64.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Performance-sensitive, Numerical-edge-risk, Version-specific; **Reason:** The scalar/bulk split and parity strategy are valuable; optimization must be proven bit-identical on the target architecture.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Run scalar-vs-batched differential suite on ARM64; benchmark stack/heap threshold and mask workloads; validate target 1.20.1 arithmetic order.
13. **RustChunk implementation mapping:** Port a scalar reference first, then add SIMD-friendly batch loops only with bitwise tests on Android ARM64.
14. **Evidence required before adoption:** Execute all 1.20.1 reference vectors and randomized masks/scales, including NaNs, signed zero, huge coordinates and heights >64.
15. **Completion state:** COMPLETE_STATIC

## 0225 — `crates/horizon-core/src/noise/simplex.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `abfb2eb9c2fce6c7b67ce2a48e3f4526ea4cd999`
3. **Size:** 4648 bytes (pinned Git tree)
4. **Coverage:** 1–131 EOF; complete text read through EOF in the stated consecutive ranges.
5. **Purpose:** Implements 2D/3D Simplex noise using a shared gradient permutation table and double-precision intermediates.
6. **Dependencies / cross-references:** GRADIENTS, GradientTable and Java-compatible floor_i32.
7. **Implementation / logic:** Applies simplex skew/unskew transforms, chooses corner ordering, computes attenuated gradient contributions and returns f32 values with optional f64 intermediate APIs.
8. **Findings:** The API comments refer to 1.21-era behavior for get2_f64, while the pinned source is 26.3. No local tests are present in this file; caller-level tests cover a few seed-zero vectors only.
9. **RustChunk relevance:** Potential worldgen primitive depending on exact 1.20.1 usage.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Worldgen, Numerical-precision, Version-specific, Limited-local-tests; **Reason:** Do not assume this noise family or precision contract is used identically in 1.20.1.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3. RustChunk's approved target is Minecraft Java 1.20.1 Vanilla. This source is reference material only; no API, algorithm, data format or behavior is presumed compatible without 1.20.1 verification.
12. **Follow-up checks:** Verify whether 1.20.1 uses this simplex implementation in any relevant biome/terrain path; add 2D/3D vectors and coordinate-extreme tests.
13. **RustChunk implementation mapping:** Include only if the 1.20.1 worldgen path requires it; otherwise keep out of first milestone.
14. **Evidence required before adoption:** Compare exact double and float outputs against 1.20.1 references over seed/coordinate boundary vectors.
15. **Completion state:** COMPLETE_STATIC

## 0226 — `crates/horizon-core/src/noise/volume.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `61f87b848f388e47ed563dc053b727a601b9859a`
3. **Size:** 3474 bytes (pinned Git tree)
4. **Coverage:** 1–95 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Defines the strided density volume and maps block coordinates into sample-lattice offsets.
6. **Dependencies / cross-references:** Density samplers, worldgen interpolation, BlockPos and axis-aligned volume dimensions.
7. **Implementation / logic:** Checks the volume product against i32::MAX, computes Z-X-Y flat offsets, maps blocks to sample coordinates and derives inclusive maximum block positions.
8. **Findings:** Index arithmetic intentionally preserves Java-style wrapping; callers must use valid dimensions/steps and in-range coordinates. No target-version parity is established.
9. **RustChunk relevance:** Core bulk-worldgen data layout and bounds contract.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Worldgen, Bounds-sensitive, Version-specific; **Reason:** The volume model is portable, but sample layout and wrap semantics must match 1.20.1.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Test zero/negative dimensions, large products, negative coordinates, stride divisibility and boundary block mapping against 1.20.1.
13. **RustChunk implementation mapping:** Implement RustChunk volume dimensions with checked construction and a documented Z-X-Y layout.
14. **Evidence required before adoption:** Differentially verify sample indices and maximum block extents for all axis/stride combinations.
15. **Completion state:** COMPLETE_STATIC

## 0227 — `crates/horizon-core/src/paletted.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `8a6957ead1cc8411bbed8ace7f1a21d2c57de65d`
3. **Size:** 65629 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–800; 801–1200; 1201–1600; 1601–1649 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Implements single/list/global paletted containers, palette transitions, packed storage, disk/wire conversion and optimized mapped reads.
6. **Dependencies / cross-references:** PackedStorage, Strategy, registry ID maps, chunk sections, biome palettes and network packet codecs.
7. **Implementation / logic:** Chooses Single/List/Global palettes from bit widths, interns values, resizes/compacts palettes, packs values into padded long arrays and supports scalar/bulk/mapped reads.
8. **Findings:** from_wire selects Global for any bits above the list threshold and then uses strategy.global_bits without requiring the declared wire bits to equal global_bits. This can accept malformed width headers. Strategy::blocks also accepts an unchecked global_bits value. Some index/length APIs rely on caller bounds and can panic. Differential index-check tests are ignored daily.
9. **RustChunk relevance:** Critical chunk block-state and biome serialization path.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Protocol-boundary, Data-integrity-risk, Version-specific; **Reason:** The data model is essential, but wire validation and exact 1.20.1 thresholds must be proven before reuse.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Reject invalid global bit headers; validate global_bits and word lengths; fuzz malformed palettes/indices and run saved/wire parity tests in default CI.
13. **RustChunk implementation mapping:** Build RustChunk paletted containers using exact 1.20.1 block/biome strategy thresholds and strict wire validation.
14. **Evidence required before adoption:** Compare every encoding transition and packed word against 1.20.1 Java PalettedContainer for blocks and biomes.
15. **Completion state:** COMPLETE_STATIC

## 0228 — `crates/horizon-core/src/position.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `500a0dd9a24eb5ac36bf53fac5e090c9a6f4f23a`
3. **Size:** 5644 bytes (pinned Git tree)
4. **Coverage:** 1–186 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Defines packed BlockPos, SectionPos, ChunkPos, region and section-relative coordinate conversions.
6. **Dependencies / cross-references:** Chunk storage, collision, packet positions, worldgen and Java-compatible bit operations.
7. **Implementation / logic:** Packs signed X/Z/Y fields into Java long layouts, unpacks with sign extension and derives section, region and local coordinates.
8. **Findings:** Bit layout and signed shifts are exact-version contracts; no obvious local safety defect found in the selected implementation.
9. **RustChunk relevance:** Foundational coordinate primitive used throughout gameplay and protocol.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Coordinate-contract, Version-specific; **Reason:** The representation is reusable if it matches 1.20.1's packed field widths and order.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Differentially test negative/extreme coordinates, sign boundaries and pack/unpack round trips against 1.20.1.
13. **RustChunk implementation mapping:** Create a RustChunk position type with explicit 1.20.1 bit layout and checked constructor where needed.
14. **Evidence required before adoption:** Compare Java BlockPos/SectionPos/ChunkPos pack/unpack vectors including i32 extremes.
15. **Completion state:** COMPLETE_STATIC

## 0229 — `crates/horizon-core/src/position/iter.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `58385753848bbe1257e5709e5da725738d1abbbe`
3. **Size:** 5430 bytes (pinned Git tree)
4. **Coverage:** 1–160 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Iterates closed integer block boxes in a deterministic axis order with bounded volume.
6. **Dependencies / cross-references:** BlockPos, Axis step ordering, AABB conversion and world/block scans.
7. **Implementation / logic:** Computes inclusive dimensions and checked volume, selects traversal order from axis steps and yields each block in deterministic nested loops.
8. **Findings:** Construction rejects volumes above i32::MAX, but callers must still handle invalid bounds; iteration order is observable by callers and must match Java for deterministic behavior.
9. **RustChunk relevance:** Useful for block scans, collision and world operations.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Bounds-sensitive, Determinism-sensitive, Version-specific; **Reason:** The iterator is portable only if inclusive endpoints and traversal order match 1.20.1.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Test reversed bounds, single-block boxes, negative coordinates, max volume and axis-order tie cases.
13. **RustChunk implementation mapping:** Implement a RustChunk bounded block-box iterator and avoid silently changing traversal order.
14. **Evidence required before adoption:** Compare emitted BlockPos sequences against 1.20.1 BlockPos.betweenClosedStream/iterators.
15. **Completion state:** COMPLETE_STATIC

## 0230 — `crates/horizon-core/src/prepared_files.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `cf6eec93085b71ee7fbc07a5be0a545ba7086801`
3. **Size:** 27508 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–698 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Builds and opens an indexed prepared-resource file that accelerates repeated reads from a prepared data root.
6. **Dependencies / cross-references:** Resource folders, source manifest, filesystem traversal, file offsets, mmap/read helpers and generated horizon-data.bin.
7. **Implementation / logic:** Walks resource roots, writes a temporary indexed container, stores names/offsets/lengths and reopens entries by indexed range.
8. **Findings:** Filesystem walk uses fs::metadata and recursively follows symlink directories without proving canonical paths remain under root. Temporary files use a predictable PID name, cleanup removes matching temp files, and File::create is not create_new/no-follow, creating races. The index also lacks per-entry content hashes and does not clearly reject offsets overlapping index bytes. Treat as security/integrity-sensitive.
9. **RustChunk relevance:** High relevance to Android asset preparation and resource loading, but unsafe to transplant unchanged.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Security-critical, Filesystem-boundary, Storage-integrity-risk, Android-relevant; **Reason:** Symlink escape and temporary-file races can read/package unintended files or corrupt another writer's output.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Canonicalize every traversed path and enforce containment; reject symlinks or resolve safely; use unique create_new temp files, lock writers, validate offset regions and add content hashes/read-back.
13. **RustChunk implementation mapping:** Design a RustChunk-owned resource index with sandbox containment, immutable snapshot and per-entry integrity; do not reuse this implementation.
14. **Evidence required before adoption:** Adversarial tests for symlink-to-outside, symlink temp race, concurrent writers, stale temp cleanup, corrupt offsets, overlapping ranges and same-length content mutation.
15. **Completion state:** COMPLETE_STATIC

## 0231 — `crates/horizon-core/src/random.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `76030d148ac5a286e55d787030ea701d3a0af775`
3. **Size:** 14143 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–439 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Defines LegacyRandom and XoroshiroRandom, Java-compatible draw methods, bounded integers, forks and Gaussian caching.
6. **Dependencies / cross-references:** RandomSource, positional/worldgen adapters, Java math log and deterministic worldgen/gameplay.
7. **Implementation / logic:** Implements 48-bit LCG, xoroshiro128++, bounded rejection sampling, fork behavior, Gaussian cache and seed mixing.
8. **Findings:** next_int_between_inclusive wraps max-min+1 without first rejecting min>max; some reversed ranges can wrap to a positive bound and return a value rather than Err. Invalid/reversed endpoint tests are absent. Exact Xoroshiro nextInt/seed behavior remains target-version-sensitive.
9. **RustChunk relevance:** Critical deterministic gameplay and worldgen dependency.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Determinism-critical, Numerical-edge-risk, Version-specific; **Reason:** The generators are core, but boundary semantics and exact 1.20.1 random stream must be validated.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Reject min>max explicitly; test full i32 range, reversed endpoints, power-of-two bounds, Gaussian cache, forks and exact random draw order against 1.20.1.
13. **RustChunk implementation mapping:** Implement only the random algorithms used by the 1.20.1 first-milestone path; keep the Java oracle vectors in CI.
14. **Evidence required before adoption:** Differentially compare every draw method and resulting internal state against 1.20.1 RandomSource for extreme seeds/bounds.
15. **Completion state:** COMPLETE_STATIC

## 0232 — `crates/horizon-core/src/random/hash.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `15cd501744758e242037a067ea6006124784962f`
3. **Size:** 5788 bytes (pinned Git tree)
4. **Coverage:** 1–157 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Derives Java-compatible positional seeds from UTF-16 strings using MD5 and maps them to signed long seeds.
6. **Dependencies / cross-references:** JavaString semantics, MD5 digest, positional random constructors and worldgen/resource seeds.
7. **Implementation / logic:** Encodes UTF-16 units with Java replacement behavior, hashes bytes using an internal MD5 implementation and converts digest halves with defined endianness.
8. **Findings:** MD5 is used for deterministic compatibility, not security. The custom implementation needs standard vectors and exact Java UTF-16 replacement behavior; no security use is appropriate.
9. **RustChunk relevance:** Relevant to named positional random streams and deterministic worldgen.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Determinism-critical, Cryptographic-primitive, Version-specific; **Reason:** The algorithm is useful only if the 1.20.1 seed contract matches; MD5 must not be repurposed for security.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Verify RFC MD5 vectors, malformed surrogate handling and Java RandomSupport.seedFromHash vectors.
13. **RustChunk implementation mapping:** Prefer a vetted MD5 crate or a small parity-tested implementation behind a clearly named compatibility function.
14. **Evidence required before adoption:** Compare digest bytes, UTF-16 encoding, endianness and final signed seed against 1.20.1.
15. **Completion state:** COMPLETE_STATIC

## 0233 — `crates/horizon-core/src/random/ordered.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `b5220ff698487b64172ec661721a8e6837fb1561`
3. **Size:** 19760 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–479 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Serializes a shared LegacyRandom stream across parallel lanes while preserving item-order draw determinism.
6. **Dependencies / cross-references:** LegacyRandom, mutex/condvar, atomic lane progress, worker-thread scheduling and mob-tick list ordering.
7. **Implementation / logic:** Each lane announces ascending item indices; first draw/reseed waits until all other lanes pass that item, then locks shared RNG state until end_item; LaneDone unblocks waiters on panic.
8. **Findings:** LaneDone marks a lane finished but does not publish a currently held lane's local RNG state if a panic occurs before end_item; later lanes can continue from stale state. finish() also relies on the caller to wait until all lanes are finished. The contract requires ascending items and one thread per lane.
9. **RustChunk relevance:** Relevant to deterministic parallel server ticks, not necessarily the Android client first boot.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Concurrency-sensitive, Determinism-critical, Panic-path-risk, Version-specific; **Reason:** The ordered-stream model is valuable, but panic publication and lifecycle contracts need stronger tests.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Test panic before/after end_item, reseed then panic, lane cancellation, finish-before-done, duplicate/decreasing item indices and worker starvation.
13. **RustChunk implementation mapping:** Only implement if RustChunk uses parallel deterministic world ticks; prefer a guard that publishes or explicitly aborts shared RNG state on panic.
14. **Evidence required before adoption:** Compare parallel output and final RNG state with a serial 1.20.1 execution under injected panics/cancellation.
15. **Completion state:** COMPLETE_STATIC

## 0234 — `crates/horizon-core/src/random/positional.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `100bc672ba2d29ccb37ff38b3b7cddd3f601feda`
3. **Size:** 6149 bytes (pinned Git tree)
4. **Coverage:** 1–166 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Implements positional random factories for legacy and xoroshiro sources using block/section coordinates and string hashes.
6. **Dependencies / cross-references:** LegacyRandom, XoroshiroRandom, BlockPos/SectionPos and Java string hashing.
7. **Implementation / logic:** Combines base seeds with coordinate hashes, masks legacy LCG state and builds deterministic positional/forked streams.
8. **Findings:** Coordinate multipliers, mask and seed mixing are version-specific; callers must preserve Java overflow and coordinate order.
9. **RustChunk relevance:** High relevance to deterministic worldgen and feature placement.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Determinism-critical, Version-specific; **Reason:** The factory shape is reusable but exact seed formulas must match 1.20.1.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Verify negative/extreme coordinates, section/block distinction, string seeds and fork sequences against 1.20.1.
13. **RustChunk implementation mapping:** Implement 1.20.1 positional random factories with explicit Java wrapping arithmetic.
14. **Evidence required before adoption:** Differentially compare seed state and draw vectors against the target server.
15. **Completion state:** COMPLETE_STATIC

## 0235 — `crates/horizon-core/src/random/worldgen.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `8115835d116a93b113f5c89cfb18f5831de5b2c7`
3. **Size:** 6801 bytes (pinned Git tree)
4. **Coverage:** 1–206 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Adapts LegacyRandom/XoroshiroRandom to worldgen-specific seed, decoration, fork and slime-chunk APIs.
6. **Dependencies / cross-references:** RandomSource, positional factories, Java bit operations and worldgen feature generation.
7. **Implementation / logic:** Tracks draw counts, supports decoration/large-feature seeds, positional forks, bit extraction and slime-chunk seed construction.
8. **Findings:** WorldgenRandom preserves the underlying Gaussian cache across set_seed by design comment; draw-count reset semantics also need exact comparison with 1.20.1. Bit-count APIs rely on valid internal callers.
9. **RustChunk relevance:** Core worldgen determinism and feature placement.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Determinism-critical, Version-specific; **Reason:** Seed formulas and call-count semantics must be exact; no 1.20.1 proof exists here.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Compare setSeed count/cache behavior, decoration/feature seed formulas and slime chunk results with 1.20.1 oracle vectors.
13. **RustChunk implementation mapping:** Port only target-required worldgen random APIs after exact seed/counter parity.
14. **Evidence required before adoption:** Verify random state, count, Gaussian cache and slime-chunk outcomes for extreme seeds/coordinates.
15. **Completion state:** COMPLETE_STATIC

## 0236 — `crates/horizon-core/src/storage.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `62e0ef8e01bd15b4b10919333766a0b828437d74`
3. **Size:** 15684 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–416 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Stores fixed-width packed integer arrays with padded or contiguous layouts and optimized bulk reads/writes.
6. **Dependencies / cross-references:** PalettedStorage, block/biome palettes, bit widths, architecture-specific fast paths and serialization.
7. **Implementation / logic:** Computes packed word lengths, supports padded and contiguous layouts, read/write/word runs, unpack and palette mapping; uses multiplication magic on selected architectures and division on ARM64.
8. **Findings:** unpack_into assumes output has at least len entries and can panic for a short slice; several low-level index/stride contracts are debug-asserted or caller-owned. ARM64 deliberately avoids the x86 magic path, but this must be benchmarked on Android.
9. **RustChunk relevance:** Critical chunk storage and memory bandwidth path.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Performance-sensitive, Bounds-contract, Android-relevant, Version-specific; **Reason:** The packed representation is central, but API bounds and ARM64 performance need validation.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Return an error or assert output length explicitly; fuzz bits/entries/strides and benchmark ARM64 division vs alternative methods.
13. **RustChunk implementation mapping:** Implement the exact 1.20.1 padded/contiguous storage contract; use target-device profiling before architecture-specific optimization.
14. **Evidence required before adoption:** Compare packed words and all read/write/unpack sequences with 1.20.1 and test short buffers, zero entries and extreme bit widths.
15. **Completion state:** COMPLETE_STATIC

## 0237 — `crates/horizon-core/src/version.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `29994823ce19c7c531b3456dc4727c4501ea97b1`
3. **Size:** 1141 bytes (pinned Git tree)
4. **Coverage:** 1–21 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Declares the upstream game's exact version, data version, protocol version and Java compatibility.
6. **Dependencies / cross-references:** Build metadata, protocol adapter selection, resource/data version handling and runtime compatibility checks.
7. **Implementation / logic:** Constants identify Minecraft Java 26.3, data version 5023, protocol 777 and Java 25.
8. **Findings:** Direct mismatch with RustChunk's approved Minecraft Java 1.20.1 Vanilla target (protocol 763/data version Shared). This is definitive evidence that Starling is not a compatible drop-in runtime.
9. **RustChunk relevance:** Critical source-version guard; prevents accidental reuse of incompatible packet/data formats.
10. **Decision:** **Primary:** Essential; **Qualifiers:** High-relevance, Version-mismatch, Release-blocker; **Reason:** Every port decision must use the actual 1.20.1 target, not these upstream constants.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Set RustChunk-owned version constants to 1.20.1 values only after confirming against authoritative 1.20.1 sources; add build-time rejection of mismatched data/protocol versions.
13. **RustChunk implementation mapping:** Treat this file as a hard warning; never import its version constants into RustChunk.
14. **Evidence required before adoption:** Verify 1.20.1 protocol 763, data version and Java baseline against Mojang's release metadata and server JAR.
15. **Completion state:** COMPLETE_STATIC

## 0238 — `crates/horizon-protocol/src/adapter.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `94100d22c772665162d61da36fbf3a577f1a580e`
3. **Size:** 22774 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–616 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Selects server-version adapters and dispatches packet translation between pinned 26.3 and supported older clients.
6. **Dependencies / cross-references:** ServerVersion definitions, packet ID remaps, adapter session and translate modules.
7. **Implementation / logic:** Maps protocol numbers to version enums, selects per-version adapters and exposes client/server translation hooks.
8. **Findings:** Supported adapters include 1.20.2 (764), 1.20.3 (765), 1.20.6 (766) and 26.3 (777); protocol 763 for 1.20.1 is absent. The adapter is designed for older clients connecting to a newer server, not a 1.20.1 client runtime.
9. **RustChunk relevance:** Useful protocol-version dispatch architecture but directly exposes a missing target adapter.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Protocol-boundary, Version-mismatch, Version-specific; **Reason:** The architecture can inform RustChunk, but the selected upstream compatibility direction and supported versions do not include the target.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Add a native 1.20.1 (763) protocol implementation from authoritative packet definitions; do not route through the 1.20.2+ bridge.
13. **RustChunk implementation mapping:** Create a RustChunk 1.20.1 client protocol module rather than porting this older-client translation layer.
14. **Evidence required before adoption:** Compare handshake/login/config/play packet IDs and layouts against the 1.20.1 protocol reference and server JAR.
15. **Completion state:** COMPLETE_STATIC

## 0239 — `crates/horizon-protocol/src/adapter/client_session.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `e3fb3683283d432b45f0f8543a801e12266b4c17`
3. **Size:** 55566 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–800; 801–1200; 1201–1406 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Tracks and translates per-client protocol state, entity/teleport metadata and inventory/entity packet layouts for older clients.
6. **Dependencies / cross-references:** ServerVersion, translation functions, clientbound/serverbound packet IDs, registries and session state.
7. **Implementation / logic:** Maintains reading/writing protocol state, held slot, teleports and entity ID/type metadata; rewrites old packet layouts and tracks entities/acks.
8. **Findings:** State transitions are stored before translation/rewriting completes; if the transformation fails, session state can advance despite the packet being rejected or passed through. Some translation failures deliberately fall back to sending original pinned payloads. State maps/teleport queues also rely on server-side lifecycle cleanup.
9. **RustChunk relevance:** Useful for understanding protocol state machines and version adapters, not the approved Android client.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Protocol-state-risk, Version-specific, Server-compatibility-only; **Reason:** The state-machine concepts are relevant, but the fail-open behavior and direction are unsuitable for direct client reuse.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Make transitions transactional (commit only after successful decode/encode); bound or clean queues; test malformed packets and duplicate entity/teleport IDs.
13. **RustChunk implementation mapping:** Use a RustChunk-owned strict 1.20.1 client state machine; reject malformed packets without mutating state.
14. **Evidence required before adoption:** Fuzz every state transition and verify errors leave both protocol state and entity/teleport maps unchanged.
15. **Completion state:** COMPLETE_STATIC

## 0240 — `crates/horizon-protocol/src/adapter/session.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `d9be459ff75156857eca3cd3bdf6685d79ea6835`
3. **Size:** 19858 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–496 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Owns protocol session state and coordinates server/client packet translation and legacy registry adaptation.
6. **Dependencies / cross-references:** ServerVersion, adapter::translate, packet IDs, registry maps and outgoing/incoming queues.
7. **Implementation / logic:** Maintains handshake/login/configuration/play state, secure-chat policy and legacy registry views; rewrites packet directions and IDs.
8. **Findings:** State is advanced before translation success is known, so a malformed/unsupported packet can leave the state machine ahead of the actual wire exchange. Unknown handshake intentions are broadly treated as login rather than rejected explicitly.
9. **RustChunk relevance:** Architecture reference for packet-state handling and registry compatibility.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Protocol-state-risk, Validation-gap, Version-specific; **Reason:** The state-machine organization is useful, but state transitions and intent validation need stricter semantics.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Make transitions transactional; validate handshake intention and protocol IDs; fuzz invalid state/direction combinations.
13. **RustChunk implementation mapping:** Implement a strict 1.20.1 client protocol state machine with explicit valid transitions and rollback on decode failure.
14. **Evidence required before adoption:** Test all valid/invalid handshake, login, configuration and play transitions against the 1.20.1 server.
15. **Completion state:** COMPLETE_STATIC

## 0241 — `crates/horizon-protocol/src/adapter/translate.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `369e338c6da1511d8ca1517749655d52244896c2`
3. **Size:** 123142 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–800; 801–1200; 1201–1600; 1601–2000; 2001–2400; 2401–2800; 2801–3114 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Translates packet IDs and payloads between the pinned 26.3 server and selected 1.20.x/1.21.x older clients.
6. **Dependencies / cross-references:** Adapter IDs, registry mappings, chunk/light codecs, entity metadata, item components, chat, particles and server packet definitions.
7. **Implementation / logic:** Rewrites packet payloads by version across handshake/login/config/play, registry data, chunks/light, entity spawn/movement, inventory, chat and world events.
8. **Findings:** This is a large, version-bound translation layer with explicit TODO/placeholder paths: some 1.21.8 explosion values are guessed, spawn position assumes Overworld, and several layouts are test-only or incomplete. Unsupported packet translations can fall back to original payloads. Serverbound enum mapping can subtract one from unvalidated i32 values, risking overflow on malformed input.
9. **RustChunk relevance:** High-level protocol compatibility reference; not the target 1.20.1 client codec.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Protocol-boundary, Incomplete, Security-sensitive, Version-specific; **Reason:** Use as a map of packet families only; do not port guessed layouts or fail-open behavior.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Validate every mapping against authoritative 1.20.1 packet schemas; reject invalid enum/varint values; make unsupported translation explicit and fuzz all packet families.
13. **RustChunk implementation mapping:** Build a native 1.20.1 packet codec/state machine; keep this bridge out of the Android client runtime.
14. **Evidence required before adoption:** Differential packet captures against a 1.20.1 server for handshake through play, plus malformed-packet fuzzing and state invariance checks.
15. **Completion state:** COMPLETE_STATIC

## 0242 — `crates/horizon-protocol/src/adapter/v1_20_2.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `b73ac2a19019fad8aadcd752d01bf13aa1715eaa`
3. **Size:** 3907 bytes (pinned Git tree)
4. **Coverage:** 1–81 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Maps packet IDs for protocol 764 (Minecraft 1.20.2) to/from the pinned 26.3 protocol.
6. **Dependencies / cross-references:** ServerVersion dispatch, packet name tables and remapping arrays.
7. **Implementation / logic:** Defines clientbound/serverbound arrays with Option slots for unsupported packets and protocol number 764.
8. **Findings:** This is a 1.20.2 map, not 1.20.1. Missing/None slots are intentional unmapped packets; the table cannot supply protocol 763.
9. **RustChunk relevance:** Useful as a nearby version-difference reference only.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Protocol-data, Version-specific, Version-mismatch; **Reason:** The approved target is 1.20.1, and the table starts at 1.20.2.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Obtain a separately generated and verified 1.20.1 packet map; do not decrement IDs or infer compatibility.
13. **RustChunk implementation mapping:** Do not use in the 1.20.1 client.
14. **Evidence required before adoption:** Verify protocol 763 packet IDs directly from 1.20.1 sources.
15. **Completion state:** COMPLETE_STATIC

## 0243 — `crates/horizon-protocol/src/adapter/v1_20_2_ids.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `a32ca9195085b2fadf849107a5112de638da9b09`
3. **Size:** 196158 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–800; 801–1200; 1201–1345 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Stores compressed range mappings for block states/items/particles/sounds and explicit registry-name aliases between 1.20.2 and pinned 26.3.
6. **Dependencies / cross-references:** Remap range implementation, 1.20.3 base ID tables, registries and adapter translation.
7. **Implementation / logic:** Defines 20 source/destination range arrays and 24 name aliases; ranges are source-ordered and bounded, with alias-driven non-bijective mappings such as particle type convergence.
8. **Findings:** Programmatic full-file parse found valid u16 ranges and no source-range overlaps. PARTICLE_TYPE_UP has a target overlap/non-injective alias and no exact reverse range for the converged ID; this may be intentional but reverse packet behavior needs proof. The table is based on 1.20.2, not 1.20.1.
9. **RustChunk relevance:** Important reference for registry compatibility and migration mapping.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Protocol-data, Registry-boundary, Version-specific, Non-bijective-alias; **Reason:** The tables are generated for a different version and contain intentional alias semantics that must be understood before reuse.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Verify every alias against Java registry names and reverse-direction behavior; regenerate 1.20.1 mappings from authoritative registry reports.
13. **RustChunk implementation mapping:** Generate RustChunk's 1.20.1 registry mappings; keep explicit alias metadata and reject ambiguous reverse mappings.
14. **Evidence required before adoption:** Compare every mapped range and registry name to 1.20.1 registries; prove round-trip behavior for all non-aliased IDs.
15. **Completion state:** COMPLETE_STATIC

## 0244 — `crates/horizon-protocol/src/adapter/v1_20_3.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `4d7a66630a68b6f6ad61257bf169f5b1490c97cc`
3. **Size:** 3962 bytes (pinned Git tree)
4. **Coverage:** 1–81 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Maps packet IDs for protocol 765 (Minecraft 1.20.3) to/from the pinned 26.3 protocol.
6. **Dependencies / cross-references:** ServerVersion dispatch and packet name tables.
7. **Implementation / logic:** Defines clientbound/serverbound Option arrays for protocol 765.
8. **Findings:** Version 1.20.3 only; not protocol 763. Unmapped slots are represented as None.
9. **RustChunk relevance:** Version-difference reference only.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Protocol-data, Version-specific, Version-mismatch; **Reason:** Does not cover the approved 1.20.1 target.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Generate a dedicated 1.20.1 mapping from packet definitions and compare every state/direction.
13. **RustChunk implementation mapping:** Do not use as a 1.20.1 packet table.
14. **Evidence required before adoption:** Verify protocol 763 packet IDs directly.
15. **Completion state:** COMPLETE_STATIC

## 0245 — `crates/horizon-protocol/src/adapter/v1_20_6.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `913a9340c352052f8fd1e1c1676205ced7c577b5`
3. **Size:** 4097 bytes (pinned Git tree)
4. **Coverage:** 1–83 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Maps packet IDs for protocol 766 (Minecraft 1.20.6) to/from the pinned 26.3 protocol.
6. **Dependencies / cross-references:** ServerVersion dispatch and packet name tables.
7. **Implementation / logic:** Defines clientbound/serverbound Option arrays for protocol 766.
8. **Findings:** Version 1.20.6 only; not protocol 763. Unmapped slots are represented as None.
9. **RustChunk relevance:** Version-difference reference only.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Protocol-data, Version-specific, Version-mismatch; **Reason:** Does not cover the approved 1.20.1 target.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Generate a dedicated 1.20.1 mapping from packet definitions and compare every state/direction.
13. **RustChunk implementation mapping:** Do not use as a 1.20.1 packet table.
14. **Evidence required before adoption:** Verify protocol 763 packet IDs directly.
15. **Completion state:** COMPLETE_STATIC

## 0246 — `crates/horizon-protocol/src/buf.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `61218d64d0753db90bcb9d04631bebfb1570e472`
3. **Size:** 31941 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–800; 801–947 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Defines protocol readers/writers and codecs for VarInt, strings, NBT, identifiers, positions, bitsets, UUIDs, optional values and lists.
6. **Dependencies / cross-references:** Frame parsing, packet schemas, NBT implementation, network limits and registry identifiers.
7. **Implementation / logic:** Provides bounded byte readers, Java UTF-8 replacement behavior, VarInt/VarLong, typed codecs and writer helpers.
8. **Findings:** Reader::nbt uses read_network with Limits::network but does not install exact NbtAccounter heap quota. Writer::nbt silently emits End on serialization error, risking silent data loss. OptVarInt uses v±1 without checked overflow; identifier codec permits empty path/namespace edge cases; fixed_longs multiplies count by eight without checked arithmetic.
9. **RustChunk relevance:** Critical untrusted network boundary for the client.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Security-critical, Protocol-boundary, Data-integrity-risk, Validation-gap; **Reason:** The NBT quota mismatch and silent fallback are unacceptable for a strict client protocol implementation.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Use exact network NBT heap accounting; return serialization errors instead of substituting End; check optional-varint boundaries and fixed-long multiplication; reject invalid identifiers.
13. **RustChunk implementation mapping:** Implement RustChunk-owned bounded codecs with explicit Result propagation and 1.20.1 wire semantics.
14. **Evidence required before adoption:** Fuzz oversized NBT, empty identifiers, malformed/overlong varints, i32 boundary optionals, truncated arrays and length overflow.
15. **Completion state:** COMPLETE_STATIC

## 0247 — `crates/horizon-protocol/src/connection.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `399771f9337fb27e452e1ed0f43446fce8b1b8e9`
3. **Size:** 44416 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–800; 801–1135 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Manages TCP/memory connections, asynchronous address racing, encryption/compression, framing, packet send/receive and counters.
6. **Dependencies / cross-references:** frame.rs, buf.rs, server address resolution, adapter session and TCP/Condvar primitives.
7. **Implementation / logic:** Connects addresses with staggered attempts, wraps streams, reads/writes framed packets, enables encryption/compression and supports detached read/write polling.
8. **Findings:** In-flight address attempts are not cancelled after a winning connection, so extra transient connections may reach the server. read_from suppresses malformed-header errors while reading more bytes; frame_into trusts preframed content length and casts usize to i32; memory pipes have no explicit frame/buffer cap.
9. **RustChunk relevance:** High relevance to Android network transport and packet processing.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Network-boundary, Resource-bound-risk, Version-specific; **Reason:** The transport architecture is useful, but error propagation and resource limits need hardening.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Cancel outstanding connect attempts; surface malformed frame headers immediately; validate frame length in frame_into/send_contents; bound memory pipes and test partial reads/timeouts.
13. **RustChunk implementation mapping:** Build a RustChunk-owned transport over Android sockets with bounded buffers and strict framing; do not import legacy server adapter logic.
14. **Evidence required before adoption:** Fuzz malformed/truncated/oversized frames, partial TCP reads, timeout/cancel races and concurrent memory-pipe writers.
15. **Completion state:** COMPLETE_STATIC

## 0248 — `crates/horizon-protocol/src/frame.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `d3769c0bfd54d6f92184c099ec2e1d0b1ebd4ede`
3. **Size:** 16288 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–436 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Encodes and decodes Minecraft packet frames, including VarInt lengths, zlib compression and uncompressed size limits.
6. **Dependencies / cross-references:** Protocol VarInt rules, zlib inflater/deflater and connection reader/writer.
7. **Implementation / logic:** Enforces a 2 MiB frame limit and 8 MiB decompressed body limit; builds compressed/uncompressed frames and checks declared decompressed length.
8. **Findings:** Inflater accepts a completed zlib stream without checking that all input bytes were consumed, so trailing bytes after the stream may be ignored. Verify this against 1.20.1's decoder; frame helpers also rely on caller validation for some direct APIs.
9. **RustChunk relevance:** Critical network framing and decompression boundary.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Security-sensitive, Compression-boundary, Version-specific; **Reason:** The explicit frame/decompression caps are useful; strict trailing-input and direct API validation need parity tests.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Reject or explicitly document trailing compressed bytes; fuzz zlib bombs, concatenated streams, exact limits and malformed VarInt headers.
13. **RustChunk implementation mapping:** Implement the 1.20.1 framing contract with hard memory limits and strict decoder consumption.
14. **Evidence required before adoption:** Compare valid/invalid compressed frames to the 1.20.1 Java decoder and fuzz compressed-size/decompressed-size boundaries.
15. **Completion state:** COMPLETE_STATIC

## 0249 — `crates/horizon-protocol/src/ids.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `892b6af9a53c105ad663c56c07db9fe3714a61b8`
3. **Size:** 22066 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–590 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Defines pinned 26.3 packet IDs and names across handshake/status/login/configuration/play directions.
6. **Dependencies / cross-references:** Packet codecs, adapter translation and server/client packet dispatch.
7. **Implementation / logic:** Exports state/direction modules with numeric constants and NAMES tables for packet name lookup.
8. **Findings:** The table belongs to protocol 777 and 26.3; it is not a 1.20.1 packet-ID source. The crate also uses separate older-version adapter tables.
9. **RustChunk relevance:** Useful generated-table structure and packet-name lookup reference.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Protocol-data, Version-specific, Version-mismatch; **Reason:** RustChunk must use protocol 763 packet IDs, not the pinned upstream table.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Generate a 1.20.1 packet ID table and validate constant/name alignment for each state/direction.
13. **RustChunk implementation mapping:** Do not port the numeric IDs; retain only the typed table-generation pattern.
14. **Evidence required before adoption:** Compare all packet names/IDs with authoritative 1.20.1 protocol definitions.
15. **Completion state:** COMPLETE_STATIC

## 0250 — `crates/horizon-protocol/src/lib.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `85f8ef203744c5af05196b97824565c17e7e9612`
3. **Size:** 4336 bytes (pinned Git tree)
4. **Coverage:** 1–136 EOF; complete text read through EOF in consecutive non-overlapping ranges.
5. **Purpose:** Declares the horizon-protocol crate module tree and re-exports selected protocol APIs.
6. **Dependencies / cross-references:** adapter, buf, codec, connection, frame, packet, registry, server, mod_net and version modules.
7. **Implementation / logic:** Exposes many modules and re-exports connection/session/codec APIs; includes mod-specific and server-facing modules in the same crate.
8. **Findings:** The crate is not a clean Vanilla client-only protocol package; its module surface contains mod_net and server modules and targets 26.3. Module presence does not prove complete implementation.
9. **RustChunk relevance:** Useful dependency and architecture map only.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Architecture-reference, Mod-only, Server-oriented, Version-specific; **Reason:** The boundaries are informative but must be split/trimmed for a Vanilla Android client.
11. **Target-version implications:** Starling is pinned to Minecraft Java 26.3 (protocol 777). RustChunk's approved target is Minecraft Java 1.20.1 Vanilla (protocol 763). No adapter, data table or algorithm in this batch is presumed compatible without direct 1.20.1 verification.
12. **Follow-up checks:** Map required clientbound/serverbound packet dependencies and exclude server/mod-specific modules from the first milestone.
13. **RustChunk implementation mapping:** Create a minimal RustChunk 1.20.1 client protocol crate with no Horizon mod/server assumptions.
14. **Evidence required before adoption:** Build the chosen Android target and verify only required Vanilla packet codecs are linked.
15. **Completion state:** COMPLETE_STATIC

## 0251 — `crates/horizon-protocol/src/packets/configuration.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `f66cd14b1ee522c59eaef4bfa3929e809655e188`
3. **Size:** 15735 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Configuration-state packets (custom payload negotiation, known/custom server links, client settings, cookies/tags and transfer-related config values).
6. **Dependencies / cross-references:** Packet buffer/codec primitives, registry identifiers, configuration state transition and protocol packet tables.
7. **Implementation / logic:** Defines configuration packet models and serializes client information (including language/view distance/chat colours/hand/filters), server links and custom queries; validates several enum/discriminant values and bounds variable data using reader limits.
8. **Findings:** Some fields are version-sensitive and include post-1.20.1 configuration concepts. Review noted bounded list/string reads but semantic validation is uneven for enum-like values and client settings; codec-level parse success alone does not prove server/client state compatibility.
9. **RustChunk relevance:** High relevance to login/configuration flow, but only as a packet model/codec reference.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Network-boundary, Validation-sensitive; **Reason:** Some fields are version-sensitive and include post-1.20.1 configuration concepts. Review noted bounded list/string reads but semantic validation is uneven for enum-like values and client settings; codec-level parse success alone does not prove server/client state compatibility.
11. **Target-version implications:** It is a configuration protocol for pinned 26.3-era Starling, not the approved 1.20.1 packet contract. Do not reuse packet IDs or assume field parity.
12. **Follow-up checks:** Derive the 1.20.1 configuration flow and packet layouts independently; validate every enum, direction and trailing byte against protocol 763.
13. **RustChunk implementation mapping:** Implement only the required 1.20.1 Vanilla configuration packets in a small RustChunk-owned codec module.
14. **Evidence required before adoption:** Differential packet fixtures against 1.20.1 Java; malformed enum, oversized list/string, truncation and trailing-byte tests.
15. **Completion state:** COMPLETE_STATIC

## 0252 — `crates/horizon-protocol/src/packets/handshake.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `69a6c4d0d495e91f5a170dd5761454b80997241f`
3. **Size:** 3113 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Handshake request parsing and optional legacy/proxy handshake handling.
6. **Dependencies / cross-references:** Packet codec/reader, protocol negotiation and connection-state dispatcher.
7. **Implementation / logic:** Reads protocol version, host, port and intent; offers an optional legacy proxy path with a configurable hostname cap and packet-id check; test cases cover hostname limits, proxy mode and a protocol value outside the target baseline.
8. **Findings:** The handshake codec does not itself establish that a protocol is supported; that decision must be made by the state/dispatcher. Proxy-specific behavior is not needed for the first Vanilla Android client and must not be enabled accidentally.
9. **RustChunk relevance:** High relevance to the first TCP packet of a client connection.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Network-boundary, Proxy-specific, Version-sensitive; **Reason:** The handshake codec does not itself establish that a protocol is supported; that decision must be made by the state/dispatcher. Proxy-specific behavior is not needed for the first Vanilla Android client and must not be enabled accidentally.
11. **Target-version implications:** Pinned tests include protocol 777-era behavior; the 1.20.1 client must advertise protocol 763. Proxy compatibility is optional and outside the minimum route.
12. **Follow-up checks:** Trace host/port/intent through the actual dispatcher; reject unsupported protocol numbers centrally and test hostname edge cases.
13. **RustChunk implementation mapping:** Implement a minimal strict handshake for 1.20.1; omit proxy mode unless an explicit requirement appears.
14. **Evidence required before adoption:** Golden handshake bytes for protocol 763, malformed host/port/intent, unsupported version, legacy packet ID and exact frame consumption.
15. **Completion state:** COMPLETE_STATIC

## 0253 — `crates/horizon-protocol/src/packets/login.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `e39ce3dd3eb63f8402eed8e97d8fc92c4365b2a5`
3. **Size:** 7300 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Login-state packets, profile/property data and custom query/cookie/acknowledgement exchanges.
6. **Dependencies / cross-references:** Packet primitives, UUID/profile model, compression/encryption transition and connection state machine.
7. **Implementation / logic:** Defines client login start and server login success/disconnect/encryption/custom-query messages with bounded custom payload handling and profile/property serialization.
8. **Findings:** This file supplies structure and codec logic, not authentication or cryptographic policy. Profile property signatures are represented as data; validation, online-mode encryption and secure-session policy live elsewhere. Some login extension messages are version-dependent.
9. **RustChunk relevance:** High relevance to session establishment, but protocol parity and security hand-off must be proven separately.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Security-sensitive, Network-boundary, Version-specific; **Reason:** This file supplies structure and codec logic, not authentication or cryptographic policy. Profile property signatures are represented as data; validation, online-mode encryption and secure-session policy live elsewhere. Some login extension messages are version-dependent.
11. **Target-version implications:** Pinned Starling source is 26.3-era; 1.20.1 login packet layouts and sequence must be used instead. The file is not proof that its authentication path can connect to Vanilla 1.20.1.
12. **Follow-up checks:** Map login start, encryption request/response, compression, login success and disconnect against the 1.20.1 client/server state machine; audit crypto implementation separately.
13. **RustChunk implementation mapping:** Create a narrow 1.20.1 login codec and hand its encryption/authentication to a separately reviewed transport/security layer.
14. **Evidence required before adoption:** Known-answer RSA/session fixtures, signed profile validation, state-transition tests, malformed/truncated packets and online/offline-mode boundary tests.
15. **Completion state:** COMPLETE_STATIC

## 0254 — `crates/horizon-protocol/src/packets/mod.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `99b69fcc1db6a041b18257f642edec3af94fa6aa`
3. **Size:** 6044 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Packet enum declarations and generic packet body dispatch for packet encode/decode.
6. **Dependencies / cross-references:** Packet ID tables, packet-specific codecs and framed Reader/Writer.
7. **Implementation / logic:** Uses a packet macro to define packet structs/enums and dispatch known packets; retains unknown payloads where supported; checks exact consumption of known packet bodies and provides encode/decode tests.
8. **Findings:** The generic dispatch pattern is useful, but packet enum membership and numeric tables are pinned to the upstream version. Unknown-packet preservation must not be confused with accepting unknown state transitions. The trusted encode path and validated encode path have different guarantees.
9. **RustChunk relevance:** Core architecture for a typed packet layer.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** High-relevance, Version-specific, Parser-boundary; **Reason:** The generic dispatch pattern is useful, but packet enum membership and numeric tables are pinned to the upstream version. Unknown-packet preservation must not be confused with accepting unknown state transitions. The trusted encode path and validated encode path have different guarantees.
11. **Target-version implications:** The packet catalogue is 26.3-era, not 1.20.1. Packet IDs and enum variants are unusable as a target-version source.
12. **Follow-up checks:** Generate packet enums from the 1.20.1 protocol map; make all public outbound paths validate frame size and state, and specify unknown packet handling per state.
13. **RustChunk implementation mapping:** Retain a macro/dispatcher design only after substituting the complete 1.20.1 packet catalogue.
14. **Evidence required before adoption:** Exhaustive packet-ID round trips, unknown-ID policy, trailing bytes, invalid enum values, frame caps and encode validation.
15. **Completion state:** COMPLETE_STATIC

## 0255 — `crates/horizon-protocol/src/packets/play.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `9b43f818bf4a1e3c86efc853655f9b441b176912`
3. **Size:** 148503 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–800; 801–1200; 1201–1600; 1601–2000; 2001–2400; 2401–2800; 2801–3200; 3201–3600; 3601–3973 EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Large Play-state packet catalogue and codecs for both clientbound and serverbound gameplay traffic.
6. **Dependencies / cross-references:** Packet buffer/codec, registry IDs, entity/player/world models, item stack components and play-state dispatcher.
7. **Implementation / logic:** Contains a very broad set of play packet models: player movement, entity/world updates, inventory, chat, sounds, maps, explosions, stats, structures, waypoints and newer gameplay systems; uses packet-specific bounds in many collections and strings.
8. **Findings:** Strong incompatibility signal: packet tests and models explicitly reflect vanilla 26.3, including newer packet families absent from 1.20.1. Validation is uneven: FilterMask maps unknown discriminants to an empty mask; some writer paths cast/clamp values without symmetrical range checks; Explode count lacks a dedicated semantic cap; MapPatch dimensions/data coherence are not fully cross-checked. The file is far too broad to cherry-pick wholesale.
9. **RustChunk relevance:** Critical reference for understanding the scale of the play protocol, not a direct import candidate.
10. **Decision:** **Primary:** Do not port wholesale; **Qualifiers:** Critical, Protocol-data, Version-mismatch, Parser-boundary, Resource-limit-risk; **Reason:** Strong incompatibility signal: packet tests and models explicitly reflect vanilla 26.3, including newer packet families absent from 1.20.1. Validation is uneven: FilterMask maps unknown discriminants to an empty mask; some writer paths cast/clamp values without symmetrical range checks; Explode count lacks a dedicated semantic cap; MapPatch dimensions/data coherence are not fully cross-checked. The file is far too broad to cherry-pick wholesale.
11. **Target-version implications:** Pinned protocol is 777 (26.3); approved 1.20.1 protocol is 763 and has a materially different packet surface. This file is a direct incompatibility risk if treated as 1.20.1 source.
12. **Follow-up checks:** Build a packet-by-packet 1.20.1 required subset; verify directions, IDs, field order, enums, component/NBT formats and bounds against the target protocol.
13. **RustChunk implementation mapping:** Write a RustChunk-owned 1.20.1 Play module; reuse only proven low-level patterns such as bounded readers and exact body consumption.
14. **Evidence required before adoption:** Differential codec fixtures for all required 1.20.1 packets; fuzz variable counts, maps, explosions, masks, structures, item components and invalid enum values.
15. **Completion state:** COMPLETE_STATIC

## 0256 — `crates/horizon-protocol/src/packets/status.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `b4ec4c5ae81ad9ec4c621a472c3c86c6401bc08f`
3. **Size:** 1438 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Status request/response and latency ping/pong packet models.
6. **Dependencies / cross-references:** Packet reader/writer, status JSON schema and connection state.
7. **Implementation / logic:** Small codec surface for status JSON plus ping/pong payloads; includes round-trip tests.
8. **Findings:** Low complexity, but JSON status fields and ping semantics remain version/state-sensitive. A successful codec round trip is not a full server-list status client.
9. **RustChunk relevance:** Useful minimal first-network milestone after the handshake.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Low-complexity, Network-boundary, Version-specific; **Reason:** Low complexity, but JSON status fields and ping semantics remain version/state-sensitive. A successful codec round trip is not a full server-list status client.
11. **Target-version implications:** The packet envelope and fields should be checked against the 1.20.1 status protocol, even though the general request/response shape is stable.
12. **Follow-up checks:** Compare request packet IDs, JSON payload and ping echo to 1.20.1 protocol 763.
13. **RustChunk implementation mapping:** Implement this early as a small isolated connectivity milestone.
14. **Evidence required before adoption:** Known 1.20.1 status response fixture, malformed JSON, exact ping echo and timeout tests.
15. **Completion state:** COMPLETE_STATIC

## 0257 — `crates/horizon-protocol/src/registry.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `460d61cb019f10de5d39d0c51b0897e7084a8f99`
3. **Size:** 30484 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–724 EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Registry ID/name tables, built-in registry loading, dynamic tags and dimension-related registry data.
6. **Dependencies / cross-references:** Registry JSON, packet ID tables, tags, dimension type and world data consumers.
7. **Implementation / logic:** Builds typed registry identifiers from JSON, maps names to numeric IDs, loads tags and parses selected dynamic registry data; includes upper-bound and duplicate-ID tests.
8. **Findings:** JSON protocol_id uses as_u64 then casts to usize before enforcing a cap, which can truncate on 32-bit targets. Name-index generation casts usize to i32 without an explicit checked conversion. Several extension tag/registry inputs are ignored or defaulted when unsupported, which can conceal source data gaps. Dimension/world registry semantics are also newer than target 1.20.1.
9. **RustChunk relevance:** High relevance to joining a world and interpreting registry-backed packet values.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Registry-boundary, Version-specific, 32-bit portability-risk, Data-validation; **Reason:** JSON protocol_id uses as_u64 then casts to usize before enforcing a cap, which can truncate on 32-bit targets. Name-index generation casts usize to i32 without an explicit checked conversion. Several extension tag/registry inputs are ignored or defaulted when unsupported, which can conceal source data gaps. Dimension/world registry semantics are also newer than target 1.20.1.
11. **Target-version implications:** The data layout and built-in IDs belong to the pinned newer release; registry contents must be rebuilt from 1.20.1 Vanilla assets/protocol.
12. **Follow-up checks:** Use checked conversions before integer casts; reject duplicate and unsupported registry data explicitly; create target registry fixtures and compare IDs/order.
13. **RustChunk implementation mapping:** Implement only required 1.20.1 registries first, with strict name↔ID mapping and explicit tag support.
14. **Evidence required before adoption:** 32-bit cast-boundary tests, duplicate/huge IDs, malformed JSON/tags, missing dimensions and registry-order fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0258 — `crates/horizon-world/src/block_collision.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `4da45b341f1b9117949c3e648e1d5e682bb6e0da`
3. **Size:** 13671 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Collision helpers and dynamic block collision bindings for pistons, shulker boxes, liquids and contextual blocks.
6. **Dependencies / cross-references:** Cached collision shapes, block-state facts, dynamic support API and level-supplied block-entity state.
7. **Implementation / logic:** Exposes collision behavior for contextual cases and maps moving piston/shulker state to dynamic shapes; handles scaffolding, liquids and powder snow-related context.
8. **Findings:** PistonBlockBindings::new(...).ok() suppresses all constructor errors, not just missing optional bindings, potentially turning malformed bindings into silent collision fallback. Dynamic world APIs may return no block-entity state and must be wired by the host. Source contains version-specific block categories.
9. **RustChunk relevance:** High relevance to movement and collision, but needs host-world and data integration.
10. **Decision:** **Primary:** Adaptable with hardening; **Qualifiers:** Collision-critical, Error-suppression, Dynamic-world-dependency, Version-specific; **Reason:** PistonBlockBindings::new(...).ok() suppresses all constructor errors, not just missing optional bindings, potentially turning malformed bindings into silent collision fallback. Dynamic world APIs may return no block-entity state and must be wired by the host. Source contains version-specific block categories.
11. **Target-version implications:** Many block classes and shape IDs derive from newer pinned assets. Rebuild data from 1.20.1 and verify every used shape mapping.
12. **Follow-up checks:** Differentiate absent optional bindings from malformed data; require collision state providers for dynamic blocks; compare shape IDs and boundary cases.
13. **RustChunk implementation mapping:** Port the generic dynamic collision interface after a 1.20.1-specific facts/shape export is prepared.
14. **Evidence required before adoption:** Differential collision-shape tests for pistons, open/closed shulkers, waterlogged blocks, scaffolding and powder snow.
15. **Completion state:** COMPLETE_STATIC

## 0259 — `crates/horizon-world/src/block_properties.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `15d59ea4ed05ede05f0bbf5b2442a5ffa4d3dcf1`
3. **Size:** 8815 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Derived block-state physics/visual facts such as solidity, occlusion, face support, and block-property tables.
6. **Dependencies / cross-references:** Block registry, voxel shapes, collision data and block-state flags.
7. **Implementation / logic:** Builds state-level facts and caches shape occlusion/support information for fast runtime queries; validates registry/data version and shape mappings.
8. **Findings:** A solid heuristic based on bounding-box average volume or vertical extent is an approximation of engine semantics and needs exact comparison against target behavior. Face/shape cache assumptions depend on source registry and exported shape ordering.
9. **RustChunk relevance:** Relevant to chunk rendering, collision, placement support and light/occlusion decisions.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Physics-critical, Cache-derived, Heuristic-risk, Version-specific; **Reason:** A solid heuristic based on bounding-box average volume or vertical extent is an approximation of engine semantics and needs exact comparison against target behavior. Face/shape cache assumptions depend on source registry and exported shape ordering.
11. **Target-version implications:** Facts are derived from a newer game data export; neither the heuristic nor numeric state IDs can be assumed to match 1.20.1.
12. **Follow-up checks:** Recompute from target data, document each flag's derivation, and compare collision/occlusion/support outputs to 1.20.1 Java.
13. **RustChunk implementation mapping:** Use a RustChunk-owned compact facts table generated from 1.20.1 registries and shapes.
14. **Evidence required before adoption:** Exhaustive per-state flag comparison and voxel-face occlusion differential tests.
15. **Completion state:** COMPLETE_STATIC

## 0260 — `crates/horizon-world/src/block_state_properties.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `56e959ca0464f4ff660da8dbe7ff6a29522dbe53`
3. **Size:** 14206 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Interned property strings used by block state property storage and lookup.
6. **Dependencies / cross-references:** Block property descriptors, registry loading and state table.
7. **Implementation / logic:** Provides shared/interned property keys and values to reduce repeated string allocation across states.
8. **Findings:** Global interning uses leaked boxed strings behind a static mutex. This is acceptable only if values are bounded to trusted finite registry strings; the public sharing pathway can leak arbitrary caller-supplied strings permanently. Global lock contention also needs measurement on mobile.
9. **RustChunk relevance:** Useful memory optimization pattern, with an important lifetime constraint.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Memory-lifetime-risk, Global-state, Mobile-performance; **Reason:** Global interning uses leaked boxed strings behind a static mutex. This is acceptable only if values are bounded to trusted finite registry strings; the public sharing pathway can leak arbitrary caller-supplied strings permanently. Global lock contention also needs measurement on mobile.
11. **Target-version implications:** The set of names/values must be the approved 1.20.1 finite registry vocabulary; never feed player/world/network strings into this interner.
12. **Follow-up checks:** Restrict inputs to prevalidated registry/property strings, expose bounded initialization and measure lock contention under concurrent world loads.
13. **RustChunk implementation mapping:** Use a finite, immutable registry-owned intern pool or integer property keys; avoid arbitrary permanent interning.
14. **Evidence required before adoption:** Fuzz public entry points with untrusted strings; measure allocation retention and concurrent lookup behavior.
15. **Completion state:** COMPLETE_STATIC

## 0261 — `crates/horizon-world/src/chunk.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `b7e05cc524d90f4672d71748f9d545ec16ac15f7`
3. **Size:** 54891 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–800; 801–1200; 1201–1402 EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Saved chunk sections, paletted block-state containers, NBT serialization and saved tick/entity records.
6. **Dependencies / cross-references:** NBT reader/writer, packed storage, block/fluid registries, chunk/region storage and data version.
7. **Implementation / logic:** Loads and writes chunk NBT, palette containers, packed indices, saved scheduled ticks and legacy entities; compacts palettes into first-use order when serializing; validates palette entry types/indexes and section Y uniqueness.
8. **Findings:** ChunkData::new requires exact pinned DATA_VERSION and explicitly has no data fixing, so a 1.20.1 world save will be rejected unless a matching fixer/version adapter exists. set_block_data is storage-only and does not update lighting, heightmaps, neighbour shapes or ticking. Palette validity is checked, but world migration and host-level consistency remain separate.
9. **RustChunk relevance:** High relevance to persistence, but the strict data-version boundary makes direct save compatibility unsafe.
10. **Decision:** **Primary:** Adaptable as storage design only; **Qualifiers:** Persistence-critical, Data-version-gate, Storage-only, Version-mismatch; **Reason:** ChunkData::new requires exact pinned DATA_VERSION and explicitly has no data fixing, so a 1.20.1 world save will be rejected unless a matching fixer/version adapter exists. set_block_data is storage-only and does not update lighting, heightmaps, neighbour shapes or ticking. Palette validity is checked, but world migration and host-level consistency remain separate.
11. **Target-version implications:** The pinned DATA_VERSION is newer than target 1.20.1; do not open/edit target worlds directly with this loader.
12. **Follow-up checks:** Build a 1.20.1 chunk NBT parser and add explicit DataFixer/version policy; preserve sections, palettes, block entities, ticks and heightmaps.
13. **RustChunk implementation mapping:** Implement a target-version chunk codec with isolated storage mutation; route all gameplay edits through simulation and derived-data updates.
14. **Evidence required before adoption:** Round-trip real 1.20.1 chunks, malformed palettes/indexes, missing/duplicate sections, legacy entity migration and saved tick parity.
15. **Completion state:** COMPLETE_STATIC

## 0262 — `crates/horizon-world/src/chunk_status.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `d74fbd11224b82e6fa60bb99dd5cd16424c99685`
3. **Size:** 3306 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Chunk status identifiers and parent/progression ordering.
6. **Dependencies / cross-references:** Chunk load pipeline, generation task scheduler and save/status metadata.
7. **Implementation / logic:** Defines ordered status values and name parsing with a parent relationship helper.
8. **Findings:** Status list is game-version data; the source contains statuses and labels not necessarily present in 1.20.1. Parent fallback through saturating_sub can map the earliest status to itself, which should be an explicit invariant.
9. **RustChunk relevance:** Moderate relevance to chunk loading/generation scheduling.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Generation-pipeline, Data-table; **Reason:** Status list is game-version data; the source contains statuses and labels not necessarily present in 1.20.1. Parent fallback through saturating_sub can map the earliest status to itself, which should be an explicit invariant.
11. **Target-version implications:** Do not reuse status order or names without checking 1.20.1 chunk-generation stages.
12. **Follow-up checks:** Compare every enum/name/parent against 1.20.1 ChunkStatus and test invalid names and boundaries.
13. **RustChunk implementation mapping:** Generate the RustChunk status enum from the target version only.
14. **Evidence required before adoption:** Exhaustive name/order/parent parity against 1.20.1 and invalid-input tests.
15. **Completion state:** COMPLETE_STATIC

## 0263 — `crates/horizon-world/src/level/classes.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `216bf6b4c370f908783ec136ed8d1bfdffd74a41`
3. **Size:** 20413 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Mapping of vanilla/mod class and interface identities into compact class-set tags.
6. **Dependencies / cross-references:** Registry block-state tables, exported class metadata and behavior dispatch modules.
7. **Implementation / logic:** Maps known Java block classes and interfaces into compact enums/bitsets for shared behavior selection.
8. **Findings:** The mapping includes later-release classes (for example Creaking Heart and other modern blocks) and mod-specific identities. Five u64 words impose a fixed 320-bit class ceiling; adding entries requires explicit capacity checks and coordinated data regeneration.
9. **RustChunk relevance:** Useful architecture for grouping block behavior without a large runtime reflection system.
10. **Decision:** **Primary:** Adaptable with regenerated target table; **Qualifiers:** Version-specific, Mod-surface, Fixed-capacity-table; **Reason:** The mapping includes later-release classes (for example Creaking Heart and other modern blocks) and mod-specific identities. Five u64 words impose a fixed 320-bit class ceiling; adding entries requires explicit capacity checks and coordinated data regeneration.
11. **Target-version implications:** This mapping is pinned to a later version than 1.20.1; newer classes must be excluded and target classes mapped exactly.
12. **Follow-up checks:** Generate class tags from 1.20.1's actual block classes; add capacity assertions and check class-chain order semantics.
13. **RustChunk implementation mapping:** Create a compact, exhaustive 1.20.1 class enum/bitset mapping generated from version-matched metadata.
14. **Evidence required before adoption:** Exhaustive coverage of all 1.20.1 blocks, duplicate/missing class mappings and bitset-capacity boundary tests.
15. **Completion state:** COMPLETE_STATIC

## 0264 — `crates/horizon-world/src/level/data.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `d63b41f63ce55ee9182cfd11c2aabd8c402e3c46`
3. **Size:** 41643 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–800; 801–1200; 1201–1228 EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Builds immutable gameplay data, state facts, tags, fluid mappings, shape references and behavior lookup tables from prepared resources.
6. **Dependencies / cross-references:** Registry JSON, gameplay-facts/block-behaviours exports, cached collision NBT, fluid registry and dynamic shape support.
7. **Implementation / logic:** Loads prepared JSON/NBT bundles, validates many registry/state counts, constructs block/tag/property/facts tables and caches shape information for runtime queries.
8. **Findings:** Several conversions use narrowing casts for exported numeric fields; unknown push reactions/instruments can silently fall back to defaults. Cache/resource loading must be version-pinned and complete. Prepared data files are large and required; missing data can change runtime behavior or fail loading.
9. **RustChunk relevance:** Central, critical data-construction path for world simulation.
10. **Decision:** **Primary:** Adaptable only with a fresh 1.20.1 data-export pipeline; **Qualifiers:** Data-integrity-critical, Cache-dependency, Narrowing-cast-risk, Version-mismatch; **Reason:** Several conversions use narrowing casts for exported numeric fields; unknown push reactions/instruments can silently fall back to defaults. Cache/resource loading must be version-pinned and complete. Prepared data files are large and required; missing data can change runtime behavior or fail loading.
11. **Target-version implications:** Every prepared data bundle and registry alignment currently corresponds to the pinned newer Starling release, not target 1.20.1.
12. **Follow-up checks:** Generate all input assets from 1.20.1, reject out-of-range numeric values before casting, make unknown enum behavior explicit and verify count/order/digests.
13. **RustChunk implementation mapping:** Build a reproducible target-version extraction pipeline plus strict runtime loader; do not hand-edit generated facts.
14. **Evidence required before adoption:** Schema validation, reproducible export hashes, malformed/out-of-range fields, missing-resource and full-registry alignment tests.
15. **Completion state:** COMPLETE_STATIC

## 0265 — `crates/horizon-world/src/level/fluids.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `7c6a00c1a3e81f930a13878d44244490abe784b7`
3. **Size:** 42672 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–800; 801–1124 EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Water/lava flow, fluid placement/replacement, waterlogging, fluid ticks and bucket interactions.
6. **Dependencies / cross-references:** Fluid registry/tags, world-state/level API, shape occlusion, scheduling and block updates.
7. **Implementation / logic:** Implements fluid tick and spread decisions, flow context, source conversion, contained-fluid behavior and water/lava placement rules.
8. **Findings:** Several correctness paths depend on caller-supplied world state, tags, shape caches and scheduling. Shape/face occlusion errors may fail open as non-occluding; mobile hot-path costs include repeated neighbour and shape queries. Mod fluid and later block cases must be filtered for Vanilla 1.20.1.
9. **RustChunk relevance:** High relevance to world simulation and block interaction.
10. **Decision:** **Primary:** Adaptable with target-specific rules and fail-safe review; **Qualifiers:** Simulation-critical, Shape-error-fallback, Host-world-dependency, Version-specific; **Reason:** Several correctness paths depend on caller-supplied world state, tags, shape caches and scheduling. Shape/face occlusion errors may fail open as non-occluding; mobile hot-path costs include repeated neighbour and shape queries. Mod fluid and later block cases must be filtered for Vanilla 1.20.1.
11. **Target-version implications:** Current fluid registry/tags and block identities are newer than target; direct use would give wrong contents and likely wrong flow semantics.
12. **Follow-up checks:** Port only 1.20.1 fluids/tags, decide fail-open vs fail-closed on shape errors, profile flow neighborhoods and validate source conversion.
13. **RustChunk implementation mapping:** Build a target-version fluid model with bounded neighbor reads and explicit host chunk-availability behavior.
14. **Evidence required before adoption:** Differential fluid-flow tests across water/lava edges, waterlogging, unloaded chunks, source conversion and shape-query failures.
15. **Completion state:** COMPLETE_STATIC

## 0266 — `crates/horizon-world/src/level/mod.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `66cf6707c5d0b9dca6ac35cc604f4c858f17e060`
3. **Size:** 83722 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–800; 801–1200; 1201–1600; 1601–2000; 2001–2110 EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Central world simulation API, host integration trait, state/event ownership and reusable simulation façade.
6. **Dependencies / cross-references:** Nearly every horizon-world subsystem, registry/facts bundles, ticks, level events, native/mod hooks and host-provided chunk/entity state.
7. **Implementation / logic:** Defines LevelAccess, Behaviours, Sim, Signals, game rules, level keys and a large set of host callback points; the host supplies storage, lighting, entities, block entities, random state, side effects and chunk tick/loading decisions.
8. **Findings:** The API is very broad and many default host methods can be behaviorally wrong if the embedding game fails to override them. Event delivery is caller-owned; storage, lighting, heightmaps and entity execution are not implemented by this crate. The size and hooks indicate significant integration work, not a standalone engine.
9. **RustChunk relevance:** Critical architectural reference for determining the host implementation burden.
10. **Decision:** **Primary:** Do not import as a standalone engine; **Qualifiers:** Integration-critical, Large-interface, Default-hook-risk, Version-specific; **Reason:** The API is very broad and many default host methods can be behaviorally wrong if the embedding game fails to override them. Event delivery is caller-owned; storage, lighting, heightmaps and entity execution are not implemented by this crate. The size and hooks indicate significant integration work, not a standalone engine.
11. **Target-version implications:** The interface and behaviors embed 26.3/NeoForge-oriented assumptions; target-version semantics and hooks require a new Vanilla 1.20.1 host contract.
12. **Follow-up checks:** Enumerate every required LevelAccess method and classify must-override vs safe default; measure object size, callback frequency and mobile runtime cost.
13. **RustChunk implementation mapping:** Design a much smaller RustChunk host interface around 1.20.1 chunks, lighting, entities, side effects and tick scheduling; port only proven algorithms.
14. **Evidence required before adoption:** Host conformance suite, default-method trap tests, event ordering, chunk-load gates and end-to-end world simulation comparisons.
15. **Completion state:** COMPLETE_STATIC

## 0267 — `crates/horizon-world/src/level/pistons.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `714d576ee0c6d7a70cc3d9c2ffe670ba9d4057fd`
3. **Size:** 42448 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–800; 801–1096 EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Piston movement, sticky structure resolution, moving piston block entities and block-event processing.
6. **Dependencies / cross-references:** Block-state facts, collision shapes, LevelAccess hooks, tick queues, neighbour updates and carried block entities.
7. **Implementation / logic:** Resolves up-to-12 block structures, branching adhesion, push/destroy lists, block entity carry, moving-piston progress, server/client block-event timing and final landing.
8. **Findings:** Complex cross-system behavior is highly sensitive to update order, client/server authority and dynamic collision state. Some failures are represented as None/false with different meanings; host hooks can refuse moves or change sticky/adhesion answers. Moving piston IDs and ticker lifecycle must align with the tick owner.
9. **RustChunk relevance:** Highly specialized but important for faithful redstone/world behavior.
10. **Decision:** **Primary:** Adaptable only after world/tick integration; **Qualifiers:** Simulation-critical, Ordering-sensitive, Client-server-asymmetry, Block-entity-lifecycle; **Reason:** Complex cross-system behavior is highly sensitive to update order, client/server authority and dynamic collision state. Some failures are represented as None/false with different meanings; host hooks can refuse moves or change sticky/adhesion answers. Moving piston IDs and ticker lifecycle must align with the tick owner.
11. **Target-version implications:** The source's block identities and hooks target later-version content/mod APIs; the algorithm must be differentially validated for 1.20.1 before adoption.
12. **Follow-up checks:** Trace MovingPiston identity allocation/removal, verify event replay order and distinguish refused vs impossible moves; test dynamic collision and carried block entities.
13. **RustChunk implementation mapping:** Implement a 1.20.1 piston subsystem only after base block updates, tick queues and block-entity ownership exist.
14. **Evidence required before adoption:** Differential push-structure fixtures, 12-block limit, sticky branches, block-entity carry, client event replay and moving collision tests.
15. **Completion state:** COMPLETE_STATIC

## 0268 — `crates/horizon-world/src/level/place.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `25f151f0f3340af85620121c602d6285ef5d3d47`
3. **Size:** 76468 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–800; 801–1200; 1201–1600; 1601–1914 EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Block item placement resolution, replacement rules, state selection, survival/obstruction checks and companion blocks.
6. **Dependencies / cross-references:** Block state table, world queries, fluid state, level hooks, sounds/events, collision/support and item-to-block registry.
7. **Implementation / logic:** Builds PlaceContext/PlacementContext, computes state according to class behavior, validates survival/obstruction, places companion halves (doors/beds/plants), and exposes a non-mutating placement preview.
8. **Findings:** Placement logic is tightly coupled to target registry/class metadata and host is_unobstructed/state hooks. Some multi-block operations perform preliminary writes (for example the upper target of DoubleHigh items) before the main write is known to succeed, deserving transactional edge-case verification. The large class chain is version-bound.
9. **RustChunk relevance:** High relevance to block interaction in a client/game engine.
10. **Decision:** **Primary:** Adaptable after target registry and transaction semantics are rebuilt; **Qualifiers:** Interaction-critical, Multi-block-state, Host-hook-dependency, Version-specific; **Reason:** Placement logic is tightly coupled to target registry/class metadata and host is_unobstructed/state hooks. Some multi-block operations perform preliminary writes (for example the upper target of DoubleHigh items) before the main write is known to succeed, deserving transactional edge-case verification. The large class chain is version-bound.
11. **Target-version implications:** Later-version block classes and placement variants cannot be presumed present in 1.20.1; target-specific behavior must be regenerated.
12. **Follow-up checks:** Validate every 1.20.1 item binding and class chain; test failed multi-block placement rollback, replaceability and host obstruction defaults.
13. **RustChunk implementation mapping:** Port a smaller placement engine generated from 1.20.1 block classes and ensure companion writes are atomic or vanilla-equivalent.
14. **Evidence required before adoption:** Differential placement tests for all 1.20.1 item blocks, support loss, waterlogging, doors/beds, obstruction and write failure.
15. **Completion state:** COMPLETE_STATIC

## 0269 — `crates/horizon-world/src/level/query.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `5b09b202a930643121e57efdf22d31d0b54b5877`
3. **Size:** 18260 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Block-state query helpers, collision/support facts, dynamic piston and shulker shapes, fluid and brightness queries.
6. **Dependencies / cross-references:** Block facts/shape tables, live LevelAccess block entity hooks and signal access.
7. **Implementation / logic:** Provides block/tag/class queries and routes dynamic support decisions through live moving-piston/shulker state, with fallback to exported static facts.
8. **Findings:** Some dynamic shape errors or missing block-entity lookups collapse to default/absent support facts; static fallback is only correct if host state and prepared shapes are aligned. A closed-shulker fallback is explicitly used where no block entity is supplied.
9. **RustChunk relevance:** Useful shared query layer, but requires accurate host state for dynamic blocks.
10. **Decision:** **Primary:** Adaptable with explicit dynamic-world contract; **Qualifiers:** Collision/support-critical, Dynamic-world-dependency, Fallback-semantics; **Reason:** Some dynamic shape errors or missing block-entity lookups collapse to default/absent support facts; static fallback is only correct if host state and prepared shapes are aligned. A closed-shulker fallback is explicitly used where no block entity is supplied.
11. **Target-version implications:** Block state IDs and collision shape mappings are version-specific and must be rebuilt for 1.20.1.
12. **Follow-up checks:** Make missing dynamic block-entity state observable; test open/closed shulker and all piston progress phases; cross-check brightness gate behavior.
13. **RustChunk implementation mapping:** Implement target-version query abstractions with explicit Option/error states instead of implicit default geometry.
14. **Evidence required before adoption:** Dynamic-support unit tests, host-missing-data tests, brightness and face-support differential tests.
15. **Completion state:** COMPLETE_STATIC

## 0270 — `crates/horizon-world/src/level/states.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `8d2544953e51ed2db08fcf0d2ea44925050e6972`
3. **Size:** 13403 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Fast block-state property lookup and state-ID arithmetic derived from the registry's Cartesian property layout.
6. **Dependencies / cross-references:** Block registry descriptors, state ID ordering, property-name interning and block metadata.
7. **Implementation / logic:** Builds contiguous state ranges and property strides, validates every registered state against computed property combinations and offers constant/arithmetic state updates.
8. **Findings:** The loader strongly checks ordering/product structure, which is valuable. However BlockId and PropKey use u16, property keys are cast to u16 without a visible checked conversion, and setters silently return the original state for missing/illegal values; caller errors can therefore be masked.
9. **RustChunk relevance:** High relevance to memory-efficient world state, provided target registry ordering is exact.
10. **Decision:** **Primary:** Adaptable after re-generating 1.20.1 registry; **Qualifiers:** Registry-order-critical, Narrowing-cast-risk, Silent-fallback; **Reason:** The loader strongly checks ordering/product structure, which is valuable. However BlockId and PropKey use u16, property keys are cast to u16 without a visible checked conversion, and setters silently return the original state for missing/illegal values; caller errors can therefore be masked.
11. **Target-version implications:** Pinned global state IDs and property ordering do not match 1.20.1; only the arithmetic design can be considered.
12. **Follow-up checks:** Add checked conversions/capacity validation, explicit error-returning setter options and exhaustive 1.20.1 state-table construction tests.
13. **RustChunk implementation mapping:** Use a generated 1.20.1 property table and validate every state ID at startup.
14. **Evidence required before adoption:** Exhaustive per-state descriptor validation, >65,535 property-key boundary and invalid-property setter tests.
15. **Completion state:** COMPLETE_STATIC

## 0271 — `crates/horizon-world/src/level/tick.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `ae8eb0d07ad99838c2f269c8aef3395a4587add7`
3. **Size:** 91560 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–800; 801–1200; 1201–1600; 1601–2000; 2001–2187 EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Scheduled block/fluid ticks, random ticks, precipitation, block behavior dispatch and supporting growth/weather/fire logic.
6. **Dependencies / cross-references:** Tick queues, level random source, world state/biome/weather APIs, fluids, block classes, neighbour updates and emitted events.
7. **Implementation / logic:** Runs scheduled block ticks then fluid ticks with a per-queue limit of 65,536; processes random-tick positions per ticking section, supports random-tick masks, and handles numerous vanilla-like block behaviors.
8. **Findings:** Several queue operations swallow errors by terminating while-let Ok loops or ignoring finish_tick results. Tick caps and callback ordering require host parity. RandomTickMask::of truncates inputs to 4096 via .take(4096) rather than rejecting a malformed longer/shorter section. Many behavior classes belong to newer releases.
9. **RustChunk relevance:** Core simulation subsystem, but depends on complete host scheduler and correct game-time/random order.
10. **Decision:** **Primary:** Do not port before implementing target tick owner; **Qualifiers:** Simulation-critical, Error-suppression, Scheduler-ordering, Version-specific; **Reason:** Several queue operations swallow errors by terminating while-let Ok loops or ignoring finish_tick results. Tick caps and callback ordering require host parity. RandomTickMask::of truncates inputs to 4096 via .take(4096) rather than rejecting a malformed longer/shorter section. Many behavior classes belong to newer releases.
11. **Target-version implications:** Tick behavior dispatch uses the newer block class map; the full block set and random ticking flags must be generated from 1.20.1.
12. **Follow-up checks:** Propagate queue errors, assert exact section length for masks, validate 65,536 scheduling semantics and host order relative to block events/pistons.
13. **RustChunk implementation mapping:** Build a RustChunk-owned 1.20.1 tick scheduler and port only target-relevant behavior cases.
14. **Evidence required before adoption:** Differential scheduled/random tick order tests, queue-cap/error cases, unloaded chunks, RNG-sequence tests and section-mask exactness.
15. **Completion state:** COMPLETE_STATIC

## 0272 — `crates/horizon-world/src/level/update.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `3a1bc4be1a4c640ae0d59b50265e42e0383fde98`
3. **Size:** 27160 bytes (pinned Git tree)
4. **Coverage:** 1–800 EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Raw block writes, storage/side-effect coordination, block removal/destruction, neighbor update queue and signal notification order.
6. **Dependencies / cross-references:** LevelAccess raw storage/hooks, tick queues, block states, piston/entity lifecycles and shape update logic.
7. **Implementation / logic:** Implements Level.setBlock-like writes, checks world bounds/chunk loaded state, updates block entities, handles neighbor/shape updates in ordered stacks and emits delayed state-change notices.
8. **Findings:** Neighbor update cap is 1,000,000 and excess updates are silently dropped by add_and_run; this is a substantial cap and should be observable. Host set_raw, loaded checks, block entity removal and callback ordering are correctness-critical. Re-entrant update stack behavior needs stress testing.
9. **RustChunk relevance:** Fundamental world mutation mechanism; inappropriate as a standalone helper without the host.
10. **Decision:** **Primary:** Adaptable only with a complete host mutation contract; **Qualifiers:** Mutation-critical, Ordering-sensitive, High-cap, Silent-drop-risk, Version-specific; **Reason:** Neighbor update cap is 1,000,000 and excess updates are silently dropped by add_and_run; this is a substantial cap and should be observable. Host set_raw, loaded checks, block entity removal and callback ordering are correctness-critical. Re-entrant update stack behavior needs stress testing.
11. **Target-version implications:** The mechanics follow newer game/NeoForge semantics; 1.20.1 update flags, callbacks and order must be independently verified.
12. **Follow-up checks:** Surface chain-cap exhaustion and update queue failures, test recursion/re-entrancy and compare exact flag handling to 1.20.1.
13. **RustChunk implementation mapping:** Implement RustChunk's world mutation transaction around version-matched chunk storage, lighting and neighbor scheduler.
14. **Evidence required before adoption:** Differential block-change ordering, one-million chain threshold, re-entrant writes, unloaded chunks and block-entity lifecycle tests.
15. **Completion state:** COMPLETE_STATIC

## 0273 — `crates/horizon-world/src/level/weather.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `8fd0d1c59864e913a5badb1becd8a868642b23bb`
3. **Size:** 5428 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Biome temperature, precipitation, rain-at-position and motion-blocking top queries feeding world weather ticks.
6. **Dependencies / cross-references:** Biome names/IDs, live worldgen features, sea level, skylight/blocklight, block tags and precipitation tick code.
7. **Implementation / logic:** Calculates motion-blocking surface, freeze/snow/rain decisions from biome temperature settings and passes a Precipitation object to tick handling.
8. **Findings:** Requires a live biome-temperature feature table and accurate host surface/lighting/sea-level queries. The top scan and snow-support rules rely on target tags and world data; without those features precipitation info is absent or can diverge.
9. **RustChunk relevance:** Useful algorithm reference, not self-contained weather implementation.
10. **Decision:** **Primary:** Adaptable after 1.20.1 biome data exists; **Qualifiers:** Worldgen-data-dependency, Lighting-dependency, Version-specific; **Reason:** Requires a live biome-temperature feature table and accurate host surface/lighting/sea-level queries. The top scan and snow-support rules rely on target tags and world data; without those features precipitation info is absent or can diverge.
11. **Target-version implications:** Biome temperature/precipitation data must be regenerated from 1.20.1; no target correctness from the current feature bundle is assumed.
12. **Follow-up checks:** Verify world-surface convention, freeze/snow thresholds, sky-light and precipitation type against target biomes and dimensions.
13. **RustChunk implementation mapping:** Integrate a small target-version weather query after biome and lighting interfaces are ready.
14. **Evidence required before adoption:** Differential rain/snow/freezing tests by biome, height, light, sea level and dimension.
15. **Completion state:** COMPLETE_STATIC

## 0274 — `crates/horizon-world/src/lib.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `70f73e7bd3ef94ae965f2bbba3a76b22372511f3`
3. **Size:** 3746 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** Crate public module surface and version data-version re-export.
6. **Dependencies / cross-references:** All horizon-world modules and horizon-core::version.
7. **Implementation / logic:** Exports a very broad collection of world, entity, item, movement, effects, combat, inventory and worldgen modules and re-exports DATA_VERSION.
8. **Findings:** This is a wide server/gameplay behavior crate rather than a small Android client world model; exporting modules does not prove each is implemented or needed. Most module contents are outside this 25-file review scope.
9. **RustChunk relevance:** Useful module inventory for dependency discovery.
10. **Decision:** **Primary:** Do not import wholesale; **Qualifiers:** Architecture-map, Scope-expansion-risk, Version-specific; **Reason:** This is a wide server/gameplay behavior crate rather than a small Android client world model; exporting modules does not prove each is implemented or needed. Most module contents are outside this 25-file review scope.
11. **Target-version implications:** Public API and DATA_VERSION follow pinned 26.3-era Starling, not 1.20.1.
12. **Follow-up checks:** Build a dependency graph of only modules required by a minimal 1.20.1 Vanilla client; keep server-only/gameplay systems out of the mobile binary.
13. **RustChunk implementation mapping:** Create a small RustChunk client crate rather than depend on the monolithic horizon-world module surface.
14. **Evidence required before adoption:** Build a minimal Android dependency graph, binary size and feature-link tests.
15. **Completion state:** COMPLETE_STATIC

## 0275 — `crates/horizon-world/src/main.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `90de49cdf3b40db325bcab12aaa205d5a1661651`
3. **Size:** 7972 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF in consecutive non-overlapping ranges where chunked.
5. **Purpose:** CLI entry point for inspecting/copying region files, NBT and storage-only block data edits.
6. **Dependencies / cross-references:** RegionFile/RegionWriter, chunk NBT, NBT codecs and compression codecs.
7. **Implementation / logic:** Provides commands for inspect, copy-region, get-block, edit-block-data, NBT copy and network-NBT copy; bounds input to 64 MiB, creates output exclusively and preserves source files by writing a new region path.
8. **Findings:** This is a developer data utility, not a Minecraft client or Android app entry point. edit-block-data explicitly bypasses lighting, heightmaps, ticks and neighbor updates. Timestamp conversion narrows Unix seconds to u32 without an explicit checked range, though region timestamps are 32-bit.
9. **RustChunk relevance:** Useful for offline world-data inspection/tooling, not for the runtime milestone.
10. **Decision:** **Primary:** Unnecessary for runtime; optional developer tool; **Qualifiers:** CLI-only, Storage-only, No-game-loop, Version-specific; **Reason:** This is a developer data utility, not a Minecraft client or Android app entry point. edit-block-data explicitly bypasses lighting, heightmaps, ticks and neighbor updates. Timestamp conversion narrows Unix seconds to u32 without an explicit checked range, though region timestamps are 32-bit.
11. **Target-version implications:** The chunk codec is pinned to a newer DATA_VERSION than target 1.20.1 and refuses mismatched chunks; the CLI does not launch or render a game.
12. **Follow-up checks:** If retained, separate the CLI from mobile libraries, validate timestamp overflow and prevent confusion between data edits and gameplay changes.
13. **RustChunk implementation mapping:** Optional RustChunk host-side diagnostic tool only; not part of Android game launch path.
14. **Evidence required before adoption:** CLI file-operation tests, 64 MiB limit, create-new behavior, path/region coordinate checks and real 1.20.1 region compatibility.
15. **Completion state:** COMPLETE_STATIC

## 0276 — `crates/horizon-world/src/registry.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `9ad697be3d21b072c722faff5036d024904341db`
3. **Size:** 24992 bytes (pinned Git tree)
4. **Coverage:** 1–400; 401–EOF; complete text read through EOF.
5. **Purpose:** 1–400; 401–EOF
6. **Dependencies / cross-references:** Registry construction and state-ID lookup from prepared registry/facts data.
7. **Implementation / logic:** Registry JSON, generated facts, property schemas, DATA_VERSION, state ordering and saved chunk palette decoding.
8. **Findings:** Validates version/alignment/defaults and caches frequent saved-state mappings in a bounded atomic table; collision-aware fallback map.
9. **RustChunk relevance:** Unknown/missing properties can resolve to a default state, concealing corrupt saves. Cache keys are bounded but only meaningful for the exact registry version/order.
10. **Decision:** **Primary:** Foundational to block-state and chunk decoding.; **Qualifiers:** Adapt after regenerating all data for 1.20.1.; **Reason:** Validates version/alignment/defaults and caches frequent saved-state mappings in a bounded atomic table; collision-aware fallback map.
11. **Target-version implications:** Registry-order-critical, Data-version-gate, Lenient-fallback, Cache-boundary
12. **Follow-up checks:** IDs, facts and DATA_VERSION belong to pinned 26.3, not 1.20.1.
13. **RustChunk implementation mapping:** Exhaustive target state mapping; make unknown properties explicit; test collision/cache paths.
14. **Evidence required before adoption:** Generate a compact 1.20.1 registry and checked state mapper.
15. **Completion state:** COMPLETE_STATIC

## 0277 — `crates/horizon-world/src/registry/data.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `1d434643f43d5a62138985da269cff2c62f2a260`
3. **Size:** 997 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF.
5. **Purpose:** 1–EOF
6. **Dependencies / cross-references:** Small registry-state descriptor and fingerprint-to-ID lookup structures.
7. **Implementation / logic:** Registry construction, state ordering and property fingerprints.
8. **Findings:** Stores vectors and fingerprint indexes, with collision handling for state lookup.
9. **RustChunk relevance:** Correctness depends on exact registry snapshot and order; fingerprints must not replace full descriptor equality when collisions occur.
10. **Decision:** **Primary:** Moderate: generic indexing pattern for compact state maps.; **Qualifiers:** Adapt only the generic index design.; **Reason:** Stores vectors and fingerprint indexes, with collision handling for state lookup.
11. **Target-version implications:** Registry-order-dependent, Hash-collision-risk, Generated-data
12. **Follow-up checks:** Every value depends on later-release source data.
13. **RustChunk implementation mapping:** Prove collision resolution compares descriptors; test deterministic generation.
14. **Evidence required before adoption:** Generate a RustChunk-owned map with version/fingerprint metadata.
15. **Completion state:** COMPLETE_STATIC

## 0278 — `crates/horizon-world/src/registry/json.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `834d1f205cb922bfa379f7168f64d270ce947d6d`
3. **Size:** 4128 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF.
5. **Purpose:** 1–EOF
6. **Dependencies / cross-references:** Block-state JSON codec for compact/default and explicit-property representations.
7. **Implementation / logic:** Registry state lookup, property schemas and default-state table.
8. **Findings:** Parses block identifiers/property maps and reconstructs registry state IDs.
9. **RustChunk relevance:** Unknown, invalid or omitted properties may silently fall back to defaults, concealing resource/data errors. Grammar and accepted properties are version-bound.
10. **Decision:** **Primary:** Useful for resource/data ingestion.; **Qualifiers:** Adapt with strict diagnostics and target schema.; **Reason:** Parses block identifiers/property maps and reconstructs registry state IDs.
11. **Target-version implications:** Parser-boundary, Silent-default-risk, Version-specific
12. **Follow-up checks:** Vocabulary and IDs are pinned to later 26.3 data.
13. **RustChunk implementation mapping:** Compare full 1.20.1 blockstate catalog; test invalid property/value cases.
14. **Evidence required before adoption:** Implement target JSON codec on generated property descriptors.
15. **Completion state:** COMPLETE_STATIC

## 0279 — `crates/horizon-world/src/worldgen.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `d36608dac69c766c345dd2668e8b462c99d1cc32`
3. **Size:** 10063 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF.
5. **Purpose:** 1–EOF
6. **Dependencies / cross-references:** Module assembly and shared decode/error helpers for noise and worldgen codecs.
7. **Implementation / logic:** Noise JSON, biome sources, dimension settings and generator modules.
8. **Findings:** Connects codecs and representations consumed by worldgen.
9. **RustChunk relevance:** An assembly boundary, not a self-contained generator; registries, noise/feature/structure resources remain external.
10. **Decision:** **Primary:** Useful subsystem inventory.; **Qualifiers:** Reference only.; **Reason:** Connects codecs and representations consumed by worldgen.
11. **Target-version implications:** Version-specific, Resource-dependent, Architecture-map
12. **Follow-up checks:** Codec names/fields follow newer Starling release.
13. **RustChunk implementation mapping:** Inventory required codecs and resources for target.
14. **Evidence required before adoption:** Build only the 1.20.1 subset required by the client.
15. **Completion state:** COMPLETE_STATIC

## 0280 — `crates/horizon-world/src/worldgen/biome.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `7847d679ba15de8d304d08213fc3a15fa8414598`
3. **Size:** 5105 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF.
5. **Purpose:** 1–EOF
6. **Dependencies / cross-references:** Biome climate parameter model and multi-noise biome source.
7. **Implementation / logic:** Biome registry, quantized climate points, dimension sampler and biome settings.
8. **Findings:** Parses climate ranges/points and supplies inputs for multi-noise biome selection.
9. **RustChunk relevance:** Quantization and biome data must match exact release; structure reusable, registry/presets are not.
10. **Decision:** **Primary:** High for biome selection and world identity.; **Qualifiers:** Adapt after target data rebuild.; **Reason:** Parses climate ranges/points and supplies inputs for multi-noise biome selection.
11. **Target-version implications:** Worldgen-data-dependency, Quantization-sensitive, Version-specific
12. **Follow-up checks:** Biome ids/parameters are 26.3, not 1.20.1.
13. **RustChunk implementation mapping:** Compare sample climate points and biome selections to Java 1.20.1.
14. **Evidence required before adoption:** Regenerate target biome registry and climate data.
15. **Completion state:** COMPLETE_STATIC

## 0281 — `crates/horizon-world/src/worldgen/biome_source.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `8120b5d58d2a593985fa778347282a1e7312c793`
3. **Size:** 3202 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF.
5. **Purpose:** 1–EOF
6. **Dependencies / cross-references:** Fixed, checkerboard and End biome-source implementations.
7. **Implementation / logic:** Biome registry, source codec and world coordinate/seed inputs.
8. **Findings:** Deterministic fixed/checkerboard/End source selection.
9. **RustChunk relevance:** Java-style coordinate/shift behavior is useful but scales and source ids require boundary validation and target data.
10. **Decision:** **Primary:** Useful small algorithm components.; **Qualifiers:** Adapt after target codecs/data.; **Reason:** Deterministic fixed/checkerboard/End source selection.
11. **Target-version implications:** Worldgen-data-dependency, Integer-shift-boundary, Version-specific
12. **Follow-up checks:** Do not reuse later-release biome IDs or presets.
13. **RustChunk implementation mapping:** Test negative coordinates, scale extremes and deterministic seeds.
14. **Evidence required before adoption:** Create 1.20.1 biome-source adapters preserving Java coordinate semantics.
15. **Completion state:** COMPLETE_STATIC

## 0282 — `crates/horizon-world/src/worldgen/generator.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `f26aa10831841ca71af27cd33997209ac2337a80`
3. **Size:** 183731 bytes (pinned Git tree)
4. **Coverage:** Consecutive non-overlapping chunks of at most 400 lines from line 1 through EOF; complete text read through EOF.
5. **Purpose:** Consecutive non-overlapping chunks of at most 400 lines from line 1 through EOF
6. **Dependencies / cross-references:** Complete terrain/noise generator, read through EOF in consecutive non-overlapping chunks of at most 400 lines.
7. **Implementation / logic:** Noise sampler, biome source, registries, block facts, aquifers, features, structures, templates, chunk access and RNG.
8. **Findings:** Staged biome/terrain sampling, noise fill, aquifer decisions, surfaces, carvers, structure query/jigsaw helpers and feature decoration.
9. **RustChunk relevance:** Assumes large prepared version-specific resource bundles. Several errors default/skip work; decorate processes FEATURES over a 3x3 area while structure generation is explicitly incomplete in that path. Not a complete Vanilla generator by itself.
10. **Decision:** **Primary:** Very high for generation workload understanding; too coupled for wholesale import.; **Qualifiers:** Do not port wholesale; selectively reimplement target algorithms.; **Reason:** Staged biome/terrain sampling, noise fill, aquifer decisions, surfaces, carvers, structure query/jigsaw helpers and feature decoration.
11. **Target-version implications:** Worldgen-critical, Resource-heavy, Error-fallback, Structure-incomplete, Version-specific
12. **Follow-up checks:** Pinned settings/features/biomes are 26.3, not 1.20.1; exact target seed parity requires version-matched generation data/order.
13. **RustChunk implementation mapping:** Differentially generate fixed 1.20.1 seeds at each stage; make skipped errors observable.
14. **Evidence required before adoption:** Implement staged 1.20.1 generation only if required; otherwise use server-provided chunks first.
15. **Completion state:** COMPLETE_STATIC

## 0283 — `crates/horizon-assets/src/bake.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `8aaa29e2d75be965fdfdd247e8e64c87bd2936ea`
3. **Size:** 25762 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF.
5. **Purpose:** 1–EOF
6. **Dependencies / cross-references:** Bakes model cuboids into quads, transformations, culling and lighting metadata.
7. **Implementation / logic:** Model elements, texture atlas, renderer quad format, ambient occlusion and light sampler.
8. **Findings:** Transforms model faces, applies rotations/display transforms, emits quads and face/AO/cull metadata.
9. **RustChunk relevance:** Depends on external renderer/atlas/light sampling; baking alone cannot render a world. Culling/AO must match target Java.
10. **Decision:** **Primary:** High for asset-to-mesh architecture.; **Qualifiers:** Adapt after renderer and 1.20.1 resources.; **Reason:** Transforms model faces, applies rotations/display transforms, emits quads and face/AO/cull metadata.
11. **Target-version implications:** Render-pipeline-dependency, Geometry-sensitive, Version-specific
12. **Follow-up checks:** Model/display semantics must come from 1.20.1 resources.
13. **RustChunk implementation mapping:** Compare face/UV/rotation/AO with target reference models.
14. **Evidence required before adoption:** Build a compact RustChunk quad baker for Android GPU input.
15. **Completion state:** COMPLETE_STATIC

## 0284 — `crates/horizon-assets/src/blockstate.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `1e0c304a52a178dde34579a77b9f7562c834bd3a`
3. **Size:** 9862 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF.
5. **Purpose:** 1–EOF
6. **Dependencies / cross-references:** Blockstate JSON variants/multipart selection and weighted model references.
7. **Implementation / logic:** Block registry/property keys, model resolver, resource packs and random selection.
8. **Findings:** Parses variants and multipart predicates and chooses weighted models.
9. **RustChunk relevance:** Resource keys are version-specific; deterministic random source needed for matching block visuals.
10. **Decision:** **Primary:** High for connecting states to models.; **Qualifiers:** Adapt with target resource set.; **Reason:** Parses variants and multipart predicates and chooses weighted models.
11. **Target-version implications:** Version-specific, Resource-dependent, Random-selection
12. **Follow-up checks:** Later source model variants are not 1.20.1.
13. **RustChunk implementation mapping:** Test all target variants, multipart predicates and missing models.
14. **Evidence required before adoption:** Implement 1.20.1 blockstate parser using RustChunk resolver.
15. **Completion state:** COMPLETE_STATIC

## 0285 — `crates/horizon-assets/src/item_model.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `6a68b2559b579bbbe760b6a2fe6437fbb7930381`
3. **Size:** 82104 bytes (pinned Git tree)
4. **Coverage:** Consecutive non-overlapping chunks of at most 400 lines from line 1 through EOF; complete text read through EOF.
5. **Purpose:** Consecutive non-overlapping chunks of at most 400 lines from line 1 through EOF
6. **Dependencies / cross-references:** Large item model-tree evaluator, fully read in sequential chunks through EOF.
7. **Implementation / logic:** Item components/registry, resolver, texture atlas, rendering context and ItemEnv.
8. **Findings:** Evaluates conditional/select/range/dispatch nodes and special bundle/fluid/foil models using stack and environment state.
9. **RustChunk relevance:** ItemEnv has many default false/zero/None values; host must populate them or wrong branches render. Several component/model nodes are later-version only; meaningful nonzero context is required in some branches.
10. **Decision:** **Primary:** High for inventory/held-item rendering architecture.; **Qualifiers:** Adapt selected 1.20.1 subset only.; **Reason:** Evaluates conditional/select/range/dispatch nodes and special bundle/fluid/foil models using stack and environment state.
11. **Target-version implications:** Version-specific, Host-context-required, Render-pipeline-dependency
12. **Follow-up checks:** Later item model/component schema cannot be treated as 1.20.1.
13. **RustChunk implementation mapping:** Enumerate environment fields, map target host values and test zero/missing context.
14. **Evidence required before adoption:** Implement 1.20.1 item model subset with explicit immutable render context.
15. **Completion state:** COMPLETE_STATIC

## 0286 — `crates/horizon-assets/src/lib.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `387bc1beefb56d804e2f425c78dbacd02b1e7d1b`
3. **Size:** 386 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF.
5. **Purpose:** 1–EOF
6. **Dependencies / cross-references:** Public crate module exports and boundary.
7. **Implementation / logic:** Bake, blockstates, item models, custom loaders, models, resolver and resource sources.
8. **Findings:** Exports public modules and forbids unsafe code.
9. **RustChunk relevance:** Module exports do not provide renderer, GPU, atlas, asset bootstrap or Android lifecycle integration; broad module surface includes nonessential features.
10. **Decision:** **Primary:** Useful module inventory.; **Qualifiers:** Reference only.; **Reason:** Exports public modules and forbids unsafe code.
11. **Target-version implications:** Architecture-map, Integration-boundary
12. **Follow-up checks:** Exports follow later release.
13. **RustChunk implementation mapping:** Map transitive dependencies for minimal client renderer.
14. **Evidence required before adoption:** Create narrow RustChunk asset crate.
15. **Completion state:** COMPLETE_STATIC

## 0287 — `crates/horizon-assets/src/model.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `214548b03cc537a6c56f3fe53b91b24620f79187`
3. **Size:** 24388 bytes (pinned Git tree)
4. **Coverage:** 1–686 EOF; complete text read through EOF.
5. **Purpose:** 1–686 EOF
6. **Dependencies / cross-references:** 686 lines through EOF.
7. **Implementation / logic:** Model JSON, cuboids/faces, vectors/matrices, texture refs, display contexts and custom loader registry.
8. **Findings:** Parses elements/faces/transforms/display contexts and loader-specific model data; preserves inheritance/null cases.
9. **RustChunk relevance:** Many values are clamped to broad ranges, potentially hiding malformed assets; supports NeoForge/custom loaders and newer display contexts not present in target Vanilla.
10. **Decision:** **Primary:** High for generic JSON-to-model step.; **Qualifiers:** Adapt with strict target parser and loader allowlist.; **Reason:** Parses elements/faces/transforms/display contexts and loader-specific model data; preserves inheritance/null cases.
11. **Target-version implications:** Parser-boundary, Numeric-clamp, Custom-loader, Version-specific
12. **Follow-up checks:** 1.20.1 schema and loader set differ.
13. **RustChunk implementation mapping:** Test merge/inheritance, reject out-of-range values and whitelist loaders.
14. **Evidence required before adoption:** Reuse cuboid/face structs with 1.20.1 parser; omit mods initially.
15. **Completion state:** COMPLETE_STATIC

## 0288 — `crates/horizon-assets/src/model_loaders.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `57143f57cc10f92823b73ec9988568b1af64a6fe`
3. **Size:** 1937 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF.
5. **Purpose:** 1–EOF
6. **Dependencies / cross-references:** 1–EOF.
7. **Implementation / logic:** Registry of custom model loaders and extension callbacks.
8. **Findings:** Resolver, loader identifiers, resource packs and custom model providers.
9. **RustChunk relevance:** Stores loader implementations behind lock-protected state and dispatches by identifier.
10. **Decision:** **Primary:** Extension framework, not needed by Vanilla; adds synchronization/callback side effects to the minimum client.; **Qualifiers:** Low initially.; **Reason:** Resolver, loader identifiers, resource packs and custom model providers.
11. **Target-version implications:** Exclude from Vanilla MVP; future plugin boundary only.
12. **Follow-up checks:** Mod-surface, Locking, Scope-expansion-risk
13. **RustChunk implementation mapping:** NeoForge-era extension API is outside 1.20.1 Vanilla.
14. **Evidence required before adoption:** Check whether any target Vanilla assets actually require custom loaders.
15. **Completion state:** COMPLETE_STATIC

## 0289 — `crates/horizon-assets/src/resolve.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `9cd763548a33966853ef824ff862c71a383e9f57`
3. **Size:** 36889 bytes (pinned Git tree)
4. **Coverage:** Consecutive non-overlapping chunks through EOF; complete text read through EOF.
5. **Purpose:** Consecutive non-overlapping chunks through EOF
6. **Dependencies / cross-references:** Complete resolver read through EOF in consecutive chunks.
7. **Implementation / logic:** Model JSON, layered resources, texture aliases, custom loaders, OBJ/MTL, bake cache.
8. **Findings:** Resolves parent inheritance/texture indirection with cycle detection; dispatches loaders and caches resolved models.
9. **RustChunk relevance:** Composite nesting is bounded at depth 8; unknown loaders log/fallback; OBJ failures may result in no model. Cache invalidation/resource generation and missing resources need diagnostics; loader set is newer.
10. **Decision:** **Primary:** High for dependency resolution.; **Qualifiers:** Adapt with narrow target loader set and cache hardening.; **Reason:** Resolves parent inheritance/texture indirection with cycle detection; dispatches loaders and caches resolved models.
11. **Target-version implications:** Resource-resolution, Cycle-detection, Cache-invalidation, Custom-loader, Version-specific
12. **Follow-up checks:** Built-in model ids and loader formats are 26.3/NeoForge.
13. **RustChunk implementation mapping:** Test cycles, missing assets, pack overrides, depth limits and generation invalidation.
14. **Evidence required before adoption:** Implement deterministic 1.20.1 resolver with resource-generation-aware cache keys.
15. **Completion state:** COMPLETE_STATIC

## 0290 — `crates/horizon-assets/src/resource_source.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `1be6c0ac97b38a75fc04eb616c7b660dda7c314e`
3. **Size:** 38376 bytes (pinned Git tree)
4. **Coverage:** Consecutive non-overlapping chunks through EOF; complete text read through EOF.
5. **Purpose:** Consecutive non-overlapping chunks through EOF
6. **Dependencies / cross-references:** Complete resource-source implementation read through EOF in consecutive chunks.
7. **Implementation / logic:** Filesystem/ZIP sources, overlays, resource stack, fingerprints/generations and loaders.
8. **Findings:** Provides directory/ZIP/prefix/index sources, safe relative paths, bounded reads, symlink handling, layered priority and cache generation tracking.
9. **RustChunk relevance:** Some filesystem canonicalization/read failures are silently skipped. Path checks are strong but require fuzzing; cache generation must observe every content mutation. Strong reusable architecture.
10. **Decision:** **Primary:** Very high for Java assets and resource packs.; **Qualifiers:** Adapt with explicit errors/mobile limits.; **Reason:** Provides directory/ZIP/prefix/index sources, safe relative paths, bounded reads, symlink handling, layered priority and cache generation tracking.
11. **Target-version implications:** Filesystem-boundary, Cache-invalidation, Resource-budget, Error-suppression
12. **Follow-up checks:** Android scoped storage/SAF needs host adapter; priority/schema must match 1.20.1.
13. **RustChunk implementation mapping:** Fuzz traversal/symlink races, overlays, invalidation and propagate inaccessible-file errors; reduce budgets for A22.
14. **Evidence required before adoption:** Use ResourceSource abstraction over APK/private files with deterministic overlays.
15. **Completion state:** COMPLETE_STATIC

## 0291 — `crates/horizon-assets/src/zip.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `9606bb5f47b93d2c38f1d30dc76cc3be01d96401`
3. **Size:** 36859 bytes (pinned Git tree)
4. **Coverage:** Consecutive non-overlapping chunks through EOF; complete text read through EOF.
5. **Purpose:** Consecutive non-overlapping chunks through EOF
6. **Dependencies / cross-references:** ZIP implementation read through EOF in sequential chunks.
7. **Implementation / logic:** ZIP central directory, positional reads, Deflate decoder, CRC/path validation and ResourceSource.
8. **Findings:** Lazy index; supports Stored/Deflate, 128 MiB per-entry and 4 GiB total advertised expansion caps.
9. **RustChunk relevance:** ZIP64 incomplete and CRC validation absent; 4 GiB aggregate limit is excessive on mobile; some compressed data paths are materialized in memory. High resource-exhaustion risk.
10. **Decision:** **Primary:** High for loading Java assets.; **Qualifiers:** Adapt only after hardening.; **Reason:** Lazy index; supports Stored/Deflate, 128 MiB per-entry and 4 GiB total advertised expansion caps.
11. **Target-version implications:** Archive-parser, Resource-exhaustion, ZIP64-incomplete, Integrity-check
12. **Follow-up checks:** Resource ZIPs need Android-sized limits; explicit ZIP64 policy required.
13. **RustChunk implementation mapping:** Validate CRC/offsets, ZIP64 or reject clearly, cap total RAM and stream compressed data.
14. **Evidence required before adoption:** Implement bounded Android-aware ZIP reader.
15. **Completion state:** COMPLETE_STATIC

## 0292 — `crates/horizon-items/src/blocks.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `f0bf529d89a3053d345aaffbda681f1ef5478f30`
3. **Size:** 25895 bytes (pinned Git tree)
4. **Coverage:** 1–EOF; complete text read through EOF.
5. **Purpose:** 1–EOF
6. **Dependencies / cross-references:** Complete block-facts loader through EOF.
7. **Implementation / logic:** Block registry/state IDs, generated facts, collision shapes and world query consumers.
8. **Findings:** Loads compact per-block solidity/air/fluid/behavior facts.
9. **RustChunk relevance:** Narrowing numeric conversions are not uniformly checked; unknown identifiers can default to air. Requires exact registry/facts pairing.
10. **Decision:** **Primary:** High for rendering/collision queries.; **Qualifiers:** Adapt after target data export.; **Reason:** Loads compact per-block solidity/air/fluid/behavior facts.
11. **Target-version implications:** Generated-data-integrity, Narrowing-cast, Silent-default-risk, Version-specific
12. **Follow-up checks:** Tables are 26.3; IDs/facts cannot be reused for 1.20.1.
13. **RustChunk implementation mapping:** Exhaustively compare each fact to target registry/Java behavior.
14. **Evidence required before adoption:** Generate compact facts from 1.20.1 assets.
15. **Completion state:** COMPLETE_STATIC

## 0293 — `crates/horizon-items/src/enchant.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `49ce5a98c285dc0c280f1d427399483ea5e1ccc8`
3. **Size:** 90597 bytes (pinned Git tree)
4. **Coverage:** Consecutive non-overlapping chunks through EOF; complete text read through EOF.
5. **Purpose:** Consecutive non-overlapping chunks through EOF
6. **Dependencies / cross-references:** Enchantment registry/selection implementation read through EOF in consecutive chunks.
7. **Implementation / logic:** Item defaults/registry, enchantment tags, costs/effects, predicates, damage and attributes.
8. **Findings:** Parses definitions and weighted-compatible enchantment selection/effect metadata using supplied RNG.
9. **RustChunk relevance:** Version-bound effect schema. Some malformed records skip/default; numeric costs/levels need bounds; recursive tag expansion has depth cap and may silently yield empty. RNG order and compatibility are critical.
10. **Decision:** **Primary:** Useful model of enchant/loot semantics but not MVP rendering/network.; **Qualifiers:** Adapt only after target registry/schema rebuilt.; **Reason:** Parses definitions and weighted-compatible enchantment selection/effect metadata using supplied RNG.
11. **Target-version implications:** Version-specific, RNG-sensitive, Parser-boundary, Silent-skip
12. **Follow-up checks:** 26.3 component-oriented data differs from 1.20.1 enchantment NBT and definitions.
13. **RustChunk implementation mapping:** Compare full 1.20.1 enchantment set/tags/costs; test cyclic/deep tags, numeric extremes and seeded selection.
14. **Evidence required before adoption:** Build focused 1.20.1 enchantment model only where needed.
15. **Completion state:** COMPLETE_STATIC

## 0294 — `crates/horizon-items/src/equipment.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `3288b3f31a1d4a51ee68486a052c9460172ef01c`
3. **Size:** 4868 bytes (pinned Git tree)
4. **Coverage:** 1–141 EOF; complete text read through EOF.
5. **Purpose:** 1–141 EOF
6. **Dependencies / cross-references:** 141 lines through EOF.
7. **Implementation / logic:** Equipment slot arrays and entity equipment save/load compound.
8. **Findings:** Keeps eight slots, safe indexed get/set/take, reads/writes named NBT entries and omits empty compound.
9. **RustChunk relevance:** Some slots represent newer body/saddle semantics; malformed/unknown item tags are ignored and become absent without diagnostics.
10. **Decision:** **Primary:** Moderate for entity/inventory presentation.; **Qualifiers:** Adapt against target entity slot schema.; **Reason:** Keeps eight slots, safe indexed get/set/take, reads/writes named NBT entries and omits empty compound.
11. **Target-version implications:** NBT-boundary, Slot-version-specific, Lenient-decode
12. **Follow-up checks:** Verify which 1.20.1 entities use each slot; data encoding elsewhere is newer.
13. **RustChunk implementation mapping:** Compare equipment NBT for players and representative 1.20.1 mobs.
14. **Evidence required before adoption:** Use only target-required slots and strict item NBT decoder.
15. **Completion state:** COMPLETE_STATIC

## 0295 — `crates/horizon-items/src/item_data.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `4bee9de8889eafb98f5c41aad39b4fbfac4f06b9`
3. **Size:** 151996 bytes (pinned Git tree)
4. **Coverage:** Consecutive non-overlapping chunks of at most 400 lines through EOF; complete text read through EOF.
5. **Purpose:** Consecutive non-overlapping chunks of at most 400 lines through EOF
6. **Dependencies / cross-references:** Large component codec read fully through EOF in sequential chunks.
7. **Implementation / logic:** NBT tags, item defaults, potion/effects, enchantments, books, trims, fireworks, bundles/maps/containers, text codecs and network/save forms.
8. **Findings:** Defines StackData and structured encode/decode for a wide range of persistent Data Components; preserves removals and canonicalizes saves.
9. **RustChunk relevance:** This is a later Data Components schema; 1.20.1 uses older item NBT conventions. Numeric casts/durations/slots need stricter bounds; malformed optional values may skip/default and nested list limits vary. Registry/default context is required.
10. **Decision:** **Primary:** High reference for persistence concepts, not directly compatible.; **Qualifiers:** Do not port wholesale; write target item NBT codec.; **Reason:** Defines StackData and structured encode/decode for a wide range of persistent Data Components; preserves removals and canonicalizes saves.
11. **Target-version implications:** Item-persistence-critical, Major-version-mismatch, Narrowing-cast, Nested-resource-limit
12. **Follow-up checks:** 1.20.1 predates this component schema; component ids/save formats cannot be copied.
13. **RustChunk implementation mapping:** Create real 1.20.1 fixtures; test overflow and nested caps.
14. **Evidence required before adoption:** RustChunk-specific 1.20.1 ItemStack representation; keep client visual data separate.
15. **Completion state:** COMPLETE_STATIC

## 0296 — `crates/horizon-items/src/item_data/component_values.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `ec7cbedccb63490faaeb55d9b3f4970bb372d1c8`
3. **Size:** 5191 bytes (pinned Git tree)
4. **Coverage:** 1–139 EOF; complete text read through EOF.
5. **Purpose:** 1–139 EOF
6. **Dependencies / cross-references:** 139 lines through EOF.
7. **Implementation / logic:** Validates resource identifiers, named/direct holder sets and damage-resistant references.
8. **Findings:** NBT Tag, identifier parser, registries/tags.
9. **RustChunk relevance:** Checks tag/id membership in selected registry, preserves ordered direct holder sets and compares semantic identifiers.
10. **Decision:** **Primary:** Strict membership is useful; component names and damage registry semantics are version-specific. Primitive arrays accepted only when empty; inline values rejected.; **Qualifiers:** Generic validation pattern.; **Reason:** NBT Tag, identifier parser, registries/tags.
11. **Target-version implications:** Adapt codec pattern after target schema.
12. **Follow-up checks:** Registry-boundary, Schema-version-specific, Strict-validation
13. **RustChunk implementation mapping:** Damage-resistant component is newer than 1.20.1.
14. **Evidence required before adoption:** Test empty arrays, duplicate/order rules, malformed ids and missing registry refs.
15. **Completion state:** COMPLETE_STATIC

## 0297 — `crates/horizon-items/src/item_nbt.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `57e9f69e1f1e162d538d3361db6fee7a6ea7e773`
3. **Size:** 22216 bytes (pinned Git tree)
4. **Coverage:** 1–300; 301–563 EOF; complete text read through EOF.
5. **Purpose:** 1–300; 301–563 EOF
6. **Dependencies / cross-references:** 1–300; 301–563 EOF.
7. **Implementation / logic:** Converts item stacks and components to/from NBT save representation.
8. **Findings:** ItemStack, StackData, NBT compound/tag codec.
9. **RustChunk relevance:** Serializes item id/count/damage and structured component data, reconstructs typed stack values.
10. **Decision:** **Primary:** Coupled to newer Data Components; unknown/malformed values may be lost or rejected; field widths/defaults require target-specific rules. Not a 1.20.1 migration layer.; **Qualifiers:** High architectural relevance for persistence.; **Reason:** ItemStack, StackData, NBT compound/tag codec.
11. **Target-version implications:** Adapt codec strategy only; replace schema.
12. **Follow-up checks:** NBT-boundary, Major-version-mismatch, Data-loss-risk
13. **RustChunk implementation mapping:** 1.20.1 ItemStack NBT shape differs materially.
14. **Evidence required before adoption:** Compare every serialized field with Java 1.20.1 fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0298 — `crates/horizon-items/src/items.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `be6785da0db9e0b3e9713cf9b8f784cec8390827`
3. **Size:** 205636 bytes (pinned Git tree)
4. **Coverage:** Consecutive non-overlapping chunks of at most 400 lines through EOF; complete text read through EOF.
5. **Purpose:** Consecutive non-overlapping chunks of at most 400 lines through EOF
6. **Dependencies / cross-references:** Full 205,636-byte implementation read through EOF in consecutive non-overlapping chunks.
7. **Implementation / logic:** Item catalog/defaults, tags, loot, enchantment integration, item use/tool metadata and stack behavior.
8. **Findings:** Item registry JSON, loot tables, enchantments, NBT, block registry/facts, RNG, overlays and host location/entity callbacks.
9. **RustChunk relevance:** Loads item metadata and content tags, evaluates weighted/nested/dynamic loot, modifiers, equipment/tool stats, songs/instruments and item behavior.
10. **Decision:** **Primary:** Version-bound later components/mod hooks. location_check defaults true without host callback (fail-open). Numeric conversions/ranges sometimes unchecked. max_stack accepts zero while loot split subtracts it in a loop, risking non-termination. Loot roll/candidate counts and RNG bounds need limits.; **Qualifiers:** Very high for inventory/loot understanding, but not wholesale portable.; **Reason:** Item registry JSON, loot tables, enchantments, NBT, block registry/facts, RNG, overlays and host location/entity callbacks.
11. **Target-version implications:** Do not import wholesale; extract validated target rules.
12. **Follow-up checks:** Item-system-critical, Major-version-mismatch, Fail-open-predicate, Unchecked-cast, Infinite-loop-risk, Resource-boundary
13. **RustChunk implementation mapping:** 1.20.1 predates these component schemas and has different IDs/loot data. Re-extract defaults, tags and loot tables from 1.20.1; omit mod hooks.
14. **Evidence required before adoption:** Enforce max_stack >=1; fail explicitly when location context absent; cap rolls/depth/candidates; validate casts/RNG; compare seeded loot to Java.
15. **Completion state:** COMPLETE_STATIC

## 0299 — `crates/horizon-items/src/lib.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `69875701063e85e0ab495603fae04f2f22828b9c`
3. **Size:** 889 bytes (pinned Git tree)
4. **Coverage:** 1–31 EOF; complete text read through EOF.
5. **Purpose:** 1–31 EOF
6. **Dependencies / cross-references:** 31 lines through EOF.
7. **Implementation / logic:** Exports public modules for blocks/items, item data, NBT, equipment, enchantments, mining and related helpers.
8. **Findings:** Item and block registries, stack codecs, components, loot, combat and extension systems.
9. **RustChunk relevance:** Sets crate API surface and forbids unsafe code.
10. **Decision:** **Primary:** Includes broad gameplay/mod helpers not all needed in Vanilla Android; exports do not prove dependency completeness or runtime readiness.; **Qualifiers:** Module inventory only.; **Reason:** Item and block registries, stack codecs, components, loot, combat and extension systems.
11. **Target-version implications:** Reference only; keep RustChunk API narrow.
12. **Follow-up checks:** Architecture-map, Scope-expansion-risk, Version-specific
13. **RustChunk implementation mapping:** Export set follows later release.
14. **Evidence required before adoption:** Build a minimal target dependency graph before importing crates.
15. **Completion state:** COMPLETE_STATIC

## 0300 — `crates/horizon-items/src/mining.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `59720d750f4a515231b721046c1a29b644b8fd76`
3. **Size:** 9539 bytes (pinned Git tree)
4. **Coverage:** 1–248 EOF; complete text read through EOF.
5. **Purpose:** 1–248 EOF
6. **Dependencies / cross-references:** 248 lines through EOF.
7. **Implementation / logic:** Pure calculations for player mining speed, block-break progress and correct-tool requirement.
8. **Findings:** Item tool speed, block hardness/harvest, player effects/attributes, water and ground state.
9. **RustChunk relevance:** Applies efficiency, effects, break-speed attributes, submerged factor and airborne penalty; progress uses harvest/non-harvest divisors.
10. **Decision:** **Primary:** Compact portable math, but inputs are trusted. hardness zero intentionally yields instant progress; other negative values and NaN/Infinity are not normalized. Host must supply target attributes/effects correctly.; **Qualifiers:** High for block interaction once player/world state exists.; **Reason:** Item tool speed, block hardness/harvest, player effects/attributes, water and ground state.
11. **Target-version implications:** Adapt with input validation and target host mapping.
12. **Follow-up checks:** Gameplay-math, Host-input-trust, Floating-point-edge
13. **RustChunk implementation mapping:** Confirm operation order/attribute set against Java 1.20.1.
14. **Evidence required before adoption:** Test invalid hardness/modifiers and target break-time fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0301 — `crates/horizon-client-core/examples/nbt_path_reader_probe.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `2e24857763a6d03586d11a97c54bdfb050f17921`
3. **Size:** 929 bytes (pinned Git tree)
4. **Coverage:** 1–22 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** A newline-delimited JSON probe around NbtPath::parse_prefix; it reports the parsed cursor and path bytes or a structured parse error.
6. **Dependencies / cross-references:** horizon-client-core::nbt_path; serde_json; process stdin/stdout.
7. **Implementation / logic:** Reads one JSON request per line, parses the path prefix, and emits a compact success/error response suitable for an external compatibility harness.
8. **Findings:** An executable probe/fixture rather than runtime client logic. Its protocol is useful for differential tests, but no Java 1.20.1 oracle or invocation contract is embedded here.
9. **RustChunk relevance:** Useful only for building a target-version regression harness for NBT-path parsing; it does not belong in the Android runtime.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only, Reference; **Reason:** This is a standalone parser probe, not gameplay or client infrastructure.
11. **Target-version implications:** No production API compatibility claim. Its expected parse results must be regenerated/verified against Java 1.20.1 before reuse as an oracle.
12. **Follow-up checks:** Identify the harness that consumes this JSONL protocol; compare cursor/error output against 1.20.1 Brigadier NbtPathArgument.
13. **RustChunk implementation mapping:** Optional test-tooling under a RustChunk-owned parser parity suite; exclude from the shipping app.
14. **Evidence required before adoption:** Harness source, target-side oracle corpus, malformed-input coverage and a reproducible test run.
15. **Completion state:** COMPLETE_STATIC

## 0302 — `crates/horizon-client-core/src/block_entity_nbt.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `538f67adf124ae16f549f27f650b9f0b6d84700d`
3. **Size:** 45685 bytes (pinned Git tree)
4. **Coverage:** 1–1181 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Maps structured block-entity state to/from NBT for the engine's supported block-entity kinds, including defaults, item slots, sign text, containers, and special entities.
6. **Dependencies / cross-references:** horizon_core::nbt::{Tag,Compound}; block_entity_types registry; item stack/component codecs; entity/block state and component representations.
7. **Implementation / logic:** Uses typed per-kind field readers/writers and default values, supports conversion/coercion helpers, and overlays selected serialized fields while preserving fields outside the typed model.
8. **Findings:** The catalog and persisted field conventions are pinned to Starling 26.3. It uses later item data-component structure (`count`/`components`) and modern sign/jukebox/sculk-era types; it cannot represent 1.20.1 legacy item `Count`/`tag` and old sign text layout unchanged. Unknown-field preservation is valuable but depends on merge precedence and field allowlists. Narrowing casts and slot/list behavior require adversarial tests.
9. **RustChunk relevance:** Block entities are essential to a playable Minecraft world and save/network parity, but this exact catalogue is not the approved 1.20.1 schema.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Version-specific, Reference; **Reason:** The per-type persisted schema and item codec assumptions are from 26.3; retain the architectural pattern only.
11. **Target-version implications:** BLOCKED for direct adoption until each supported block entity and its NBT layout is compared with Java 1.20.1 Vanilla.
12. **Follow-up checks:** Build a 1.20.1 block-entity matrix; check sign front/back, containers and slot numbering, furnace, banner, skull, spawner, beacon, command block and structure block; fuzz malformed/missing fields, overflow casts and unknown-field merge behavior.
13. **RustChunk implementation mapping:** Future world/block-entity persistence pillar, implemented against 1.20.1 registries and codecs.
14. **Evidence required before adoption:** Version-pinned Java 1.20.1 save fixtures, round-trip/property tests, malformed-NBT tests, unknown-field preservation tests and license/provenance review.
15. **Completion state:** COMPLETE_STATIC

## 0303 — `crates/horizon-client-core/src/block_entity_types.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `edc386b0d00e89f6aae532e2e3e02715c0222e8d`
3. **Size:** 12368 bytes (pinned Git tree)
4. **Coverage:** 1–342 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Defines the block-entity type catalogue and lookup/registration state, including names, block membership, templates and factory-kind metadata.
6. **Dependencies / cross-references:** NBT block-entity codec; block identifiers/registry; OnceLock and Arc shared state; per-type templates/factories.
7. **Implementation / logic:** Builds a process-lifetime registry with canonical type declarations and lookup by name/id, retaining declared membership and template/factory classification.
8. **Findings:** Registry identity and assigned wire ids depend on deterministic registration order and the registry is frozen after initialization. The table reflects 26.3-era types; a one-time global registry complicates test isolation and dynamic content reload.
9. **RustChunk relevance:** A block-entity type registry is required to decode block entities and route them to the right state handler.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** The registry/factory separation is reusable, but its type set and ids must come from 1.20.1.
11. **Target-version implications:** Do not reuse 26.3 registry ordinals or type membership for 1.20.1. The target's exact block-entity type map is required.
12. **Follow-up checks:** Trace all registration call sites, verify deterministic ids, test unknown types and duplicate registrations, and decide whether the target runtime needs reloadable registries.
13. **RustChunk implementation mapping:** World pillar: RustChunk-owned block-entity registry and factory dispatch.
14. **Evidence required before adoption:** 1.20.1 registry dump/source comparison, stable-id tests, duplicate/unknown-type tests and process/reload lifecycle tests.
15. **Completion state:** COMPLETE_STATIC

## 0304 — `crates/horizon-client-core/src/bossbar.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `f5d8031bdd7d902eb41105341600d54b3ab4f87d`
3. **Size:** 7724 bytes (pinned Git tree)
4. **Coverage:** 1–224 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Represents and persists custom boss events, including title, progress, color/overlay, player membership and visibility/audio/fog flags.
6. **Dependencies / cross-references:** Text/component model; UUID conversion; NBT Tag codec; ordered player set.
7. **Implementation / logic:** Converts boss-event state to/from NBT, normalizes progress and enum values, and derives stable UUID-like identities for custom events.
8. **Findings:** The serialized field set includes modern flags such as boss music and world fog and is not the 1.20.1 boss-event wire/save schema. Hash-derived identity is deterministic but must not be confused with a server-issued UUID contract. Progress clamping and invalid floats need parity checks.
9. **RustChunk relevance:** Boss bars are a visible HUD feature and require correct protocol state, player membership and title rendering.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Version-specific, Reference; **Reason:** The modern event schema and custom identity approach cannot be assumed to match Java 1.20.1.
11. **Target-version implications:** BLOCKED pending exact target packet/event fields and boss-bar lifecycle comparison.
12. **Follow-up checks:** Compare 1.20.1 clientbound boss event actions; test add/update/remove ordering, duplicate UUIDs, progress NaN/infinity, player join/leave and reconnect.
13. **RustChunk implementation mapping:** Potential HUD/status subsystem after the target protocol and text model are frozen.
14. **Evidence required before adoption:** 1.20.1 packet fixtures, lifecycle tests, UUID collision analysis and rendering integration tests.
15. **Completion state:** COMPLETE_STATIC

## 0305 — `crates/horizon-client-core/src/component.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `ed3569e607ba058c951ba90d00a669fb89454202`
3. **Size:** 58862 bytes (pinned Git tree)
4. **Coverage:** 1–1451 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Parses SNBT/JSON text-component input and converts structured components into styled spans, including translations, selectors, hover/click metadata and inline objects.
6. **Dependencies / cross-references:** text::{Text,Style,Origin,ClickEvent,InlineObject}; NBT and JSON codecs; language manager; identifier parser; entity/selector resolution hooks.
7. **Implementation / logic:** Uses a bounded-depth SNBT parser, structured component decoding, origin-aware event parsing, iterative JSON cloning/discard, and resolution hooks for selector/nbt content. Remote file-open actions are rejected and remote URLs are restricted to http/https schemes.
8. **Findings:** The component schema contains later-era click actions and metadata (`show_dialog`, custom actions, shadow colors, inline objects) and does not map directly to 1.20.1 chat components. The SNBT parser has its own accepted grammar and numeric rules; URI validation is scheme-level, so URL handling still needs host-side validation. Iterative clone/discard and depth limits are robust design elements.
9. **RustChunk relevance:** Chat, signs, tooltips, names and HUD text are central to client usability; remote component events are also a trust boundary.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Preserve bounded parsing and per-node trust provenance, but rebuild the component codec and allowed events against 1.20.1.
11. **Target-version implications:** BLOCKED for wire-format adoption until 1.20.1 component JSON/NBT and ClickEvent/HoverEvent codecs are matched.
12. **Follow-up checks:** Audit all build/render branches after selected sources; compare legacy camelCase and modern snake_case event behavior; test malicious/deep components, selector expansion, URI parsing, hover recursion and JSON round trips.
13. **RustChunk implementation mapping:** Client-core text/component pillar; separate parser, semantic model and presentation, with server text permanently untrusted.
14. **Evidence required before adoption:** Java 1.20.1 codec fixtures, differential parser tests, fuzz/depth tests, trust-boundary tests and security review.
15. **Completion state:** COMPLETE_STATIC

## 0306 — `crates/horizon-client-core/src/fastutil_order.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `05e12af79bdad68c2939d99026d08b49078ea00a`
3. **Size:** 8555 bytes (pinned Git tree)
4. **Coverage:** 1–270 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Reproduces relevant Java/fastutil map and set iteration orders used where serialization or UI iteration order must match Java.
6. **Dependencies / cross-references:** Java String hashing semantics over UTF-16; open-addressed slot table; hash-set bucket/insertion ordering; scoreboard and NBT serializers.
7. **Implementation / logic:** Implements Java-compatible hash calculations and deterministic ordered collections, including insertion, deletion, rehash and iteration behavior.
8. **Findings:** String.hashCode's UTF-16 behavior is stable and portable, but table capacity, load factor, probing and fastutil version semantics are implementation-specific. Relying on this only where order is observable avoids unnecessary complexity.
9. **RustChunk relevance:** Exact iteration order can affect deterministic saves, protocol fixtures and parity tests; it is not required for every Rust map.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Reuse only the verified Java ordering semantics required by 1.20.1; do not assume the fastutil implementation details match.
11. **Target-version implications:** BLOCKED for any order-sensitive port until Java 1.20.1/its fastutil dependency version is measured with identical insert/remove/resize traces.
12. **Follow-up checks:** Differential-test hash collisions, threshold resize, reverse/forward slot order, removal shift, duplicate inserts and UTF-16 surrogate keys.
13. **RustChunk implementation mapping:** Core compatibility utilities, only behind narrow deterministic-map adapters where save/protocol parity proves necessary.
14. **Evidence required before adoption:** JVM reference traces and exhaustive/property tests across capacity boundaries and collision clusters.
15. **Completion state:** COMPLETE_STATIC

## 0307 — `crates/horizon-client-core/src/gamerules.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `fcfe79b7670f2fb805a49f02550e6a6410f9571a`
3. **Size:** 31267 bytes (pinned Git tree)
4. **Coverage:** 1–782 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Defines the game-rule registry, available/default values and session rule state, plus validation and persistence to the game's compressed NBT file.
6. **Dependencies / cross-references:** Rule registry and typed values; world feature flags; NBT named tags; Gzip compression; filesystem; shared Arc session definitions.
7. **Implementation / logic:** Provides bool/int rules with min/max ranges, immutable registry definitions, feature-gated visibility, stable indices, preservation of unknown saved fields, and gzip/NBT load-save.
8. **Findings:** The rule catalogue, DATA_VERSION and saved file conventions are from 26.3. It includes later rules/features and a different persistence schema; importing the table wholesale would produce wrong 1.20.1 gameplay and saves. Unknown-field retention is a useful forward-compatibility pattern, while silently defaulting on malformed/missing files may hide corruption unless diagnostics are added.
9. **RustChunk relevance:** Game rules affect core simulation and world behavior, and must be applied consistently in single-player/server state.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Version-specific, Reference; **Reason:** The complete rule inventory, indexes, feature gating and storage format must be reconstructed for 1.20.1.
11. **Target-version implications:** BLOCKED until a Java 1.20.1 vanilla rule inventory/default/range map and its save encoding are pinned.
12. **Follow-up checks:** Extract the exact 1.20.1 rules and packet sync; check default values, integer bounds, gamerule names/types, unknown-field behavior and corrupt gzip/NBT handling.
13. **RustChunk implementation mapping:** World/gameplay rules subsystem, registry-backed but with RustChunk-owned 1.20.1 definitions.
14. **Evidence required before adoption:** 1.20.1 GameRules registry/source data, protocol fixtures, disk round trips, migration tests and malformed-save diagnostics.
15. **Completion state:** COMPLETE_STATIC

## 0308 — `crates/horizon-client-core/src/identifier.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `a2fe1cd1327223aada1f4a3afced8e0b037c0963`
3. **Size:** 1351 bytes (pinned Git tree)
4. **Coverage:** 1–35 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Parses and normalizes Minecraft-style namespaced resource identifiers, defaulting omitted namespaces to minecraft.
6. **Dependencies / cross-references:** ASCII character validation; registry, component and resource-path callers.
7. **Implementation / logic:** Splits an optional namespace from a path, substitutes minecraft for an empty/omitted namespace, validates allowed lower-case ASCII characters, and returns a canonical namespaced string.
8. **Findings:** The two public parsers do not enforce exactly identical edge rules: parse_identifier rejects namespace `..`, while normalize_id does not; neither visibly rejects empty namespace/path components. Callers must select the right validator and avoid assuming canonicality from normalization alone.
9. **RustChunk relevance:** Identifiers underpin resource loading, registries, blocks/items, events and assets.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference; **Reason:** The small normalization model is broadly reusable, subject to strict target-compatible edge-case tests.
11. **Target-version implications:** Likely conceptually compatible, but verify exact Identifier validation rules in Java 1.20.1, including empty segments, colon multiplicity and path punctuation.
12. **Follow-up checks:** Create parity tests for empty id, `:path`, `ns:`, repeated colons, `..`, uppercase, Unicode and slash placement.
13. **RustChunk implementation mapping:** Shared identifier utility used at subsystem boundaries, returning a typed validated identifier rather than unchecked strings.
14. **Evidence required before adoption:** Java 1.20.1 Identifier parser fixtures and exhaustive accepted/rejected character tests.
15. **Completion state:** COMPLETE_STATIC

## 0309 — `crates/horizon-client-core/src/key_display.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `04631ad2c2cc52f0bd64144a1754bda7ed80883b`
3. **Size:** 10942 bytes (pinned Git tree)
4. **Coverage:** 1–277 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Builds localized human-readable key labels and learns/resolves alternate keyboard-layout positions for UI display.
6. **Dependencies / cross-references:** Keybind/action mapping; language translations; keyboard key-code abstraction; synchronized layout map.
7. **Implementation / logic:** Maps physical key codes and modifier combinations to names, provides symbolic labels and resolves saved/default key actions against detected keyboard-layout alternatives.
8. **Findings:** The mapping is UI-only; the global layout state needs explicit reset/isolation for tests and device changes. Key names and winit key-code variants are not a Minecraft 1.20.1 API contract and may differ by platform.
9. **RustChunk relevance:** Keyboard display remains relevant for desktop and external keyboards on Android, but it does not implement touch input.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** The localization/layout idea is reusable while key-code names and action mapping must be replaced for RustChunk.
11. **Target-version implications:** Verify physical key mapping and translated labels for the chosen 1.20.1 input backend and Android hardware keyboards.
12. **Follow-up checks:** Test AZERTY/QWERTY remapping, modifier combinations, duplicate keys, layout switch and concurrent update/reset.
13. **RustChunk implementation mapping:** Input/settings UI adapter; keep physical key identity separate from displayed label and gameplay action.
14. **Evidence required before adoption:** Cross-platform keyboard fixtures, locale tests and layout-switch tests on desktop and Android hardware keyboards.
15. **Completion state:** COMPLETE_STATIC

## 0310 — `crates/horizon-client-core/src/lang.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `7b24fd84906140aa560971673804a26bf23ac660`
3. **Size:** 59164 bytes (pinned Git tree)
4. **Coverage:** 1–1411 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Loads game and mod language resources from prioritized resource sources, manages language availability/fallback and provides thread-aware translation lookup.
6. **Dependencies / cross-references:** ResourceSource abstraction; bundled and crate language assets; pack.mcmeta; lenient JSON parser in horizon_world; serde_json; process RwLock and thread-local scopes.
7. **Implementation / logic:** Loads en_us before the selected locale across namespaces/sources, applies later-source overrides and deprecated key migrations, supports Gson-like lenient language files, regional aliases, bidi metadata and scoped lookups.
8. **Findings:** The loading order and resource-source precedence are architectural choices, but available languages and translation keys are tied to the 26.3 assets. The lenient parser is a compatibility surface and malformed/non-string values can stop further ingestion. Process-wide publication plus test-local overrides needs disciplined reload lifecycle.
9. **RustChunk relevance:** Localized menus, chat, item/block names, tooltips and controls are required for a usable client.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Keep the resource-source layering and fallback model, but use 1.20.1 resources and exact Gson behavior.
11. **Target-version implications:** BLOCKED for bundled content or deprecated mappings until the 1.20.1 asset set and loading rules are verified.
12. **Follow-up checks:** Compare precedence against Java 1.20.1; test UTF-8/BOM, comments, duplicate keys, invalid values, regional codes, namespace order, reload publication and bidi layout consumers.
13. **RustChunk implementation mapping:** Client resource/i18n service behind a resource-source interface; keep resource packs above engine defaults and define safe reload ownership.
14. **Evidence required before adoption:** Pinned 1.20.1 lang asset corpus, Gson differential tests, resource-priority tests and multithreaded reload tests.
15. **Completion state:** COMPLETE_STATIC

## 0311 — `crates/horizon-client-core/src/lib.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `fe29bd4011962217e326cd64df320479a71f0c94`
3. **Size:** 915 bytes (pinned Git tree)
4. **Coverage:** 1–30 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Declares and re-exports the client-core modules as the public crate surface and forbids unsafe Rust in this crate.
6. **Dependencies / cross-references:** All sibling modules in horizon-client-core; downstream crates importing the re-exported types.
7. **Implementation / logic:** Uses module declarations and public re-exports to expose shared text, language, registry, NBT, scoreboard and gameplay support APIs.
8. **Findings:** No runtime behavior is implemented here. The re-export surface creates coupling for downstream crates, so broad re-exports should not be copied without first stabilizing RustChunk's own module boundaries.
9. **RustChunk relevance:** Provides an architectural clue for separating client-independent shared logic from rendering and platform code.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference; **Reason:** The module-boundary pattern is useful, but the listed APIs and module set are upstream-specific.
11. **Target-version implications:** No target-version runtime semantics in this file; its public API should expose only RustChunk-owned 1.20.1 concepts.
12. **Follow-up checks:** Map imports and actual crate consumers; identify modules that are truly platform-neutral and which pull renderer/platform dependencies transitively.
13. **RustChunk implementation mapping:** Shared core crate facade, with narrow public modules and no accidental renderer or native backend dependency.
14. **Evidence required before adoption:** Dependency graph, cargo feature/build matrix and API boundary review.
15. **Completion state:** COMPLETE_STATIC

## 0312 — `crates/horizon-client-core/src/nbt_path.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `a120b47234920d316562aa3596dd36774cf5149a`
3. **Size:** 38970 bytes (pinned Git tree)
4. **Coverage:** 1–1109 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Implements parsing and evaluation of NBT paths for reading, counting, creating, setting, inserting and removing tags, including filtered matches and numeric arrays.
6. **Dependencies / cross-references:** horizon_core NBT Tag/Compound/JavaString; SNBT parser; compare_nbt; Brigadier error/translation keys at call sites.
7. **Implementation / logic:** Parses child, quoted child, match child, root/filter, wildcard, index and list-filter nodes; walks tag trees; mutates compound/list/array values; enforces maximum nesting and array element types.
8. **Findings:** The adapter treats numeric arrays as list-like for selection and uses destination-specific numeric conversions on writes. Some return counts intentionally mirror Vanilla quirks (empty wildcard assignment can report one even when an invalid value is not inserted). Parsing cursor/quote semantics and negative indices are carefully tested, but all edge behavior must be compared to 1.20.1.
9. **RustChunk relevance:** NBT paths are used by commands, datapack logic and data modification; correctness affects world interaction and command parity.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** The parser/evaluator shape is useful, but exact Brigadier/NBT semantics need target parity and possibly a rewrite of edge cases.
11. **Target-version implications:** BLOCKED until parse errors, accepted syntax, numeric-array behavior, depth and cursor offsets are verified against 1.20.1.
12. **Follow-up checks:** Differential-test every parser error/cursor, quoting/Unicode, arrays, negative and out-of-range indices, create/set/remove/insert and 512-depth boundary.
13. **RustChunk implementation mapping:** NBT command/data utility in the world pillar; separate syntax tree, parser and mutation engine.
14. **Evidence required before adoption:** Java 1.20.1 Brigadier oracle corpus, property-based mutation tests, malformed/deep NBT fuzzing and NBT round-trip fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0313 — `crates/horizon-client-core/src/nbt_value.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `3cafe957300843abbf5d964b4da48a4a18a3a98b`
3. **Size:** 1056 bytes (pinned Git tree)
4. **Coverage:** 1–32 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Provides small typed accessors for converting an NBT value to text, integer-like numeric value or floating-point value.
6. **Dependencies / cross-references:** horizon_core::nbt::Tag and JavaString conversion.
7. **Implementation / logic:** Accepts strings only for text, accepts all NBT numeric tag variants for i64 conversion and preserves fractions for Float/Double in f64 extraction.
8. **Findings:** Integer extraction uses Rust narrowing casts for long/float/double and thus has conversion edge behavior that should be verified against Java's Number methods, especially NaN/infinity and overflow. It does not parse numeric strings.
9. **RustChunk relevance:** Shared data decoding is needed for NBT-backed entities, block entities, commands and saves.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference; **Reason:** Tiny generic helpers are reusable after matching Java's numeric conversion semantics.
11. **Target-version implications:** Verify exact target 1.20.1 NumericTag accessors, especially Float/Double cast behavior and non-finite values.
12. **Follow-up checks:** Add per-tag conversion tests for min/max, fraction, negative, NaN and infinity; ensure callers distinguish invalid string values from numeric values.
13. **RustChunk implementation mapping:** Shared NBT conversion helpers with explicit checked conversions where Vanilla's behavior permits.
14. **Evidence required before adoption:** Java 1.20.1 NumberTag fixtures and Rust/JVM differential tests.
15. **Completion state:** COMPLETE_STATIC

## 0314 — `crates/horizon-client-core/src/particle_type.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `6d5ba7b8befd571f8e0b1a2ca7ede39323ee9cbb`
3. **Size:** 8687 bytes (pinned Git tree)
4. **Coverage:** 1–236 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Enumerates particle types and exposes registry names plus per-type distance limiter and translucent-layer flags.
6. **Dependencies / cross-references:** Particle registry identifiers; sprite-set and particle renderer layer selection.
7. **Implementation / logic:** Defines a static ParticleType enum/table, parses names with optional minecraft namespace and classifies types whose particle implementations override distance limits or use translucent rendering.
8. **Findings:** The enumeration includes post-1.20.1 types (including trial, gust, nautilus/sulfur and other later content), and the flags encode renderer implementation details, not just registry metadata. A direct copy would advertise unsupported packets/types and wrong render layers.
9. **RustChunk relevance:** Particles contribute to effects, combat feedback and environmental visuals, but they are downstream of entity/world rendering.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Version-specific, Reference; **Reason:** Rebuild the registry and rendering flags from the 1.20.1 client.
11. **Target-version implications:** BLOCKED until the target particle registry and particle class/layer behavior are enumerated.
12. **Follow-up checks:** Compare all 1.20.1 particle ids and packet payloads; trace each type's renderer class, sprite binding, limiter and translucency.
13. **RustChunk implementation mapping:** World/render effects subsystem after base entity and particle engine exist.
14. **Evidence required before adoption:** 1.20.1 particle registry list, packet fixtures and visual comparisons for each implemented particle.
15. **Completion state:** COMPLETE_STATIC

## 0315 — `crates/horizon-client-core/src/pattern.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `0ddd3b826195dd440f066271b88c96804ced2cc5`
3. **Size:** 4735 bytes (pinned Git tree)
4. **Coverage:** 1–142 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Implements a small regular-expression subset used to evaluate pack.mcmeta filter blocks with Java find/unanchored-match semantics.
6. **Dependencies / cross-references:** pack.mcmeta resource filtering; Unicode char iteration; no external regex crate.
7. **Implementation / logic:** Parses literals, dot, character classes, escapes, simple quantifiers, anchors and top-level alternation into a compact pattern representation, then recursively backtracks across possible matches.
8. **Findings:** Groups and brace quantifiers are rejected, so this is not a full Java Pattern implementation. Recursive backtracking can revisit many states for ambiguous repeated patterns, with no explicit input/step budget; untrusted pack metadata could cause excessive CPU or recursion. The subset may not match Java's accepted grammar.
9. **RustChunk relevance:** Resource-pack filtering affects assets and resource selection, not core gameplay.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Keep only if the exact 1.20.1 predicate subset and worst-case behavior are proven.
11. **Target-version implications:** Verify Java 1.20.1 Pattern.asPredicate semantics and exact pack.mcmeta filter syntax.
12. **Follow-up checks:** Differential-test anchors, groups, escaped classes, empty alternatives, Unicode, newline, nested quantifiers and adversarial long input; add memoization/step and recursion limits.
13. **RustChunk implementation mapping:** Optional resource-pack filter evaluator, isolated from the hot rendering path.
14. **Evidence required before adoption:** JVM Pattern oracle tests, adversarial CPU/stack tests and a bounded-execution design.
15. **Completion state:** COMPLETE_STATIC

## 0316 — `crates/horizon-client-core/src/potions.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `403759b53feb7517360a470672df49d6ec74c86c`
3. **Size:** 15805 bytes (pinned Git tree)
4. **Coverage:** 1–433 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Defines vanilla mob-effect and potion catalogues, supports one-time content-mod effect registration and calculates displayed potion/effect colors.
6. **Dependencies / cross-references:** Effect registry indexes; categories; potion effect tuples; resource-pack color overrides; OnceLock and RwLock.
7. **Implementation / logic:** Stores effect IDs, colors, categories, instant flags and sort order; supplies potion-to-effect data; computes amplifier-weighted RGB mixtures and namespace/sprite keys.
8. **Findings:** The static effect and potion catalog contains later-era entries and is not the 1.20.1 registry. Mod effect registration is process-once (first writer wins), and namespaced() creates leaked static strings for cached ids. Pack color overrides and integer weight arithmetic need validation for extreme amplifiers.
9. **RustChunk relevance:** Potion effects influence HUD status, rendering color and gameplay indicators.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Version-specific, Reference; **Reason:** The registry content, indexes and potion recipes must be rebuilt from the 1.20.1 Vanilla target.
11. **Target-version implications:** BLOCKED until 1.20.1 MobEffects/Potions order, colors, categories, duration/amplifier data and sprite names are verified.
12. **Follow-up checks:** Create exact target registry fixtures; test potion color rounding, negative/large amplifier input, mod registry lifecycle and world/resource reload behavior.
13. **RustChunk implementation mapping:** Gameplay effects registry plus a separate HUD color resolver; do not hardcode later identifiers.
14. **Evidence required before adoption:** Java 1.20.1 registry/source data, potion color oracle tests and packet/save integration tests.
15. **Completion state:** COMPLETE_STATIC

## 0317 — `crates/horizon-client-core/src/registries.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `52e1d3d815953cfbc43da4c9025a004ecc58cef9`
3. **Size:** 17021 bytes (pinned Git tree)
4. **Coverage:** 1–420 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Holds registry snapshots and completion context used by command parsing and suggestion generation.
6. **Dependencies / cross-references:** Server/live registry access; vanilla command registry export JSON; selectors and custom completions; feature/recipe/damage/attribute catalogs.
7. **Implementation / logic:** Stores typed vectors/maps for registry ids/tags, fills missing built-ins from an export while leaving data-pack-reloadable registries live, merges snapshots and synchronizes current-world damage type ids.
8. **Findings:** The broad carrier is useful, but the exported catalog is tied to 26.3 and may contain newer registry names. Some fields are sorted/deduplicated selectively; callers must understand which vectors preserve server order. World-specific data must be cleared/replaced on world switch, not leaked from the prior session.
9. **RustChunk relevance:** Command suggestions and validation depend on current server registry data, but the client must not invent registry contents.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Keep the data-flow model, rebuild the schema and source adapters around 1.20.1 live registries.
11. **Target-version implications:** BLOCKED until packet/export source and registry names are compared with Java 1.20.1; any static catalog must be version-frozen.
12. **Follow-up checks:** Trace every field producer/consumer; test two-world transitions, mod/pack registry changes, empty vs absent arrays, duplicate ids and custom completion add/remove/set.
13. **RustChunk implementation mapping:** Protocol/command suggestion boundary; live session registry snapshot passed into parser/completion service.
14. **Evidence required before adoption:** 1.20.1 registry packet fixtures, world-switch integration tests and command completion parity corpus.
15. **Completion state:** COMPLETE_STATIC

## 0318 — `crates/horizon-client-core/src/scoreboard.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `ce6ff504baa7537fff8053e4aebcbdb0a7fabbd1`
3. **Size:** 59645 bytes (pinned Git tree)
4. **Coverage:** 1–1659 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Models scoreboard objectives, scores, display slots and teams; applies team gameplay rules and packs/unpacks saved scoreboard state.
6. **Dependencies / cross-references:** Text components/canonicalization; NBT; Registry snapshot; Java/fastutil ordering helpers; UUID conversion.
7. **Implementation / logic:** Tracks criteria, display formats, score holders, team membership and ordering; computes name visibility/collision/alliance/death-message behavior; serializes scoreboard NBT with codec defaults and UUID conversion in component events.
8. **Findings:** Includes newer statistic ids and number-format/component serialization behavior, so the complete catalog and save format are not directly portable to 1.20.1. Ordered objectives/teams/holders deliberately reproduce Java iteration. Unknown score holders and stale membership paths need behavioral testing; team API calls assume referenced team existence in some paths.
9. **RustChunk relevance:** Scoreboard and team state affect HUD, player identity, damage/collision and commands; persistence and protocol state must match target.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Version-specific, Reference; **Reason:** Retain domain model ideas, but rebuild criteria/catalogue, wire handling and persistence against 1.20.1.
11. **Target-version implications:** BLOCKED until 1.20.1 objective criteria, statistics, score packet updates, team packet fields and scoreboard.dat format are verified.
12. **Follow-up checks:** Build packet/state transition fixtures; test removing objective/team, reassigning members, dead holder cleanup, iteration order, number formats and pack/unpack.
13. **RustChunk implementation mapping:** Gameplay/team model plus HUD scoreboard renderer; authoritative update adapter should be separate.
14. **Evidence required before adoption:** Java 1.20.1 scoreboard source and saved worlds, packet fixtures, invariant/property tests and HUD rendering comparisons.
15. **Completion state:** COMPLETE_STATIC

## 0319 — `crates/horizon-client-core/src/snbt.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `e9e764afc63bc0e60372ae945eb9b4984663a69d`
3. **Size:** 19495 bytes (pinned Git tree)
4. **Coverage:** 1–522 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Formats NBT as compact SNBT and styled command text, including indentation, type suffixes, arrays and provenance-specific piston/block-entity key order.
6. **Dependencies / cross-references:** horizon_core NBT; Java float/double number formatting; text style/span model; hash-order rules; block entity and piston metadata.
7. **Implementation / logic:** Uses a Pretty visitor with depth/list/array display limits, applies colors to keys and numbers, and selects Java-like map iteration order or special piston/block-entity writer order.
8. **Findings:** Display truncation at depth 64 and 128 entries is UI-only and should not be reused for persistence. The key ordering tables and piston writer provenance encode later entity/block-entity serialization details; these are not guaranteed for 1.20.1.
9. **RustChunk relevance:** Useful for command output, debug views and NBT inspection, but not a core game simulation dependency.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Preserve separated compact/pretty writers and bounded display, while verifying number format/order for the target.
11. **Target-version implications:** Verify SNBT number formatting and compounds against 1.20.1; target-specific entity/piston key order is unresolved.
12. **Follow-up checks:** Differential-test float edge cases, quoted keys, arrays over 128, nesting >64, map ordering and piston/block-entity fields.
13. **RustChunk implementation mapping:** Developer/command NBT display layer, separate from canonical binary save serialization.
14. **Evidence required before adoption:** 1.20.1 command NBT output fixtures and golden tests; ensure display truncation cannot leak into serialization.
15. **Completion state:** COMPLETE_STATIC

## 0320 — `crates/horizon-client-core/src/sound_source.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `d181d6ac5aae9abd6bcbc519cc4ac03bdb622a4e`
3. **Size:** 243 bytes (pinned Git tree)
4. **Coverage:** 1–7 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Lists sound source/category names in the order expected by the upstream engine.
6. **Dependencies / cross-references:** Sound category registry and options/audio mixer.
7. **Implementation / logic:** Exports a fixed ordered array of eleven category identifiers, including `ui`.
8. **Findings:** The list is tiny but the `ui` category and exact 11-entry ordering need confirmation for 1.20.1; a wrong category list can break option persistence or packet/category mapping.
9. **RustChunk relevance:** Sound category volume controls and sound routing are part of client polish, not a launch prerequisite.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Version-specific; **Reason:** Rebuild the short enumeration from the target SoundSource registry.
11. **Target-version implications:** Verify exact Java 1.20.1 SoundSource ids and ordinal/order.
12. **Follow-up checks:** Compare options volume map, network ids and default values with 1.20.1.
13. **RustChunk implementation mapping:** Audio category constants shared by settings UI and mixer.
14. **Evidence required before adoption:** 1.20.1 source/registry check and settings save/load tests.
15. **Completion state:** COMPLETE_STATIC

## 0321 — `crates/horizon-client-core/src/suggestion.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `06adb7385c46a3bd904c59b29f680ce634c448ac`
3. **Size:** 586 bytes (pinned Git tree)
4. **Coverage:** 1–17 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Represents a command/chat completion and applies its replacement range to the input string.
6. **Dependencies / cross-references:** Brigadier suggestion ranges and text; optional integer sort value; command/chat suggestion UI.
7. **Implementation / logic:** Stores byte-range endpoints, replacement text, optional tooltip and integer value; constructs the result by slicing the input around the clamped range.
8. **Findings:** Clamping prevents out-of-range slicing but does not check UTF-8 character boundaries or `start <= end`; malformed externally-derived ranges can panic. Vanilla/Brigadier ranges must be translated carefully to Rust byte offsets.
9. **RustChunk relevance:** Command completion is a visible usability feature and receives ranges calculated from parsed input.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference; **Reason:** The data model is small; range validation and index units must be made explicit.
11. **Target-version implications:** Verify target Brigadier cursor/range semantics and whether all indices are UTF-16 or source-string units before adapting.
12. **Follow-up checks:** Test Unicode before/inside/after replacement, empty and reversed ranges, endpoints beyond length and integer suggestion ordering.
13. **RustChunk implementation mapping:** Command suggestion model with validated byte ranges at the Rust text boundary.
14. **Evidence required before adoption:** Brigadier 1.20.1 fixtures and property tests proving apply never panics for rejected ranges.
15. **Completion state:** COMPLETE_STATIC

## 0322 — `crates/horizon-client-core/src/text.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `012abb1e3b51363f72d68f0ab81530ad7f90f0ff`
3. **Size:** 74503 bytes (pinned Git tree)
4. **Coverage:** 1–1955 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Defines styled text spans, translation formatting, legacy formatting, click/hover actions, inline object metadata and source provenance.
6. **Dependencies / cross-references:** Language manager; component decoder/serializer; colors and styles; JSON component representation; local/remote trust tags; iterative disposal helpers.
7. **Implementation / logic:** Maintains a flattened render cache alongside canonical structured source, tracks local/remote origin per node, preserves provenance through append/style/slice/translation, constrains remote OpenFile actions, formats translated placeholders under expansion limits and avoids recursive cleanup.
8. **Findings:** The origin model and bounded allocation/iterative disposal are strong security/robustness patterns. The component/action set includes post-1.20.1 features such as dialogs/custom click actions and inline objects, and style key names follow later schema. Translation argument limits are engine-specific. Provenance is deliberately omitted when serializing, so trust must be re-established at every decode boundary.
9. **RustChunk relevance:** Text is used across chat, HUD, controls, item/block labels, hover UI and accessibility/localization.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Preserve per-node provenance and bounded text building, but define a RustChunk text model and 1.20.1 component codec.
11. **Target-version implications:** BLOCKED until 1.20.1 component/style/action semantics and text placeholder behavior are matched.
12. **Follow-up checks:** Threat-model all server-originated events; test append and nested hover trees, translation amplification, legacy § codes, style precedence, inline metadata and JSON round trips.
13. **RustChunk implementation mapping:** Client-core text service with trust-safe event dispatch separated from pure formatting and UI rendering.
14. **Evidence required before adoption:** 1.20.1 component fixtures, adversarial depth/expansion tests, property round trips, event permission tests and renderer snapshots.
15. **Completion state:** COMPLETE_STATIC

## 0323 — `crates/horizon-client-core/src/uuid.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `a91b5e38f8fd699a95b0b102be01abdfae0a9167`
3. **Size:** 1766 bytes (pinned Git tree)
4. **Coverage:** 1–59 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Converts UUIDs between the four-int NBT/protocol form and the conventional hexadecimal text form.
6. **Dependencies / cross-references:** Four 32-bit words; ASCII hexadecimal; callers storing UUID int arrays or string identifiers.
7. **Implementation / logic:** Formats each word to eight lowercase hexadecimal digits and parses 32 hex digits while ignoring hyphens wherever they occur.
8. **Findings:** The parser validates hex and rejects multibyte input but accepts arbitrary hyphen placement/count (including undashed strings); whether this is compatible with Java UUID parsing depends on the specific target call path.
9. **RustChunk relevance:** UUIDs identify entities, players, boss bars and serialized hover entities.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference; **Reason:** The four-int conversion is straightforward; input grammar needs target-specific strictness.
11. **Target-version implications:** Compare with Java 1.20.1 UUID.fromString and UUIDUtil.CODEC separately; do not conflate their accepted textual forms.
12. **Follow-up checks:** Test standard, undashed, short groups, extra/misplaced dashes, uppercase and overflow/invalid hex.
13. **RustChunk implementation mapping:** Shared UUID codec with explicitly named strict text and NBT-array adapters.
14. **Evidence required before adoption:** Java 1.20.1 UUID parser and codec oracle cases plus round-trip tests.
15. **Completion state:** COMPLETE_STATIC

## 0324 — `crates/horizon-client-core/src/who.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `34a6d0fa4a2d9c14e87b15b28143018ab00524fa`
3. **Size:** 899 bytes (pinned Git tree)
4. **Coverage:** 1–36 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Distinguishes the player, living mob and general entity that caused a game event or is the target of an action.
6. **Dependencies / cross-references:** Entity runtime numeric ids; damage/targeting/event dispatch callers.
7. **Implementation / logic:** Defines Who for player/mob participation in living targeting and EventSource with an additional non-living Entity case; provides conversion and actor filtering.
8. **Findings:** Small domain type with no persistence or wire format. Numeric ids are transient runtime identifiers and should not be mistaken for UUIDs or stable entity identity.
9. **RustChunk relevance:** Useful for combat attribution, interaction events and distinguishing living actors from non-living sources.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference; **Reason:** The narrow discriminated-union model is independent of renderer/platform choices.
11. **Target-version implications:** Check event call sites in the target client/server protocol to ensure entity-vs-mob distinctions and id lifetime match 1.20.1.
12. **Follow-up checks:** Trace all conversions and ensure non-living entities cannot accidentally enter living-target code; test despawn/id reuse.
13. **RustChunk implementation mapping:** Shared gameplay event source type at the entity/combat boundary.
14. **Evidence required before adoption:** Entity lifecycle tests and packet/event mapping tests on the chosen 1.20.1 architecture.
15. **Completion state:** COMPLETE_STATIC

## 0325 — `crates/horizon-client-input/src/actions.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `ea178ce7b8c5bfb56a9b37039f00f1c3d19bfa67`
3. **Size:** 6480 bytes (pinned Git tree)
4. **Coverage:** 1–147 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Declares the complete upstream key-mapping action enumeration, saved names, default keyboard keys and additional controller-only actions.
6. **Dependencies / cross-references:** winit KeyCode; keybind definitions; held-key state; gamepad action list; input subsystem.
7. **Implementation / logic:** Generates Action from one macro table; preserves mapping order, returns optional default key, parses stable action names and tests consistency against mapping/gamepad tables.
8. **Findings:** The table contains Horizon-specific and newer actions and uses winit key codes. Actions with None are not all equivalent: mouse mappings, pad-only mappings, debug keys and no-default mappings have different held-state semantics. Copying names/order risks saved-settings incompatibility.
9. **RustChunk relevance:** A central action abstraction is needed to map physical devices to gameplay intent and later support Android touch/controller input.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Reuse a single action registry concept, but rebuild the actual action set and device mappings for RustChunk's 1.20.1 baseline.
11. **Target-version implications:** BLOCKED until 1.20.1 key mappings and Android/controller actions are mapped to the desired runtime input events.
12. **Follow-up checks:** Trace held-state consumers and keybind serialization; classify every None action; test keyboard, mouse, touchscreen and controller transitions including focus loss.
13. **RustChunk implementation mapping:** Input pillar: canonical game actions decoupled from keyboard, mouse, touch and gamepad bindings.
14. **Evidence required before adoption:** 1.20.1 mapping table, remapping/save-load tests and device integration tests on Android.
15. **Completion state:** COMPLETE_STATIC

## 0326 — `crates/horizon-client-input/src/clipboard.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `ba9d4e9aef6e6a2fe498f2907821d8855cc666ba`
3. **Size:** 19294 bytes (pinned Git tree)
4. **Coverage:** 1–551 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Provides a platform-facing clipboard abstraction for reading and writing text, with asynchronous completion/error paths and UI feedback around clipboard operations.
6. **Dependencies / cross-references:** Window/input backend, clipboard manager and OS permission/lifecycle APIs; UI notification and text-entry consumers.
7. **Implementation / logic:** Routes clipboard reads/writes through the platform clipboard service, handles unavailable/failed operations without treating the clipboard as guaranteed, and keeps text-transfer concerns outside gameplay actions.
8. **Findings:** Clipboard behavior is platform- and focus-dependent. Android's clipboard access can be permission/foreground sensitive and may interact with the IME; multi-line text and empty clipboard values need explicit semantics. A failed read must not be confused with an empty string, and a delayed result must not overwrite a newer text-field state.
9. **RustChunk relevance:** Useful for chat, commands, signs and settings on Android, but not a simulation dependency.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Platform-specific, Reference; **Reason:** Keep a narrow clipboard service contract; replace the desktop/windowing backend with Android-native integration.
11. **Target-version implications:** No Minecraft 1.20.1 protocol semantics here; target runtime must honor Android clipboard lifecycle, privacy and keyboard behavior.
12. **Follow-up checks:** Test app foreground/background, denied/restricted clipboard access, rapid copy/paste, empty/multiline/Unicode text, stale async completion and focus changes; document error vs empty-result behavior.
13. **RustChunk implementation mapping:** Platform service interface (`read_text`/`write_text`) implemented per Android/desktop target and consumed by text-entry UI without importing winit.
14. **Evidence required before adoption:** Android device clipboard integration tests, permission/focus lifecycle tests, Unicode round trips and failure-path tests.
15. **Completion state:** COMPLETE_STATIC

## 0327 — `crates/horizon-client-input/src/gamepad.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `4479590a22e37c57296a5358578d8b00058764f5`
3. **Size:** 108858 bytes (pinned Git tree)
4. **Coverage:** 1–2764 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Defines the controller domain model and input processing: button and axis state, edge detection, deadzones, camera/movement transforms, controller identification/glyph families, haptics, and persistent controller settings.
6. **Dependencies / cross-references:** Action/key mapping tables, winit/Gilrs controller events, Android controller adapter, settings serialization, radial-menu data and UI consumers.
7. **Implementation / logic:** Normalizes controller state into held buttons, analog sticks and triggers; detects transitions and short presses; applies configurable movement/view deadzones and sensitivity; resolves vendor/product families to glyph sets; stores controller-specific options and rumble patterns.
8. **Findings:** The overall separation between raw-device state, normalized PadState, edge transitions and gameplay actions is reusable. However button ordinals, action set, default bindings, glyph families, vendor/product overrides, deadzone constants, rumble catalog and several options are Horizon/26.3-specific. Multi-device selection and disconnect/focus cleanup must clear held states; trigger axes and digital button reports must not double-fire. Configuration parsing/migration must retain unknown or old fields safely.
9. **RustChunk relevance:** External Bluetooth/USB controllers are a viable Android input path and essential for robust hardware support, but this file is far too broad and version-specific to copy wholesale.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Reuse the normalized-state/edge/action layering; rebuild mappings and persisted settings for RustChunk 1.20.1.
11. **Target-version implications:** The controller action semantics must mirror the target's actual 1.20.1 key mappings and client interaction rules; later Horizon-only radial/emote/haptic features remain optional.
12. **Follow-up checks:** Trace all button/axis consumers; compare key mappings with 1.20.1; test vendor fallback and controller disconnect/reconnect, focus loss, multiple controllers, analog/digital triggers, deadzone boundaries, NaN/infinity, short presses, and settings migration.
13. **RustChunk implementation mapping:** Input pillar: raw platform device events → normalized PadState → edge/action state → gameplay and UI; keep Android and desktop event adapters independent.
14. **Evidence required before adoption:** 1.20.1 action map, Android controller matrix (USB/Bluetooth and vendor variants), property tests for edges/deadzones and persistence migration tests.
15. **Completion state:** COMPLETE_STATIC

## 0328 — `crates/horizon-client-input/src/gamepad/radial_file.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `19ead0c4efcfdb82572eca8cea60916eac1dbf4b`
3. **Size:** 14149 bytes (pinned Git tree)
4. **Coverage:** 1–354 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Persists controller radial-menu pages, mode/stick preferences and rumble patterns for slot, page, wrap and unavailable actions.
6. **Dependencies / cross-references:** PadSettings, radial page/slot definitions, button action serialization and gamepad rumble backend.
7. **Implementation / logic:** Parses and serializes custom pages plus Hold/Toggle mode and selected stick; applies stable haptic pulses to radial navigation outcomes and defaults malformed setting values.
8. **Findings:** This is a custom Horizon controller feature, not a Vanilla-required control. Page ids/action strings are a persisted compatibility surface; malformed or unknown actions must degrade safely. Rumble timing/strength is device dependent and should remain optional.
9. **RustChunk relevance:** Potential future controller UX after a stable Android controller path exists; not a prerequisite for first playable build.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional-future, Version-specific, Reference; **Reason:** Defer custom radial pages and haptics until core movement, look, interact and menu controls work.
11. **Target-version implications:** No 1.20.1 protocol dependency; any actions exposed must resolve to RustChunk's verified 1.20.1 action registry.
12. **Follow-up checks:** If adopted later, test page-count/slot limits, invalid ids/actions, save migration, Hold vs Toggle lifecycle, stick swap and vibration absence/failure.
13. **RustChunk implementation mapping:** Optional controller-radial extension over the canonical action registry; not part of the base input pillar.
14. **Evidence required before adoption:** User need/UX decision, version-pinned action mappings, settings round trips and device haptic capability tests.
15. **Completion state:** COMPLETE_STATIC

## 0329 — `crates/horizon-client-input/src/gameplay_guide.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `5ac3a5a8c89d4bb8b93b1653dee70f4a3427c92c`
3. **Size:** 35926 bytes (pinned Git tree)
4. **Coverage:** 1–1065 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Derives contextual controller gameplay and menu hints from player, held-item, target, vehicle, world and screen facts, then places non-overlapping hint rows around the view.
6. **Dependencies / cross-references:** PadSettings and action glyphs; entity/block interaction state, item-use state, player abilities/vehicle state, inventory/menu facts, screen geometry and localization resources.
7. **Implementation / logic:** Resolves candidate actions for movement, flying/swimming/gliding/riding, attacking, interacting, item use and inventory/menu operations; applies Basic/Full/Off detail modes and lays out left/right columns around occupied HUD regions.
8. **Findings:** The data-driven Facts→Guide split and overlap-aware placement are reusable. Hint actions depend on live facts and game-state interpretation, so stale target/item/menu snapshots can advertise impossible actions. The guide's action vocabulary, inventory operations, glyphs and contexts are Horizon 26.3-specific. Narrow screens and crowded HUD can legitimately drop rows.
9. **RustChunk relevance:** Optional accessibility/discoverability feature for controller users; only useful after RustChunk's own 1.20.1 interaction semantics exist.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional-future, Version-specific, Reference; **Reason:** Defer the guide until core controller interactions and UI are stable.
11. **Target-version implications:** Rebuild the facts and action vocabulary from exact 1.20.1 player abilities, item use, block/entity interactions, mounts and menus; do not infer server actions client-side.
12. **Follow-up checks:** Test facts updated after target change, item release/active use, creative/spectator/adventure modes, boats/mounts, inventories/recipe book, narrow aspect ratios and occlusion by boss/effect bars.
13. **RustChunk implementation mapping:** Optional UI overlay fed by an immutable per-frame `InteractionContext` derived from RustChunk's authoritative client state.
14. **Evidence required before adoption:** 1.20.1 interaction matrix, integration fixtures for all game modes/screens and layout snapshots at phone/tablet sizes.
15. **Completion state:** COMPLETE_STATIC

## 0330 — `crates/horizon-client-input/src/held.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `ce77d3f21c9ff53fd336bf86e5b5681214751e91`
3. **Size:** 6220 bytes (pinned Git tree)
4. **Coverage:** 1–185 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Tracks which logical keys are held by multiple independent input sources and emits a key as released only after its final source lets go.
6. **Dependencies / cross-references:** InputSource identity, canonical key/action ids, keyboard/controller/touch producers and gameplay key state.
7. **Implementation / logic:** Stores source ownership for each held key; source-specific press/release updates prevent one device from releasing an action still held by another; cleanup removes a source's held keys.
8. **Findings:** This is a small, strongly reusable invariant for mixed touch/controller/keyboard input. Cleanup paths are critical: focus loss, device disconnect, touch cancellation and screen transitions must release exactly that source. Duplicate press/release events should be idempotent. Do not rely on HashMap iteration order for observable event order.
9. **RustChunk relevance:** Highly relevant to Android where touch and Bluetooth controller can overlap or switch dynamically.
10. **Decision:** **Primary:** Essential; **Qualifiers:** Adaptable; **Reason:** Source-owned held state prevents stuck keys and premature releases in multi-device input.
11. **Target-version implications:** Logical key identities and source lifecycle are RustChunk-owned; map them to 1.20.1 client actions.
12. **Follow-up checks:** Property-test interleaved press/release from two sources, duplicate events, repeated cleanup, disconnect during hold, touchcancel, focus loss and source-id reuse.
13. **RustChunk implementation mapping:** Shared input-state primitive below all platform adapters, with one explicit source token per device/finger/session.
14. **Evidence required before adoption:** Deterministic state-machine tests proving no key releases while any source owns it and no source can strand a held key.
15. **Completion state:** COMPLETE_STATIC

## 0331 — `crates/horizon-client-input/src/input_mode.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `24dc84c50a2abe43ef0391c3f649c191ef2a7233`
3. **Size:** 5349 bytes (pinned Git tree)
4. **Coverage:** 1–148 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Identifies touch, keyboard/mouse and controller input modes, including automatic device choice and Android-specific physical input-source/key-code classification.
6. **Dependencies / cross-references:** Android KeyEvent/MotionEvent codes, controller backend, keyboard modifier state, settings and input-source selection.
7. **Implementation / logic:** Distinguishes hardware keyboard/controller input from virtual-keyboard/system events, tracks a selected/automatic mode and changes the active mode on meaningful user input.
8. **Findings:** Separating explicit mode from currently active device is useful. Android key/source numeric codes are platform contracts and must be isolated behind an adapter; system volume/back/IME events must not accidentally become game actions. Switching active modes must also release held actions owned by the previous source.
9. **RustChunk relevance:** Important to a unified Android input layer where on-screen controls coexist with physical keyboard and controller.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Platform-specific, Reference; **Reason:** Preserve the selection state machine, replace AOSP numeric event interpretation with a verified Android backend.
11. **Target-version implications:** Gameplay action names remain RustChunk's Minecraft 1.20.1 mapping; Auto must not infer device use from virtual IME or neutral axis drift.
12. **Follow-up checks:** Test Auto takeover, forced-mode rejection, IME typing, system keys, Back behavior, device disconnect, mode changes while buttons are held and app resume.
13. **RustChunk implementation mapping:** Input orchestration policy between Android event adapter and source-owned HeldKeys state.
14. **Evidence required before adoption:** Android key/source conformance tests on physical keyboard, gamepad, touchscreen, IME and system navigation.
15. **Completion state:** COMPLETE_STATIC

## 0332 — `crates/horizon-client-input/src/input_queue.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `a04bd214f0fbc5d669c70dc108ad55ba1160b57f`
3. **Size:** 5723 bytes (pinned Git tree)
4. **Coverage:** 1–176 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Provides a bounded input-event queue with ordering, per-frame/tick processing limits, coalescing for selected click events and saturation-safe counters.
6. **Dependencies / cross-references:** Window/input event producers, logical action queues, frame/tick update loop and diagnostic logging.
7. **Implementation / logic:** Queues events FIFO, caps the number consumed in one update to prevent an event backlog from monopolizing a frame, selectively merges equivalent queued clicks while preserving order, and uses saturating accounting.
8. **Findings:** The bounded-queue pattern protects frame time from event storms. Coalescing is only valid for idempotent/repeatable events; press/release edges, mouse-wheel ticks and text input must preserve required multiplicity/order. The maximum queue and per-tick cap are UX-critical policy, not universal constants; dropped/coalesced events need observability.
9. **RustChunk relevance:** Relevant for low-power Android devices and touch/controller burst events.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference; **Reason:** Keep bounded processing but classify event semantics explicitly.
11. **Target-version implications:** No target protocol behavior itself; queue ordering must still preserve 1.20.1 client input edge semantics.
12. **Follow-up checks:** Stress burst input, prove press/release pairs cannot disappear, test coalescing boundaries, queue-full policy, fairness and latency under repeated events.
13. **RustChunk implementation mapping:** Bounded event ingress at the platform/client boundary, with separate lossless edge/text queues and explicitly coalescible motion updates.
14. **Evidence required before adoption:** Deterministic load tests, event-order invariants, queue saturation telemetry and low-end Android frame-time measurements.
15. **Completion state:** COMPLETE_STATIC

## 0333 — `crates/horizon-client-input/src/input_source.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `a9a7b7d8c99b74025e078e37013954829bbc2869`
3. **Size:** 677 bytes (pinned Git tree)
4. **Coverage:** 1–15 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Defines compact source/action provenance for haptic feedback events such as block break, explosion and totem activation.
6. **Dependencies / cross-references:** Gameplay event producers, Android vibrator/haptic capability adapter and controller rumble backend.
7. **Implementation / logic:** Represents the semantic cause of feedback independently from the output device; platform layer can translate each source to a device-specific effect.
8. **Findings:** The source/output separation is a clean abstraction but this file is only an enum-like carrier; actual feedback policy, capability detection, permissions and user settings live elsewhere. Haptics should be optional and failures non-fatal.
9. **RustChunk relevance:** Useful for Android tactile feedback later, not needed for a first functional client.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Optional-future, Reference; **Reason:** Keep semantic event provenance if haptics are implemented; avoid coupling world logic to Android APIs.
11. **Target-version implications:** Event identifiers must correspond to real RustChunk 1.20.1 gameplay outcomes and avoid later-version-only events.
12. **Follow-up checks:** Map each event once, gate by user preference/capability, handle vibration unavailable/permission denied and prevent duplicate feedback on replays.
13. **RustChunk implementation mapping:** Small platform-neutral `HapticCause` enum consumed by Android vibrator and controller-rumble adapters.
14. **Evidence required before adoption:** Event-to-feedback table, Android capability tests and preference/failure-path tests.
15. **Completion state:** COMPLETE_STATIC

## 0334 — `crates/horizon-client-input/src/interaction_input.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `de6274d3f4386687deee68a0e116814e55065d0d`
3. **Size:** 14979 bytes (pinned Git tree)
4. **Coverage:** 1–433 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Collects and orders player interaction input (attack, use, pick, release and click edges), associates it with the current hit target and tracks crosshair/interaction state.
6. **Dependencies / cross-references:** Crosshair hit result, block/entity/item interaction adapters, input action state, per-tick cache and screen/game mode state.
7. **Implementation / logic:** Turns raw action edges into interaction intents, controls attack/use/pick order and item-use release, avoids duplicate handling of a held click, and resolves a target against cached hit information.
8. **Findings:** Separating event capture from per-tick interaction resolution is useful. Order is gameplay-visible: attack/use/pick and release behavior must be compared exactly with Java 1.20.1. Cached hit targets can become stale when camera/world/entity changes mid-frame; clear or recompute on world/screen transitions. Repeated click versus held attack semantics must not be conflated.
9. **RustChunk relevance:** This is core client interaction logic and highly relevant to a playable Android build.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Reuse the intent-queue architecture, but rederive timing/order from 1.20.1 client behavior.
11. **Target-version implications:** BLOCKED for direct semantic adoption until attack cooldown, use-item, block/entity hit and pick-block behavior match 1.20.1.
12. **Follow-up checks:** Differential-test simultaneous inputs, long-hold vs click, target change between press and tick, screen/world switch, item release, spectator/creative and attack/use order.
13. **RustChunk implementation mapping:** Client input-to-gameplay boundary: source-owned actions produce typed intents; a 1.20.1 interaction resolver consumes them using the current authoritative hit result.
14. **Evidence required before adoption:** Java 1.20.1 interaction behavior matrix and deterministic replay tests for each action/target combination.
15. **Completion state:** COMPLETE_STATIC

## 0335 — `crates/horizon-client-input/src/key_names.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `c6ba9d634bf247c73ba80a5e8f11b23a2c0b7599`
3. **Size:** 9297 bytes (pinned Git tree)
4. **Coverage:** 1–265 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Maps physical key and mouse identifiers to localized display names and stable translation keys for bindings/settings UI.
6. **Dependencies / cross-references:** winit keyboard/mouse codes, input mapping table and language resources.
7. **Implementation / logic:** Translates physical input tokens to human-readable labels, including mouse buttons and named key codes; fallback labels cover unknown values.
8. **Findings:** Display labels are not gameplay semantics; physical key code and localized text should remain separate. The exact winit code set, names and translation table are version/backend-specific. Unknown keys need a stable non-panicking fallback and locale lookup.
9. **RustChunk relevance:** Useful for Android external keyboard settings and desktop parity, but not required for touch-only play.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Platform-specific, Reference; **Reason:** Preserve label mapping as a UI service, rebuild the key set for the selected backend.
11. **Target-version implications:** Check the displayed binding names against RustChunk 1.20.1 action identifiers and the Android/desktop event backend.
12. **Follow-up checks:** Test missing translations, unknown key codes, mouse buttons, left/right modifier display, locale changes and keyboard layout changes.
13. **RustChunk implementation mapping:** Input settings presentation adapter over backend-neutral physical key descriptors.
14. **Evidence required before adoption:** Cross-platform key-label fixture set and localization completeness checks.
15. **Completion state:** COMPLETE_STATIC

## 0336 — `crates/horizon-client-input/src/keybinds.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `d9e0553e1848ac90a2bef6044716f2a00ff5010b`
3. **Size:** 33891 bytes (pinned Git tree)
4. **Coverage:** 1–791 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Declares keyboard/mouse/controller keybind definitions, their persisted names, default keys, categories and device mappings through a central action table.
6. **Dependencies / cross-references:** winit KeyCode and mouse codes, Action enumeration, gamepad Button map, keymapping state and settings serialization.
7. **Implementation / logic:** Builds the mapping catalog from a macro/table, resolves stable names and defaults, classifies categories and connects keyboard/mouse bindings to logical actions.
8. **Findings:** The centralized registry pattern is valuable, but the action inventory and saved names contain Horizon-specific and newer features (including controller/radial/emote and debug paths). Reusing its order or ids risks incompatible settings and incorrect gameplay. Some actions do not have a keyboard default for different reasons (pad-only, mouse-only, system/debug); that distinction must be explicit.
9. **RustChunk relevance:** A canonical action mapping is necessary for Android touch/gamepad; physical bindings should be adapters around target-version actions.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Version-specific, Reference; **Reason:** Rebuild the table from Minecraft Java 1.20.1 Vanilla's exact key mapping and add platform bindings separately.
11. **Target-version implications:** BLOCKED until the complete 1.20.1 action list, default bindings, categories and serialized ids are frozen.
12. **Follow-up checks:** Compare every key action to 1.20.1; classify unbound/pad-only/mouse-only actions; test duplicate bindings, reset, persistence migration and modded additions.
13. **RustChunk implementation mapping:** RustChunk-owned canonical Action registry, independent of winit or Android numeric key codes.
14. **Evidence required before adoption:** Pinned Java 1.20.1 key mapping source, saved-options fixtures and cross-device binding tests.
15. **Completion state:** COMPLETE_STATIC

## 0337 — `crates/horizon-client-input/src/keymapping.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `fd10c0a824868b7cf78625f02111cfd6c06c9fcd`
3. **Size:** 24122 bytes (pinned Git tree)
4. **Coverage:** 1–647 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Implements logical key mapping state, conflict contexts, modifier constraints, click/held state, toggles and activation checks for gameplay or GUI.
6. **Dependencies / cross-references:** Keybind catalog, physical key representation, modifier state, screen/game mode context and settings storage.
7. **Implementation / logic:** Evaluates whether a binding is down or clicked in a given context; supports toggled keys, modifier matching, conflict groups and stable textual serialization.
8. **Findings:** The distinction between physical key, logical action and activation context is strong. Toggle and click-count semantics need strict state reset on focus loss and context changes; modifier matching can race if physical modifier state and cached event modifiers disagree. Serialization names come from the upstream mapping table.
9. **RustChunk relevance:** Useful beyond touch-only input because Android can receive external keyboards and controllers.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Keep the logical-binding state machine but rebuild key ids/contexts and verify behavior against 1.20.1.
11. **Target-version implications:** Exact conflict contexts and key click/toggle rules must follow target client behavior; do not import 26.3 action ids.
12. **Follow-up checks:** Test multiple bindings to one key, modifiers pressed/released in all orders, focus loss, GUI↔world context switches, toggle reset, click queue counts and unknown serialized names.
13. **RustChunk implementation mapping:** Backend-neutral binding evaluator over normalized physical inputs and a version-pinned RustChunk Action catalog.
14. **Evidence required before adoption:** JVM 1.20.1 keymapping parity fixtures and property tests for down/click/toggle/context transitions.
15. **Completion state:** COMPLETE_STATIC

## 0338 — `crates/horizon-client-input/src/lib.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `1795ad2c53ef376c1995b45ed348784636bdd563`
3. **Size:** 625 bytes (pinned Git tree)
4. **Coverage:** 1–23 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Declares and re-exports the client-input modules as the public crate surface and forbids unsafe code.
6. **Dependencies / cross-references:** Sibling action, gamepad, keybind, mouse, radial, held, input-mode and window modules; downstream client/render crates.
7. **Implementation / logic:** Defines module boundaries and the subset of input types/functions exposed to other crates.
8. **Findings:** No runtime behavior. The broad facade can make upstream-specific modules appear like mandatory dependencies; RustChunk should expose only stable input contracts and keep platform-specific implementation private where possible.
9. **RustChunk relevance:** Useful as a crate-boundary reference, not as implementation content.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference; **Reason:** Preserve a narrow safe facade, not this exact export set.
11. **Target-version implications:** No 1.20.1 semantics within this file; public API must be RustChunk-owned and avoid exposing Horizon-only features.
12. **Follow-up checks:** Trace actual consumers, inspect transitive dependencies and ensure Android platform modules do not leak into pure action-state code.
13. **RustChunk implementation mapping:** Small `client-input` crate facade exposing normalized input types and core state machines only.
14. **Evidence required before adoption:** Dependency graph, cargo feature matrix and API boundary review.
15. **Completion state:** COMPLETE_STATIC

## 0339 — `crates/horizon-client-input/src/modifiers.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `f5e183660f04ceabc63923e5c4ddcfa5f0daae65`
3. **Size:** 8020 bytes (pinned Git tree)
4. **Coverage:** 1–232 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Normalizes modifier-key state from keyboard events and controller-held actions, including left/right variants and stale modifier reconciliation.
6. **Dependencies / cross-references:** Physical keyboard events, OS-reported modifier flags, keymapping modifier bits and controller mappings.
7. **Implementation / logic:** Combines event modifier state with currently held physical modifiers and exposes a consistent modifier mask for shortcut matching.
8. **Findings:** Reconciliation of OS flags and physical key state helps prevent stuck modifiers. The exact winit key variants and modifier semantics are backend-specific; stale-state recovery must handle lost key-up events and focus changes. Avoid treating a modifier reported by the OS as an independently pressed gameplay action unless target rules require it.
9. **RustChunk relevance:** Supports hardware keyboard use on Android and desktop without affecting touchscreen controls directly.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Platform-specific, Reference; **Reason:** Keep the normalization idea with an Android/desktop physical-key adapter.
11. **Target-version implications:** No wire-format relevance; shortcut and modifier activation rules must match RustChunk's 1.20.1 UI/keymapping model.
12. **Follow-up checks:** Test simultaneous left/right modifiers, missing key-up, OS flag mismatch, controller modifier keys, IME shortcuts and focus loss.
13. **RustChunk implementation mapping:** Modifier-state service feeding the backend-neutral keybinding evaluator.
14. **Evidence required before adoption:** Cross-platform event traces and state-machine tests including focus-loss recovery.
15. **Completion state:** COMPLETE_STATIC

## 0340 — `crates/horizon-client-input/src/mouse.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `7e60b81c16afed63139f36ec416bd1a4f0791c57`
3. **Size:** 19239 bytes (pinned Git tree)
4. **Coverage:** 1–568 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Implements mouse input transformations for camera yaw/pitch, sensitivity, smooth movement, scroll, spectator speed, zoom and pointer/window behavior.
6. **Dependencies / cross-references:** Window scale and focus, winit mouse events, camera controller, game options and spectator state.
7. **Implementation / logic:** Accumulates mouse deltas, applies sensitivity/invert/smoothing curves, clamps pitch, routes wheel input and zoom, and handles cursor grab/visibility and state resets.
8. **Findings:** The input-processing stages are architecturally useful but the exact sensitivity function, smoothing and camera constants are Vanilla-version-sensitive. High-DPI scaling and GUI/framebuffer coordinate conversions must not be mixed; deltas should be cleared on focus loss or pointer recapture. Wheel normalization differs by backend and device.
9. **RustChunk relevance:** Desktop/external mouse support; secondary to touch gestures and controller look on Android.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Platform-specific, Reference; **Reason:** Reimplement against 1.20.1 camera formulas and platform event normalization.
11. **Target-version implications:** Compare sensitivity, invert, pitch clamp, spectator speed and scroll behavior exactly with Java 1.20.1.
12. **Follow-up checks:** Differential-test sensitivity endpoints, smoothing on/off, high-DPI, wheel line/pixel units, pointer recapture, focus loss, pitch bounds and extreme/nonfinite deltas.
13. **RustChunk implementation mapping:** Mouse adapter produces normalized look/scroll intents; camera transform remains in the gameplay/client layer.
14. **Evidence required before adoption:** 1.20.1 mouse/camera source fixtures and desktop/Android external-mouse integration traces.
15. **Completion state:** COMPLETE_STATIC

## 0341 — `crates/horizon-client-input/src/radial.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `c68fa1e383b46be293aa1619e3c09dc19b73a567`
3. **Size:** 84510 bytes (pinned Git tree)
4. **Coverage:** 1–2141 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Defines custom controller radial-menu pages, selectable slots/actions and built-in General, Camera, Hotbar and Emote pages, with serialization and input-state handling.
6. **Dependencies / cross-references:** Gamepad PadSettings/PadState, canonical action table, localized labels, controller glyphs and UI/render feedback.
7. **Implementation / logic:** Parses and migrates page definitions, caps configured pages/slots, switches/holds/toggles menus, resolves selected slots and dispatches mapped action tokens.
8. **Findings:** The page parser and separation of radial selection from action dispatch can be reused as a future extension. But built-in pages, emotes, token names, slot limits and migration identifiers are custom Horizon features. Parsing a token does not guarantee its action is valid for the target runtime; unknown/stale action references need a safe no-op and visible diagnostics.
9. **RustChunk relevance:** Optional enhancement for hardware-controller navigation on Android; not needed to launch or play with standard controls.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional-future, Version-specific, Reference; **Reason:** Exclude from the initial Vanilla 1.20.1 implementation scope.
11. **Target-version implications:** Any future action token must resolve against RustChunk's pinned 1.20.1 registry; do not ship the Horizon Emote feature by implication.
12. **Follow-up checks:** If adopted later, test malformed/oversized pages, unknown actions, hold/toggle release, screen changes during menu, page wrap and config migration.
13. **RustChunk implementation mapping:** Optional controller UI extension layered over the shared input Action registry and radial overlay renderer.
14. **Evidence required before adoption:** Explicit UX approval, version-frozen action ids, fuzzed settings parser and end-to-end controller navigation tests.
15. **Completion state:** COMPLETE_STATIC

## 0342 — `crates/horizon-client-input/src/snap.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `45e3683a31d908c03276949640410f6727881986`
3. **Size:** 7283 bytes (pinned Git tree)
4. **Coverage:** 1–202 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Provides controller cursor target snapping, short-flick neighbor selection, cursor-follow after layout changes and eased gliding to a target.
6. **Dependencies / cross-references:** Controller pointer coordinates, GUI hit-target centers, inventory/menu layout and animation clock.
7. **Implementation / logic:** Finds nearest target within a tunable radius; ignores short wobble, commits directed flicks using a heading cone/progress threshold, follows groups of targets that move together and eases the final glide.
8. **Findings:** The algorithm is compact and deterministic, and its separation from screen hit-testing is useful. Public Tuning and target coordinates accept floats; zero/negative glide duration, NaN/infinite positions/radius or empty target sets can produce odd ranking or movement. Validate all config/geometry at the boundary.
9. **RustChunk relevance:** Optional controller UX for inventory/menu interaction; not necessary for touch-only or first launch.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Optional-future, Reference; **Reason:** Retain the pure geometry algorithm only after validating input bounds and proving it improves controller navigation.
11. **Target-version implications:** No Minecraft protocol dependence; target geometry/hit-testing must use RustChunk GUI scale and 1.20.1 screen layout.
12. **Follow-up checks:** Property-test degenerate/overlapping targets, nonfinite floats, zero glide time, moving menus, directional tie-breaking and device-scale invariance.
13. **RustChunk implementation mapping:** Optional GUI-navigation helper consuming validated screen-space target centers.
14. **Evidence required before adoption:** Input sanitization tests, menu navigation traces and usability testing on controller + Android.
15. **Completion state:** COMPLETE_STATIC

## 0343 — `crates/horizon-client-input/src/window.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `71da85ed9dc98e6c6aff2f82283976c0509bd0ad`
3. **Size:** 39151 bytes (pinned Git tree)
4. **Coverage:** 1–1112 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Models GUI scale/coordinate conversion, window focus and inactivity throttling, vsync present-mode selection, fullscreen/window state and frame pacing.
6. **Dependencies / cross-references:** Framebuffer dimensions, window backend, renderer surface capabilities, clock/sleep abstraction, focus and last-input timestamps.
7. **Implementation / logic:** Computes GUI scale and scaled coordinates; chooses throttle reason from iconified/focused/AFK/menu/world state; selects a supported present mode; uses an injectable clock and bounded park intervals for frame limiting.
8. **Findings:** Injectable time and platform-neutral present-mode policy are useful. Scale policy and GUI coordinate rounding must match 1.20.1; u32→i32 framebuffer casts can overflow at extreme dimensions and zero screen/scale needs a guard. Clock subtraction assumes monotonic timestamps. The sleep-vs-spin tradeoff matters on Android battery/thermal budgets.
9. **RustChunk relevance:** Important for viewport/UI correctness and battery-friendly Android rendering, but must be integrated with a platform lifecycle-aware event loop.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Platform-specific, Reference; **Reason:** Reuse testable policy seams; replace desktop window lifecycle and tune frame pacing for Android.
11. **Target-version implications:** Revalidate GUI scale rounding, AFK thresholds and vsync behavior against Java 1.20.1; Android swapchain modes differ from desktop.
12. **Follow-up checks:** Test tiny/zero/very large framebuffers, unicode scale parity, timestamp wrap/negative deltas, app pause/resume, thermal/battery throttling and supported surface modes.
13. **RustChunk implementation mapping:** Platform window/surface adapter publishes framebuffer/focus/present capabilities; pure GUI metrics and frame policy live in client core.
14. **Evidence required before adoption:** 1.20.1 GUI-scale fixtures, Android lifecycle tests, surface capability matrix and power/frame-time measurements.
15. **Completion state:** COMPLETE_STATIC

## 0344 — `crates/horizon-client-render/src/android_controls.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `e98a45bc185f816bb5fd47931d8550dd8588b660`
3. **Size:** 117638 bytes (pinned Git tree)
4. **Coverage:** 1–3027 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Implements the Android touch-control runtime: multi-finger movement/look/buttons, virtual joystick and D-pad, tap/crosshair modes, item-aware actions, safe insets and control rendering.
6. **Dependencies / cross-references:** Android touch events, `InputSource`/HeldKeys, input actions and interaction state, player movement/held-item facts, layout settings/custom controls, HUD sprites and haptic adapter.
7. **Implementation / logic:** Assigns each active pointer to a control role; tracks movement/look/button captures and per-finger held actions; supports floating/fixed joystick, look drag, tap/hold interaction, sprint/jump/sneak/swim/fly and custom controls; applies safe-area movement and draws touch UI.
8. **Findings:** The per-pointer ownership model and explicit separation of movement/look/action captures are strong patterns for Android. It is highly coupled to Horizon 26.3 state and custom UX, including item heuristics and menu assumptions. A pointer-cancel, app pause, rotation, screen replacement or dropped motion event must release every action it owns. Heuristic item categories can drift from 1.20.1 or modded content; the target item-use API should decide tap/hold semantics. Multi-touch ordering and simultaneous attack/use need a clear resolver.
9. **RustChunk relevance:** Directly relevant to the user's Android objective, but must be decomposed and reimplemented against RustChunk's own input, player and screen models.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Platform-specific, Version-specific, Reference; **Reason:** Reuse pointer-role ownership, safe-area and input-mode concepts; do not transplant upstream gameplay heuristics.
11. **Target-version implications:** BLOCKED for direct behavior copy until 1.20.1 action mappings, block/entity/item interactions and player movement semantics are integrated.
12. **Follow-up checks:** Build an Android touch matrix: 1–5 fingers, move+look+button concurrency, long press/tap, pointer cancel, app pause/resume, rotation, cutout/gesture insets, inventory/chat/screens and held-item changes mid-gesture.
13. **RustChunk implementation mapping:** Android touch adapter maps raw MotionEvents to source-owned logical actions; gesture state machine is independent from rendering and 1.20.1 interaction resolver.
14. **Evidence required before adoption:** Instrumented Android touch tests, lifecycle/focus cancellation tests, 1.20.1 interaction parity fixtures and real-device latency/ergonomics measurements.
15. **Completion state:** COMPLETE_STATIC

## 0345 — `crates/horizon-client-render/src/android_controls/custom.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `e86488805a617125dcfc16567684c2ecedce7d68`
3. **Size:** 25723 bytes (pinned Git tree)
4. **Coverage:** 1–649 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Defines user-configurable touch buttons with up to several mapped actions, visibility/labels/geometry, hold/repeat behavior and rendering.
6. **Dependencies / cross-references:** Android touch pointer ownership, canonical input actions, layout/profile settings, button sprites and control editor.
7. **Implementation / logic:** Parses and sanitizes custom-button definitions, determines visible/active state, tracks held mapped tokens and repeat/latch/passthrough behavior, and renders button labels/icons.
8. **Findings:** This is a Horizon-specific customization layer. Multiple actions per button and per-finger ownership need careful release bookkeeping: releasing one custom button must not release an action still held by another finger/button/source. ASCII/legacy action tokens and preset format are compatibility surfaces. Header documents MIT adaptation from an upstream commit; preserve license/provenance if any portions are reused.
9. **RustChunk relevance:** Potential accessibility/customization feature after standard touch controls work; not needed for the minimum playable client.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional-future, License-review-required, Reference; **Reason:** Defer custom controls and do not copy code/assets until license/provenance review is recorded.
11. **Target-version implications:** Actions must be validated against RustChunk's 1.20.1 logical action registry, not the Horizon token set.
12. **Follow-up checks:** Fuzz config parsing, test overlapping buttons/fingers sharing one action, cancellation/disconnect, repeat timing, unknown tokens, profile migration and MIT notice preservation.
13. **RustChunk implementation mapping:** Optional data-driven overlay built atop source-owned HeldKeys, with reference counts/ownership per button token.
14. **Evidence required before adoption:** License/provenance approval, config schema tests, multi-source state-machine tests and Android editor/runtime integration tests.
15. **Completion state:** COMPLETE_STATIC

## 0346 — `crates/horizon-client-render/src/android_controls/editor.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `28b5c4a4b7565248a3b0b0ded6c6695cd502578b`
3. **Size:** 37427 bytes (pinned Git tree)
4. **Coverage:** 1–1002 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Implements an on-screen touch-control layout editor with selection, drag/resize, action capture, preview, undo/redo history and save/delete/create preset flows.
6. **Dependencies / cross-references:** Touch layouts/settings store, control definitions, button/action registry, localization, pointer capture, filesystem profile persistence and HUD rendering.
7. **Implementation / logic:** Captures editor pointers so they do not leak into gameplay, edits positions/scales/visibility, chooses actions, tracks undo/redo snapshots and confirms preset operations.
8. **Findings:** Editor pointer isolation and reversible edits are useful. The entire editor is optional product UI; ASCII-only action capture may not support IME composition or localized/unicode labels. History snapshots can consume substantial memory with many custom controls. Save failures, interrupted rename and stale selected preset must be surfaced, not silently reported as success.
9. **RustChunk relevance:** Nice-to-have customization, not a prerequisite for basic Android control layout.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional-future, Reference; **Reason:** Build the minimal default controls first and defer full editor UI.
11. **Target-version implications:** No direct 1.20.1 protocol dependence; editor presets may expose only the verified target actions.
12. **Follow-up checks:** Test multi-touch capture, undo/redo limits/memory, IME Unicode, screen rotation during drag, disk-full/permission failures and delete/replace confirmation.
13. **RustChunk implementation mapping:** Future standalone touch-layout editor over a versioned settings schema; keep it separate from gameplay input dispatch.
14. **Evidence required before adoption:** Usability tests on several phone aspect ratios, robust persistence tests and input-isolation integration tests.
15. **Completion state:** COMPLETE_STATIC

## 0347 — `crates/horizon-client-render/src/android_controls/layout.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `a11c2507201917d5febbe7b8deac8b1cde13df82`
3. **Size:** 93819 bytes (pinned Git tree)
4. **Coverage:** 1–2506 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Defines Android control layout/settings persistence, built-in styles, default button geometry, migration from older control counts and separate MCPE/GoyControl preset stores.
6. **Dependencies / cross-references:** Touch control runtime/editor, JSON serialization, filesystem, control action ids, screen size/safe insets and per-style preset catalog.
7. **Implementation / logic:** Loads and sanitizes settings, migrates 10/12/14-control layouts, persists joystick/touch mode/input selection/virtual mouse and vibration options, handles preset CRUD/copy/switch, applies safe insets and writes via temporary-file rename.
8. **Findings:** Versioned settings migration, safe-area math and separate preset namespaces are useful. The format is Horizon's custom data, not Vanilla's config schema. Filesystem failures need complete propagation; rename without directory fsync is not crash-durable on every filesystem. Floating-point geometry must be sanitized before use; migration must not overwrite a user's custom profile or contaminate one control system's directory.
9. **RustChunk relevance:** Core architecture if RustChunk creates configurable Android touch controls; the included MCPE/GoyControl presets themselves are optional and have independent provenance.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** Reuse safe migration/atomic-write concepts after defining a RustChunk-owned minimal schema; separately review preset provenance.
11. **Target-version implications:** No direct 1.20.1 protocol semantics, but action ids and default layout must map to the target controls. Preserve original user settings during migration.
12. **Follow-up checks:** Test old schema versions, corrupt/truncated JSON, out-of-range/NaN coordinates, duplicate ids, profile switch isolation, interrupted writes, permission/disk-full, safe insets and device rotation.
13. **RustChunk implementation mapping:** Versioned RustChunk Android input settings service with atomic writes and migration adapters; do not import upstream MCPE/Goy presets by default.
14. **Evidence required before adoption:** Schema specification, migration golden files, crash/failure injection, provenance review and Android layout screenshot/interaction tests.
15. **Completion state:** COMPLETE_STATIC

## 0348 — `crates/horizon-client-render/src/android_gamepad.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `8ede578e1807cdfda5ac965050572936d6f2e6c7`
3. **Size:** 12967 bytes (pinned Git tree)
4. **Coverage:** 1–378 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Translates Android controller KeyEvent codes and MotionEvent axes into normalized PadState, tracks multiple device ids and chooses the active input mode.
6. **Dependencies / cross-references:** Android OS event adapter, gamepad Button/PadState, trigger/hat axes, Settings/InputMode and frame polling.
7. **Implementation / logic:** Maps standard buttons and stick/trigger/hat axes; inverts Android Y axes; merges analog and digital triggers and key/hat D-pad; preserves brief presses until one poll; ignores neutral drift as takeover and clears disconnected devices.
8. **Findings:** Pure normalization code is a good platform boundary. Android axis layouts vary among controllers; current standard indices cover common devices but should be probed/capability-aware. Device-id reuse, trigger axis ranges (some report 0..1, others -1..1), duplicate Back mapping and lifecycle disconnects need real-device verification. Nonfinite values are sanitized.
9. **RustChunk relevance:** Directly relevant to USB/Bluetooth controller support on Android, with a much smaller surface than the full upstream gamepad subsystem.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Platform-specific, Reference; **Reason:** Reuse event-to-state approach but verify Android axis calibration and map to RustChunk actions.
11. **Target-version implications:** Controller buttons must resolve to 1.20.1 actions; Android Back/System handling must not conflict with game navigation.
12. **Follow-up checks:** Test common Xbox/PlayStation/generic USB/Bluetooth devices, axis range calibration, hats plus digital D-pad, trigger formats, device add/remove/reuse, app focus, brief press and volume/system key exclusion.
13. **RustChunk implementation mapping:** Android-specific event translator emits normalized device states; shared input layer handles action resolution and multi-source ownership.
14. **Evidence required before adoption:** Real Android controller corpus, per-device axis calibration tests and disconnect/short-press instrumented tests.
15. **Completion state:** COMPLETE_STATIC

## 0349 — `crates/horizon-client-render/src/controller_ui.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `1ee711e6acb9fa963f58d8f42cfdf7e8a6950b7a`
3. **Size:** 45498 bytes (pinned Git tree)
4. **Coverage:** 1–1129 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Implements the controller settings screen with pages for general/device/bindings, navigable focus, remapping capture, option controls and localized descriptions.
6. **Dependencies / cross-references:** PadSettings and Action/KeyMapping, controller glyphs/device info, input events, language resources, UI/HUD rendering and settings persistence.
7. **Implementation / logic:** Builds option rows and page navigation, moves focus by directional inputs, captures a controller button for a binding, resets changed bindings, and displays option values/device metadata.
8. **Findings:** The navigable UI state machine and binding-capture separation are reusable patterns. All option groups/glyph rows and labels are Horizon's custom settings. Binding capture must cancel on disconnect/focus loss and must not capture system keys; saved values must round-trip via the actual settings schema. Every user-visible string requires locale coverage.
9. **RustChunk relevance:** Optional after physical controller input works; not part of the first launch path.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional-future, Version-specific, Reference; **Reason:** Defer the settings screen and first expose only essential input mode/sensitivity options.
11. **Target-version implications:** Any visible action/binding must match the pinned 1.20.1 key map; upstream controller options cannot be assumed vanilla.
12. **Follow-up checks:** Test focus traversal, capture/cancel/reset, disconnect during capture, duplicate bindings, localization and settings save/load round trip.
13. **RustChunk implementation mapping:** Future input-settings UI consumes a stable `ControllerSettings` service and backend-neutral action catalog.
14. **Evidence required before adoption:** UI navigation tests, locale coverage, persistence compatibility fixtures and physical controller integration tests.
15. **Completion state:** COMPLETE_STATIC

## 0350 — `crates/horizon-client-render/src/hud.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `e67abc4fdce2aba0eac9321d3bb1d2b5f37a3915`
3. **Size:** 256721 bytes (pinned Git tree)
4. **Coverage:** 1–6154 EOF; complete UTF-8 text read through consecutive, non-overlapping chunks of at most 400 logical lines; pinned blob SHA matched.
5. **Purpose:** Builds the HUD texture atlas and sprite registry, animation/font data, GUI geometry batches and WGPU renderer, including Android atlas fitting and resource-pack compatibility.
6. **Dependencies / cross-references:** ResourceSource/pack layering, PNG/metadata decoders, fonts/text components, sprite/animation registry, OptiFine CIT/random/emissive/trim helpers, touch assets, WGPU device/queue, HUD shaders and render pipeline.
7. **Implementation / logic:** Collects and decodes texture resources, creates atlas placements under GPU texture limits, preserves logical GUI dimensions when shrinking static sprites, reserves dynamic slots/glyph rows, patches animated sprites/fonts, builds batched quads/text/inline objects, clips geometry, groups blend/depth runs and submits multiple WGPU pipelines.
8. **Findings:** Strong reusable seams include logical atlas rects separate from pixel resolution, mobile fallback that protects glyph/runtime slots, bounded image-header checks before decode, incremental font patches, preserving blend runs during clipping and distinct depth/glint passes. The implementation is heavily tied to Starling 26.3 asset schemas, CIT/OptiFine/trim/Horizon extras and wgpu API; it must not be transplanted wholesale. Remote images capped at 4096² still represent about 64 MiB RGBA before temporary copies; aggregate memory, concurrent decode, zip expansion and timeouts need budgets. CRC is intentionally tolerated in PNG decode, so structural/size checks remain essential. `clip_since` assumes complete six-vertex quads; callers/tests should guard incomplete geometry and blend-range alignment. Global `LAST_GUI_SCALE` legacy compatibility state can leak scale between views. Non-finite GUI/depth values need validation.
9. **RustChunk relevance:** A minimal renderer/HUD and small texture atlas are essential for Android; the full asset compatibility/OptiFine pipeline is far beyond the first playable milestone.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** Extract the atlas/batch/pipeline architecture only; rebuild a small 1.20.1 renderer and defer advanced pack/mod features.
11. **Target-version implications:** All sprites, GUI definitions, fonts, animation metadata, item/entity textures and shader behavior need to match Minecraft Java 1.20.1; 26.3 additions and Horizon-specific texture layers are not valid assumptions.
12. **Follow-up checks:** Audit atlas dimensions/overflow, aggregate decoded-memory cap, hostile PNG/ZIP expansion, concurrent decode limit, animated strip bounds, GUI logical-vs-texel sizing, dynamic slot immutability, clip/blend invariants, multi-view GUI scale, resize/reload lifecycle and low-end Android GPU limits.
13. **RustChunk implementation mapping:** Renderer pillar: staged minimal texture atlas + explicit sprite metadata + batched GUI primitives/text, with platform GPU adapter; add pack/CIT/animation features only after vanilla 1.20.1 baseline.
14. **Evidence required before adoption:** 1.20.1 vanilla resource corpus, image/ZIP adversarial tests, geometry/property tests, Naga/WGSL validation, GPU capability matrix and measured Android memory/frame-time data.
15. **Completion state:** COMPLETE_STATIC

## 0351 — `crates/horizon-client-render/src/hud_layout.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `314ff99691c9571cf0c006b0523083bcfdecee58`
3. **Size:** 30759 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Builds pure GUI draw-call descriptions for the vanilla HUD: hotbar/offhand, crosshair, armor, hearts, food, air, mount health, XP bar, overlays and chat-related layout.
6. **Dependencies / cross-references:** Font/text abstractions, item draw metadata, HUD sprite ids, health/random inputs, GUI pose operations and renderer draw-call types.
7. **Implementation / logic:** Computes positions and sprite/text/fill/blit commands without drawing immediately; represents matrix push/pop and item pop animation as explicit pose data.
8. **Findings:** The pure extraction boundary is excellent for deterministic parity tests. Layout values, sprite names and health behavior follow the pinned upstream vanilla version, which is not the approved 1.20.1 baseline. Mobile gauge placement is an additional MIT-derived behavior and must be kept separate from vanilla parity.
9. **RustChunk relevance:** HUD and GUI are essential for a playable client; the extract-then-render boundary supports unit fixtures and backend independence.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** Keep the draw-command model and parity approach; rebuild exact 1.20.1 calculations and retain notices for adapted mobile code.
11. **Target-version implications:** Do not import modern HUD sprite ids, health/armor variants or draw ordering without comparing the Java 1.20.1 client.
12. **Follow-up checks:** Compare every draw position/order, health randomization, hotbar pop, attack indicator, offhand placement, chat background and color rounding to 1.20.1; test narrow screens and left-handed mode.
13. **RustChunk implementation mapping:** Client HUD pillar: pure 1.20.1 state-to-GUI-command extractor, separate from the renderer that consumes commands.
14. **Evidence required before adoption:** Java 1.20.1 GUI fixtures, deterministic layout snapshots, item/heart animation parity, mobile safe-area tests and license/provenance record.
15. **Completion state:** COMPLETE_STATIC

## 0352 — `crates/horizon-client-render/src/keypad.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `fe35f5f20aae885c0cc33d186f302e36ac20bf70`
3. **Size:** 18085 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Maps keyboard, numeric keypad, phone number keys, D-pad and TV remote inputs into a normalized controller state with configurable bindings.
6. **Dependencies / cross-references:** Keybind name/code mapping, Android physical key identifiers, gamepad Button/PadState and JSON settings persistence.
7. **Implementation / logic:** Keeps held keys and pending short presses; derives movement/look axes and attack/use/jump/sneak/inventory actions from a profile table; profile changes clear prior state.
8. **Findings:** The adapter lets alternate physical devices reuse the controller pipeline rather than duplicate gameplay input. Saved action strings and the mapping inventory are Horizon-specific; the Android numeric key codes need a versioned platform adapter.
9. **RustChunk relevance:** Optional accessibility path for physical keyboards/remotes on Android; not necessary for touch-only first launch.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Platform-specific, Optional-future, Reference; **Reason:** Reuse the normalized-state adapter after defining RustChunk-owned actions.
11. **Target-version implications:** The action set and default mappings must be reconstructed from Vanilla 1.20.1 key actions; do not adopt saved profile names verbatim.
12. **Follow-up checks:** Test two keys bound to one action, one key bound to several actions, very short presses between polls, profile switching while held, Android D-pad diagonals and system-key exclusion.
13. **RustChunk implementation mapping:** Input pillar: optional keypad adapter feeding shared normalized device state and source-owned held-key logic.
14. **Evidence required before adoption:** AOSP event fixtures, action-map tests, settings migration tests and Android physical-keyboard/remote device tests.
15. **Completion state:** COMPLETE_STATIC

## 0353 — `crates/horizon-client-render/src/pad_cursor.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `25a7e2586566091a5a70ef2c11fa01902036c3be`
3. **Size:** 1465 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Defines a controller inventory/menu crosshair sprite and computes its top-left draw position so its center matches a logical GUI point.
6. **Dependencies / cross-references:** HUD sprite atlas, packaged PNG asset, controller cursor target coordinates and GUI pixel scale.
7. **Implementation / logic:** Provides fixed logical drawn dimensions, atlas sprite identity, asset bytes and a pure center-to-origin coordinate transform.
8. **Findings:** The coordinate helper is generic; the built-in artwork and sprite namespace are Horizon-specific. The embedded PNG requires license/provenance review before reuse.
9. **RustChunk relevance:** Optional navigation polish for controller-operated inventories, not a blocker for game rendering or touch.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional-future, License-review-required, Reference; **Reason:** Keep the geometry idea only if controller cursor navigation is selected.
11. **Target-version implications:** No protocol dependency; cursor positioning must use RustChunk GUI scaling and screen coordinate conventions.
12. **Follow-up checks:** Verify atlas asset provenance, hit-point alignment at GUI scales, high-DPI behavior and cursor visibility across menu transitions.
13. **RustChunk implementation mapping:** Optional controller UI cursor layer, using RustChunk-owned art or a validated crosshair asset.
14. **Evidence required before adoption:** Asset license record and screenshot/geometry tests across GUI scale factors.
15. **Completion state:** COMPLETE_STATIC

## 0354 — `crates/horizon-client-render/src/pad_glyph.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `e79c734e7c4531c5876332884139c619c0de7fd2`
3. **Size:** 24746 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Resolves logical controller actions to Xbox, PlayStation or Nintendo glyph art, labels, colors, dimensions and drawing operations.
6. **Dependencies / cross-references:** Gamepad Button/GlyphOf/PadSettings, HUD atlas and batch renderer, embedded Horizon controller PNGs and resource-pack sprite overrides.
7. **Implementation / logic:** Encapsulates controller family and letter-mode decisions in Glyphs; computes text fallback or atlas art dimensions and emits scaled sprites or labeled keycaps.
8. **Findings:** Keeping physical button labels hidden behind a resolved glyph object is a good abstraction. Button enumerations, family art, colors and bundled assets are Horizon-specific; pack-provided images can have dimensions unlike built-in art.
9. **RustChunk relevance:** Useful after external controller support is working; the renderer can initially use simple text labels.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Optional-future, Version-specific, License-review-required; **Reason:** Preserve the opaque resolved-glyph API but rebuild from RustChunk's action map and approved assets.
11. **Target-version implications:** Ensure display labels represent the actual mapped physical button for Nintendo letter mode and do not assume upstream button ordinals.
12. **Follow-up checks:** Test missing/oversized pack sprites, unknown controller families, remapping, unbound actions, atlas absence, text fallback and asset license notices.
13. **RustChunk implementation mapping:** Controller UI presentation adapter from logical action to approved glyph metadata; no gameplay logic in the glyph layer.
14. **Evidence required before adoption:** Controller family fixtures, asset provenance/license review, atlas bounds validation and localization/accessibility tests.
15. **Completion state:** COMPLETE_STATIC

## 0355 — `crates/horizon-client-render/src/radial_editor.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `527799ab95a7d7fce9f7e31425949b580b359834`
3. **Size:** 33891 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Implements settings UI for creating, editing, reordering and persisting custom controller radial-menu pages and slots.
6. **Dependencies / cross-references:** Radial page/action models, controller settings, localization, focus navigation, button capture and JSON persistence.
7. **Implementation / logic:** Maintains editor selection and staged page edits, validates slot/page limits, supports add/remove/reorder/assign flows, and exposes preview/render state.
8. **Findings:** This is a product-level Horizon feature rather than a Vanilla requirement. Editor state must not mutate live gameplay bindings until save/confirm; action tokens can become stale as registries change.
9. **RustChunk relevance:** A future controller customization feature; outside the minimum Android playable milestone.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional-future, Version-specific, Reference; **Reason:** Defer until core touch/controller controls and persistence are stable.
11. **Target-version implications:** Any future radial action must resolve against RustChunk's 1.20.1 canonical action registry.
12. **Follow-up checks:** Fuzz page/slot limits and stale actions; test cancel vs save, focus navigation, duplicate slots, settings migration, screen rotation and interrupted file writes.
13. **RustChunk implementation mapping:** Optional controller-settings module separated from runtime input dispatch.
14. **Evidence required before adoption:** UI state tests, settings-schema golden files, action-registry validation and Android usability tests.
15. **Completion state:** COMPLETE_STATIC

## 0356 — `crates/horizon-client-render/src/radial_overlay.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `e46d16162adc8290f1b37234d9323b0ea401a1ee`
3. **Size:** 66893 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Renders and manages the controller radial menu overlay, including page/slot selection, stick direction, hover state and menu transitions.
6. **Dependencies / cross-references:** Radial page data, PadState/analog sticks, action registry, HUD batch drawing, controller glyphs and UI feedback.
7. **Implementation / logic:** Converts stick direction to a slot, animates/selects page entries, shows the overlay and forwards a chosen action to the owning input layer instead of implementing gameplay itself.
8. **Findings:** The separation between radial visual selection and action execution is reusable. The actual slot layouts, actions, icon assets, transition timing and input semantics are Horizon-specific.
9. **RustChunk relevance:** Optional navigation convenience; default Android UI should not depend on it.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional-future, Version-specific, License-review-required, Reference; **Reason:** Defer and do not ship Horizon-only actions/art by implication.
11. **Target-version implications:** A selected slot cannot directly invoke unsupported post-1.20.1 actions; dispatch must be mediated by RustChunk's action registry and current screen context.
12. **Follow-up checks:** Test zero-stick and boundary directions, stick deadzone, page switch while held, focus/cancel, unknown actions, overlay occlusion and low frame rates.
13. **RustChunk implementation mapping:** Future optional controller radial overlay over a backend-neutral action dispatcher.
14. **Evidence required before adoption:** Version-pinned action tests, UI navigation integration tests, asset provenance and device usability measurements.
15. **Completion state:** COMPLETE_STATIC

## 0357 — `crates/horizon-client-render/src/touch.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `b38a955a6118d76ca284c411b23e4f26dd84cc79`
3. **Size:** 23471 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Provides touch-specific event and pointer handling used to bridge touch contacts into the client/render input lifecycle.
6. **Dependencies / cross-references:** Platform touch events, pointer identifiers, GUI coordinate conversion, touch-control state and screen/window lifecycle callbacks.
7. **Implementation / logic:** Tracks contact state and routes pointer movement/press/release/cancel information to the owning touch consumer, keeping touch-specific mechanics out of the generic renderer.
8. **Findings:** Pointer cancel and app/window lifecycle handling are the critical invariants: every gesture that owns an action must be released on cancellation, focus loss or view teardown. Exact event source and coordinate units depend on the platform adapter.
9. **RustChunk relevance:** A robust touch bridge is essential for Android; the higher-level gesture/control design should remain independent of GPU rendering.
10. **Decision:** **Primary:** Essential; **Qualifiers:** Platform-specific, Reference; **Reason:** Keep a narrowly scoped pointer lifecycle adapter with explicit cancellation and ownership.
11. **Target-version implications:** Do not assume the desktop window backend's pointer IDs, scale or event ordering match Android MotionEvent behavior.
12. **Follow-up checks:** Test multi-pointer IDs, pointer reuse, cancel without up, rotation, pause/resume, window recreation, density changes and simultaneous GUI/gameplay touch.
13. **RustChunk implementation mapping:** Android touch adapter -> pointer ownership state machine -> logical action source; renderer consumes visual state only.
14. **Evidence required before adoption:** Instrumented Android touch lifecycle tests and deterministic pointer event replay covering cancellation and device lifecycle.
15. **Completion state:** COMPLETE_STATIC

## 0358 — `crates/horizon-client-render/src/widgets.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `41cf22b36738bde1dff135359864222cdb87499f`
3. **Size:** 54150 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Maintains a readable/semantic representation of interface widgets for controller navigation, accessibility and external control surfaces.
6. **Dependencies / cross-references:** GUI widget identity/bounds, labels and hierarchy, focus state, controller input, UI event dispatch and HUD/window geometry.
7. **Implementation / logic:** Builds or updates semantic nodes for visible controls, exposes labels and geometry, and keeps widget navigation/activation separate from the pixels drawn by the HUD.
8. **Findings:** A semantic tree can enable accessibility and controller navigation without reverse-engineering pixels. Stale node ids, reparenting, hidden widgets and coordinate transforms need careful lifecycle handling. Several node actions may be Horizon-specific.
9. **RustChunk relevance:** Potentially valuable for usable Android UI and hardware controller support, but not a prerequisite for initial world rendering.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Optional-future; **Reason:** Reuse semantic widget separation after identifying the chosen Android accessibility/navigation API.
11. **Target-version implications:** Widget roles/actions and navigation must be mapped to RustChunk's actual 1.20.1 screens; renderer geometry alone is not authoritative.
12. **Follow-up checks:** Test rebuild while focused, hidden/disabled nodes, screen changes, duplicate labels, text scaling, external accessibility services and coordinate scaling.
13. **RustChunk implementation mapping:** UI semantics service producing stable widget ids/actions consumed by Android accessibility and controller navigation adapters.
14. **Evidence required before adoption:** Android accessibility integration, focus/order tests, screen-reader semantics review and stale-node lifecycle tests.
15. **Completion state:** COMPLETE_STATIC

## 0359 — `crates/horizon-client-render/src/camera.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `45bac78b7738b1169dc68071bc0cd7874e9a6da3`
3. **Size:** 49424 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Implements the client camera model, view/projection transforms, field of view, bobbing, fluid/death effects, zoom and target-specific camera motion.
6. **Dependencies / cross-references:** Player/entity pose and eye height, render-view state, options, world tick/partial tick, matrix/quaternion math and renderer frustum.
7. **Implementation / logic:** Computes camera orientation/position and view matrices, applies camera mode offsets and motion effects, and exposes projection inputs for culling and ray calculations.
8. **Findings:** The mathematical decomposition is useful, but tiny float-order, signed-zero, quaternion and interpolation differences can affect Vanilla parity. Many inputs and special cases are tied to the later source version.
9. **RustChunk relevance:** Core client rendering and interaction depend on a correct camera; camera math is high priority for a playable renderer.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Reimplement and compare formulas rather than copy constants or modern entity states.
11. **Target-version implications:** All offsets, FOV rules, bob/death/fluid effects and entity camera handling must match Java 1.20.1 exactly.
12. **Follow-up checks:** Differential-test first person/third person/spectator, riding, sleeping, water/lava, hurt/death, view bob, zoom, extreme pitch and partial ticks.
13. **RustChunk implementation mapping:** Pure RustChunk camera pose service shared by renderer, frustum and ray/interaction systems.
14. **Evidence required before adoption:** Java 1.20.1 camera fixtures, matrix numerical tolerances, mode transition replays and visual comparisons.
15. **Completion state:** COMPLETE_STATIC

## 0360 — `crates/horizon-client-render/src/chunk.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `ff1884628868f75e26c1be79189c70f89411b6e9`
3. **Size:** 58503 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Models chunk-section block states, biome palettes, block/sky light data and section snapshots with shared ownership and copy-on-write updates.
6. **Dependencies / cross-references:** Block-state registry ids, NBT/network palette decoders, section coordinates/world height, biome ids, heightmaps and lighting arrays.
7. **Implementation / logic:** Stores packed palette data and arrays, clones shared snapshots cheaply, mutates through copy-on-write, and tracks stale heightmap columns after block edits.
8. **Findings:** Shared-section snapshots and column-level stale masks can reduce memory and recomputation. Unknown block ids falling back to air can hide registry/protocol mismatches; palette bit widths, minY/height and light defaults are version/world-specific.
9. **RustChunk relevance:** Fundamental world data model for any 3D client; directly relevant to loading and displaying 1.20.1 worlds.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Keep COW/snapshot concepts but rebuild section layout, palette decoding and heightmap/light defaults from 1.20.1.
11. **Target-version implications:** Starling's world-height constants and block/biome data format must not be assumed for 1.20.1 or all dimensions.
12. **Follow-up checks:** Validate palette transitions and bit-width boundaries, unknown registry ids, empty/all-air sections, dimension minY/height, light nibble defaults, COW snapshot isolation and stale-heightmap repair.
13. **RustChunk implementation mapping:** World data pillar: version-pinned section representation feeding meshing/light; immutable read snapshots for workers, controlled mutation on world thread.
14. **Evidence required before adoption:** 1.20.1 packet/NBT fixtures, property-based palette round trips, dimension fixtures, snapshot mutation tests and memory profiling.
15. **Completion state:** COMPLETE_STATIC

## 0361 — `crates/horizon-client-render/src/chunk_map.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `39a5c6a2804c55d9cad8ec83f6585a807c945709`
3. **Size:** 28871 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Tracks loaded chunk/section membership, spatial lookup and revision changes used to invalidate renderer data.
6. **Dependencies / cross-references:** Chunk section keys and bounds, world/chunk lifecycle notifications, resident renderer caches and visibility queries.
7. **Implementation / logic:** Maintains spatial membership and bounds, updates revisions on membership changes and supports nearby/visible section enumeration without tying membership changes to block-content changes.
8. **Findings:** Separating membership revisions from section content revisions avoids invalidating expensive meshes for unrelated changes. Cache eviction, replacement and world switches must invalidate all stale references.
9. **RustChunk relevance:** Important for streaming and renderer scheduling in an Android client with constrained memory.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference; **Reason:** Adopt revision separation and explicit lifetime/eviction contracts after defining RustChunk's world ownership.
11. **Target-version implications:** Coordinate limits, section height and chunk-distance semantics must follow target protocol and 1.20.1 world bounds.
12. **Follow-up checks:** Test insert/remove/replace at same key, revision wrap, world switch, unload during worker task, stale bounds and deterministic visibility enumeration.
13. **RustChunk implementation mapping:** World streaming membership index with explicit generation tokens for asynchronous meshing jobs.
14. **Evidence required before adoption:** State-machine tests for membership/revisions, unload/reload races and bounded-cache stress tests.
15. **Completion state:** COMPLETE_STATIC

## 0362 — `crates/horizon-client-render/src/level_loading.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `5f13ef068e128eb98dcc8af418494f95e18bf1c7`
3. **Size:** 34276 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Coordinates client level/chunk loading, updates, asynchronous preparation and lifecycle transitions between dimensions/worlds.
6. **Dependencies / cross-references:** Chunk packet/cache inputs, dimension metadata, chunk map, light and meshing queues, renderer resources and world state.
7. **Implementation / logic:** Routes chunk arrivals, partial updates, unloads and dimension changes through world/renderer stages, with job cancellation or invalidation when a level changes.
8. **Findings:** Lifecycle correctness is more important than throughput: old-dimension jobs must not publish into a new level, and unload must cancel/reject stale work. Queue bounds and ordering should be explicit.
9. **RustChunk relevance:** A client cannot render a world reliably without a robust level/chunk load pipeline.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Reuse staged lifecycle/worker separation; implement the exact 1.20.1 protocol and dimension transition order.
11. **Target-version implications:** Target packet forms, dimension identifiers and chunk/light sequencing need Java 1.20.1 parity.
12. **Follow-up checks:** Test dimension switch with in-flight jobs, chunk unload/reload, partial packet ordering, duplicate updates, reconnect, cancellation and memory caps during rapid exploration.
13. **RustChunk implementation mapping:** World loader service: protocol decoding -> version-pinned world state -> bounded worker jobs -> generation-checked renderer publication.
14. **Evidence required before adoption:** Deterministic packet replay fixtures, concurrency/race tests, cancellation tests and Android memory/queue telemetry.
15. **Completion state:** COMPLETE_STATIC

## 0363 — `crates/horizon-client-render/src/light.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `265bc03bb00f681e46c8633485cf3024596ecacf`
3. **Size:** 113598 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Implements sky/block light propagation and removal over block shapes and section boundaries, including incremental relight after local changes.
6. **Dependencies / cross-references:** Block occlusion/emission shapes, chunk section data, sky source rules, neighbor sections, dirty column masks and light arrays.
7. **Implementation / logic:** Uses direction-aware occlusion, distinct increase/decrease propagation, search queues and unlit-region invalidation; propagates across neighboring sections and schedules full relight when incremental state is insufficient.
8. **Findings:** Correctness depends on exact opacity/emission/shape semantics and dimension sky behavior. Incremental decrease must not leave ghost light; unloaded neighbors and incomplete chunks must be handled conservatively. Source contains comparison tests against an upstream-style algorithm, but those tests were not run.
9. **RustChunk relevance:** Lighting is a major visual/performance system and essential for credible 1.20.1 world rendering.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Version-specific, Reference; **Reason:** Port the algorithmic structure only after defining 1.20.1 block light properties and dimension rules.
11. **Target-version implications:** The algorithm's tables and neighbor rules may target later blocks and height range; not directly compatible by assumption.
12. **Follow-up checks:** Differential-test torch removal, enclosed caves, transparent shapes, skylight shafts, chunk borders/unloaded neighbors, dimension transitions and repeated edits.
13. **RustChunk implementation mapping:** RustChunk lighting service over target block-state occlusion/emission metadata, with deterministic dirty-region scheduling.
14. **Evidence required before adoption:** Java 1.20.1 light engine oracle fixtures, randomized world comparisons, edge-case tests and measured low-end Android performance.
15. **Completion state:** COMPLETE_STATIC

## 0364 — `crates/horizon-client-render/src/mesher.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `9c87aecdaed8b44b4f7e5f913294019a64f7a120`
3. **Size:** 119520 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Builds section geometry from block/biome/light data, including face visibility, model variants, fluids, tint, ambient occlusion and render-layer grouping.
6. **Dependencies / cross-references:** Block-state/model tables, baked models, texture sprites, neighbor sections, lighting, resource packs, fluid state and GPU terrain vertex formats.
7. **Implementation / logic:** Uses padded neighborhood snapshots and precomputed visibility/shape/model tables, assembles solid/translucent/tinted geometry, applies AO/color and groups draw ranges/layers for upload.
8. **Findings:** Precomputed tables and scratch buffers are likely efficient, but correctness is coupled to model JSON, block-state registry, render-layer rules and asset metadata. Neighbor availability and translucent ordering need explicit handling.
9. **RustChunk relevance:** Critical for displaying the Minecraft world; one of the most central renderer components.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Version-specific, Reference; **Reason:** Rebuild against 1.20.1 registries, block models and shaders; retain only verified optimization patterns.
11. **Target-version implications:** Model formats, state properties, render types and block ids reflect the pinned source's version/resources, not automatically 1.20.1.
12. **Follow-up checks:** Differentially test occlusion faces, stair/slab/fence connections, fluids, AO, tinted leaves/grass, transparent blocks, animated layers, chunk borders and missing models.
13. **RustChunk implementation mapping:** Terrain pipeline: versioned asset/model baker -> immutable MeshTables -> bounded per-section meshing workers -> typed mesh output.
14. **Evidence required before adoption:** 1.20.1 asset/model corpus, reference screenshots/geometry goldens, property tests, adversarial resource-pack tests and Android mesh-time benchmarks.
15. **Completion state:** COMPLETE_STATIC

## 0365 — `crates/horizon-client-render/src/render_geometry.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `92febc8a5669ee94473c8f30ab65fd9f0376dc88`
3. **Size:** 3003 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Defines shared geometry types, vertex/instance layouts or helper contracts used between scene extraction and the render backend.
6. **Dependencies / cross-references:** Mesh/scene data producers, GPU vertex descriptions, draw builders and math types.
7. **Implementation / logic:** Provides compact data representations and conversion helpers that downstream rendering code consumes.
8. **Findings:** GPU layout contracts are sensitive to padding, alignment, integer normalization and shader locations; a silent mismatch can corrupt the whole scene.
9. **RustChunk relevance:** Important boundary for a correct and portable renderer, though not a complete rendering system itself.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference; **Reason:** Keep explicit typed geometry contracts and verify byte layout against RustChunk shaders.
11. **Target-version implications:** Only the data structures are portable; attribute order and sizes must match RustChunk's selected backend/shader design.
12. **Follow-up checks:** Assert size/alignment/offsets, test integer/float encodings and validate shader vertex input locations.
13. **RustChunk implementation mapping:** Central RustChunk render-types module with compile-time layout assertions shared by mesher and GPU upload.
14. **Evidence required before adoption:** Rust size/offset assertions, GPU validation-layer tests and minimal shader integration tests.
15. **Completion state:** COMPLETE_STATIC

## 0366 — `crates/horizon-client-render/src/render_slots.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `a9c24d8ca7575d5949c41cc34e21e9861f59b9fe`
3. **Size:** 3164 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Provides stable slot/index bookkeeping for render resources or draw categories and their owners.
6. **Dependencies / cross-references:** Scene/render producers, slot allocation, renderer resource tables and frame submission.
7. **Implementation / logic:** Assigns and tracks finite render slots, maps logical owners to slot ids and supports reuse/removal without changing unrelated allocations.
8. **Findings:** Slot reuse needs generation/version protection to prevent stale asynchronous results from writing into a recycled slot. Global or one-time initialization can complicate isolated tests and multiple renderer instances.
9. **RustChunk relevance:** Useful to keep resource indices compact, but must be designed around RustChunk's world/device lifetimes.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference; **Reason:** Use generation-safe handles if stable slot allocation materially simplifies GPU tables.
11. **Target-version implications:** No Minecraft protocol semantics; slot identities must be internal and not serialized as game ids.
12. **Follow-up checks:** Test exhaustion, free/reuse, duplicate removal, generation wrap, renderer recreation and multi-world isolation.
13. **RustChunk implementation mapping:** Renderer-internal generational slot allocator owned by each device/context.
14. **Evidence required before adoption:** Allocator property tests, stale-handle tests and device recreation stress tests.
15. **Completion state:** COMPLETE_STATIC

## 0367 — `crates/horizon-client-render/src/render_views.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `b76639c3741537e98a04b5e4bf30b0bb2ba6d4ea`
3. **Size:** 29739 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Manages secondary render views and nested views such as mirrors or portal-like surfaces, including size/depth limits and per-view isolation.
6. **Dependencies / cross-references:** Camera/frustum state, view graph, target textures, world/dimension context, renderer resource budgets and screen geometry.
7. **Implementation / logic:** Validates dimensions/FOV/clipping, limits nested depth and number/size of views, maintains parent-before-child ordering and isolates view resources by level.
8. **Findings:** Explicit limits are critical for untrusted or mod-provided view graphs; validate multiplication/overflow and aggregate texture memory. Nested views can multiply draw work rapidly.
9. **RustChunk relevance:** Likely optional for first playable build; architecture can be deferred until primary camera/surface is stable.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional-future, Reference; **Reason:** Defer portals/mirrors/secondary views until the base renderer works.
11. **Target-version implications:** Any world/dimension context must be RustChunk 1.20.1-specific; advanced view effects are not Vanilla baseline requirements.
12. **Follow-up checks:** Fuzz negative/huge dimensions, depth overflow, cycles, parent missing, world switch, aggregate allocation and stale target cleanup.
13. **RustChunk implementation mapping:** Optional bounded render-view graph owned by renderer; default build uses one primary view.
14. **Evidence required before adoption:** Graph validation tests, GPU memory budget tests and visual tests after the main renderer is stable.
15. **Completion state:** COMPLETE_STATIC

## 0368 — `crates/horizon-client-render/src/section_mask.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `7a0e2e52894383644164a9acacdaf39ac867de08`
3. **Size:** 4933 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Represents per-section or per-neighbor visibility using compact fixed-size bit masks to speed culling and adjacency tests.
6. **Dependencies / cross-references:** Section coordinates, direction/face enumeration, visibility traversal and renderer resident cache.
7. **Implementation / logic:** Packs visibility flags into a fixed number of machine words and provides bitwise membership/union/intersection operations.
8. **Findings:** Compact masks are fast, but bit ordering and valid-bit count must be consistent across producer/consumer and handle unused trailing bits deterministically.
9. **RustChunk relevance:** Potential low-cost optimization for chunk visibility and face traversal.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference; **Reason:** Reuse compact masks only after choosing RustChunk's visibility topology and proving the bit mapping.
11. **Target-version implications:** Bit numbering is an internal contract; it must not be treated as a protocol field.
12. **Follow-up checks:** Test all bit positions, word-boundary crossings, empty/full masks, invalid bits, set/clear/union and serialization-free behavior.
13. **RustChunk implementation mapping:** Renderer visibility primitive using explicit direction enums and compile-time mask size.
14. **Evidence required before adoption:** Exhaustive bit-operation tests and culling parity tests with known section graphs.
15. **Completion state:** COMPLETE_STATIC

## 0369 — `crates/horizon-client-render/src/server_terrain.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `f7e03b61580f4396472457943f32cb85adcc63a1`
3. **Size:** 37158 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Builds distant terrain LOD from server-sent chunks and optional read-only local map/cache data, avoiding reliance on world seed generation.
6. **Dependencies / cross-references:** Server chunk snapshots, heightmaps/biomes, dimension context, Anvil region reader, external map caches, LRU storage and terrain meshing.
7. **Implementation / logic:** Keeps a bounded column/chunk cache, derives distant geometry, resolves stale data from read-only legacy caches and limits cached regions/chunks.
8. **Findings:** Using server-sent data avoids seed assumptions but stale external cache data can display geometry the server has since changed. Region parsing is a security boundary: path traversal, decompression bounds and DataVersion migration must be checked.
9. **RustChunk relevance:** Far terrain is optional visual enhancement; not a first-launch requirement.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional-future, Version-specific, Reference; **Reason:** Defer distant LOD and third-party cache readers until live chunk rendering and protocol stability are done.
11. **Target-version implications:** DataVersion and dimension height mapping in cache files must be validated for 1.20.1; never infer or generate authoritative world content from a client cache.
12. **Follow-up checks:** Test hostile/corrupt region files, path normalization, decompression bombs, world/dimension cache isolation, stale updates, LRU caps and server disconnect.
13. **RustChunk implementation mapping:** Optional read-only far-terrain layer consuming validated server snapshots; keep all cache reads sandboxed and non-authoritative.
14. **Evidence required before adoption:** 1.20.1 region fixtures, fuzzed Anvil/NBT parser, sandbox/path tests, memory cap tests and visual stale-cache scenarios.
15. **Completion state:** COMPLETE_STATIC

## 0370 — `crates/horizon-client-render/src/terrain_model.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `c7c9b1b60edcb72b4a76ed8ce06447cede76d019`
3. **Size:** 7906 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Converts baked/native model data into terrain mesh vertices and texture references for renderer upload.
6. **Dependencies / cross-references:** Model face definitions, sprite registry/atlas, vertex attributes, block model transform and terrain mesh builders.
7. **Implementation / logic:** Resolves every face/sprite and validates the whole model before appending vertices, preventing partially emitted geometry when a later sprite or face fails.
8. **Findings:** Prevalidation before mutation is a valuable atomicity pattern. Transform, UV, tint and face orientation must still follow the target model pipeline.
9. **RustChunk relevance:** Useful for static block/item model conversion but depends on the full 1.20.1 asset pipeline.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Keep preflight validation/atomic emission; rebuild transforms/UV and mesh contracts for 1.20.1.
11. **Target-version implications:** The native model source format and model tables reflect upstream resource formats; compare to the target vanilla model baker.
12. **Follow-up checks:** Test missing sprite on late face, malformed UV, rotations, mirrored faces, tint indices, null/empty geometry and no-partial-write guarantees.
13. **RustChunk implementation mapping:** Model adapter that validates/bakes into immutable RustChunk mesh chunks before writing to live geometry.
14. **Evidence required before adoption:** 1.20.1 model/texture fixtures, malformed-model tests, geometry goldens and license/resource provenance checks.
15. **Completion state:** COMPLETE_STATIC

## 0371 — `crates/horizon-client-render/src/terrain_model_tests.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `8106b3882de30fa2981d4cf33209892b3b3b6cf7`
3. **Size:** 5188 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Contains targeted tests for native terrain model conversion, sprite lookup, geometry and failure behavior.
6. **Dependencies / cross-references:** Terrain model converter, model fixture builders, sprite registry and mesh vertex format.
7. **Implementation / logic:** Exercises geometry/lookup/error invariants with synthetic models and expected mesh values.
8. **Findings:** Tests provide useful specifications and regression ideas but were only read as source; they were not executed here. Their expected assets/state may target the newer upstream version.
9. **RustChunk relevance:** Important test reference for porting the model pipeline; no direct runtime code.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Test-only, Version-specific, Reference; **Reason:** Recreate tests against RustChunk's own model format and 1.20.1 fixtures.
11. **Target-version implications:** Passing these source tests would not establish target-version parity unless fixtures are verified to match 1.20.1.
12. **Follow-up checks:** Review coverage of missing textures, invalid bounds, face ordering, vertex counts, transforms and partial-write behavior; add property/fuzz cases.
13. **RustChunk implementation mapping:** Model conversion regression suite in the RustChunk renderer test target.
14. **Evidence required before adoption:** Runnable CI tests on frozen target fixtures, geometry hashes/snapshots and a known Java 1.20.1 reference corpus.
15. **Completion state:** COMPLETE_STATIC

## 0372 — `crates/horizon-client-render/src/world.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `d0d31dfc472e945aad830c08b0a06084faadab06`
3. **Size:** 41640 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Maintains the renderer-facing world model, block/chunk mutations, dirty columns and invalidation signals for lighting, meshing, heightmaps and visibility.
6. **Dependencies / cross-references:** Chunk/section store, block-state registry, light engine, mesher, chunk map, world border and asynchronous renderer jobs.
7. **Implementation / logic:** Applies block/entity/section changes, tracks dirty categories and per-column masks, and schedules relight/remesh or other derived-state updates without rebuilding the entire world.
8. **Findings:** Explicit dirty-state propagation is central to correctness. A mutation must invalidate every derived consumer, while duplicate updates should coalesce; unloaded or replaced chunks must not receive stale worker results.
9. **RustChunk relevance:** Core world-to-render coordination, highly relevant to a playable client.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Keep dirty-state separation and column masks; implement against RustChunk's own 1.20.1 world/protocol state.
11. **Target-version implications:** Block update order, height limits, light semantics and derived metadata must be checked against target Vanilla behavior.
12. **Follow-up checks:** Test edits while meshing, repeated edits, section unload, chunk replacement, relight after opacity change, block entity update and dimension switch.
13. **RustChunk implementation mapping:** World mutation coordinator emitting typed dirty events to light/mesh/heightmap/render systems with generation-checked tasks.
14. **Evidence required before adoption:** Deterministic packet replay, dirty-flag invariant tests, concurrency tests and 1.20.1 reference-world screenshots.
15. **Completion state:** COMPLETE_STATIC

## 0373 — `crates/horizon-client-render/src/worldborder.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `12991b4723a6b65529bc2aff32b56105e7861532`
3. **Size:** 9236 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Represents and renders the world border as a bounded visual surface/overlay around the playable world region.
6. **Dependencies / cross-references:** World-border center/size/interpolation state, camera position, render view, world projection and shader/material pipeline.
7. **Implementation / logic:** Computes border geometry and visual parameters based on camera distance and border state.
8. **Findings:** World-border state is server-driven; the renderer must not change collision or authoritative border behavior. Visual clipping and interpolation need float/precision care at large world coordinates.
9. **RustChunk relevance:** A Vanilla visual element expected for correct world presentation but not required for initial boot.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference; **Reason:** Keep visual separation from gameplay bounds; rebuild rendering parameters against 1.20.1.
11. **Target-version implications:** Border interpolation and warning/distance visuals must match the 1.20.1 client and must not become a substitute for server enforcement.
12. **Follow-up checks:** Test border center/size interpolation, extreme coordinates, camera crossing, dimension switch, missing chunks and transparent blending.
13. **RustChunk implementation mapping:** World-border renderer consuming immutable server-authoritative border state, separate from collision/interaction checks.
14. **Evidence required before adoption:** 1.20.1 world-border packet fixtures and visual comparisons at multiple camera distances.
15. **Completion state:** COMPLETE_STATIC

## 0374 — `crates/horizon-client-render/src/gfx.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `44fd07903050220730a8476fb9cefe9409e78507`
3. **Size:** 705292 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Implements the WGPU renderer from adapter/device selection through surface lifecycle, texture/sprite upload, pipeline creation, frame culling, terrain/entity/HUD draws, post-processing, HDR, shader compatibility and readback.
6. **Dependencies / cross-references:** wgpu backends/devices/surfaces, Naga WGSL compilation, shader files, chunk meshes, texture atlas/mipmaps, GPU arenas, visibility/culling, platform window lifecycle and advanced shader-pack integrations.
7. **Implementation / logic:** Selects/falls back between GPU backends, manages surface acquire/present and suspend/resume, builds pipelines and texture arrays, prepares uploads/mip chains, culls and submits draws, recovers from surface/device failures and supports extensive optional shader/HDR/pack features.
8. **Findings:** The renderer is highly capable but far beyond a minimal first port. Backend-specific feature probing/fallback, Android Vulkan cache, surface recreation, adapter limits, upload splitting and low-memory policies are valuable. Advanced features (HDR, shader packs, Iris/OptiFine compatibility, ray queries, mirrors, pack post effects) add large scope. Embedded tests were inspected but not run. Must validate shader/resource parsing and GPU allocations against hostile inputs; per-image caps alone do not bound aggregate memory.
9. **RustChunk relevance:** GPU device, surface, upload and basic terrain/HUD pass are essential to Android; advanced compatibility systems should be deferred.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Platform-specific, Version-specific, Reference, License-review-required; **Reason:** Architect a small Android-first renderer using verified patterns, not a wholesale port of this 26.3 renderer.
11. **Target-version implications:** Shaders, render types, texture assets, pipeline layouts and wgpu API/features are upstream-specific. 1.20.1 geometry, atlas rules and GUI behavior require a frozen target corpus; Adreno-specific workarounds require device measurements.
12. **Follow-up checks:** Start with Android Vulkan/GLES capability matrix, surface pause/resume/recreate, memory/texture layer limits, shader Naga validation, terrain opaque/cutout/translucent, depth and HUD; then measure. Test device-loss/recovery, queue ordering, resource-pack decompression, aggregate decode memory, malformed meshes and shader fallbacks.
13. **RustChunk implementation mapping:** Renderer pillar: staged minimal backend + surface lifecycle + basic shader/pipeline + bounded texture atlas + terrain mesh upload/draw + HUD; optional passes added only after the Vanilla 1.20.1 baseline.
14. **Evidence required before adoption:** 1.20.1 resource corpus, shader validation suite, GPU device matrix across Android Adreno/Mali, surface lifecycle/device-loss tests, memory/frame-time profiling and full license/provenance audit.
15. **Completion state:** COMPLETE_STATIC

## 0375 — `crates/horizon-client-render/src/gfx/arena.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `9105b196835ca06478ebbf5a2bf66f4d25f78433`
3. **Size:** 79863 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the pinned recursive tree.
5. **Purpose:** Manages GPU buffer pages and suballocations for renderer geometry, including reserve/write/free/reuse and page reclamation/compaction.
6. **Dependencies / cross-references:** wgpu Buffer/device queue, vertex/index data ranges, renderer resident sections, allocation handles and upload batching.
7. **Implementation / logic:** Suballocates ranges from pages, tracks live/free spans, coalesces released ranges, writes through staging/queue paths and may move/compact data to reclaim fragmentation.
8. **Findings:** Arena allocation can reduce GPU buffer churn but is concurrency-sensitive: a freed/reused span must not be overwritten while an earlier GPU submission still references it. Alignment, page limits, overflow and defragmentation synchronization are key risks.
9. **RustChunk relevance:** Useful for managing many chunk meshes with constrained Android GPU memory, but can follow a simpler per-buffer baseline.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Platform-specific, Reference; **Reason:** Adopt a simpler arena only after validating retirement and synchronization semantics on chosen wgpu backend.
11. **Target-version implications:** wgpu usage flags, mapping and queue-write behavior vary by backend; no Minecraft version dependency.
12. **Follow-up checks:** Stress fragmentation/coalescing, wrap/overflow, page exhaustion, concurrent upload/free, in-flight retirement, device loss and compaction while meshes are visible.
13. **RustChunk implementation mapping:** Renderer-owned GPU allocation service with explicit submission-fence/retirement tracking and bounded page budgets.
14. **Evidence required before adoption:** Allocator property tests, wgpu validation-layer integration, long-running churn tests and Android GPU memory measurements.
15. **Completion state:** COMPLETE_STATIC

## 0376 — `crates/horizon-client-render/src/gfx/binding_cache.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `9cf23efc17475dcd81472d7d77a02d60116b4143`
3. **Size:** 1207 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Defines a cache for GPU bind groups whose validity depends on referenced resource identity and exact buffer binding ranges.
6. **Dependencies / cross-references:** wgpu bind groups and buffer bindings; renderer-owned GPU buffers, bind-group layouts and repeated draw-resource setup.
7. **Implementation / logic:** Builds a compact binding key from resource identity and relevant offset/size range; an unchanged key reuses the bind group, while changed resources or ranges require a new binding.
8. **Findings:** Resource identity alone is insufficient when the same buffer is viewed through different slices. Keying the exact range prevents stale reuse for a semantically different binding.
9. **RustChunk relevance:** Useful renderer infrastructure to reduce repeated bind-group creation, but should be measured after the basic renderer works.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Platform-specific, Reference; **Reason:** Preserve explicit resource-and-range identity, but fit the key to RustChunk resource ownership.
11. **Target-version implications:** wgpu resource handles and binding rules are not Minecraft-version data. Rebuild actual layouts/ranges for the 1.20.1 mesh pipeline.
12. **Follow-up checks:** Test same buffer with different offsets/sizes, replacement buffer with same dimensions, texture/view replacement, layout changes and invalidation after device recreation.
13. **RustChunk implementation mapping:** Renderer binding cache keyed by stable resource generation plus binding range and layout identity.
14. **Evidence required before adoption:** Source-level cache logic and embedded tests were inspected; tests were not executed. Verify invalidation with actual wgpu validation and resource reload.
15. **Completion state:** COMPLETE_STATIC

## 0377 — `crates/horizon-client-render/src/gfx/boot.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `e9a794bc88d9aa557bf77304baffb3f06d42c288`
3. **Size:** 16834 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Runs a minimal boot/title renderer early, then shares or transfers the opened graphics device and queue to the main world renderer.
6. **Dependencies / cross-references:** winit window/surface lifecycle, wgpu instance/adapter/device/queue, boot assets/pipelines, main Renderer construction and surface resize/suspend/resume.
7. **Implementation / logic:** Creates a reduced startup renderer, acquires the backend before the full world renderer is ready, draws boot/loading UI and hands the GPU context into the next renderer while handling window/surface lifecycle.
8. **Findings:** Early startup can avoid reopening the device. Handoff must preserve device ownership, queue ordering and surface validity; Android surface lifetime can end independently of the process.
9. **RustChunk relevance:** Potentially useful after first playable boot; initial milestone can use one renderer and defer specialized title rendering.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Platform-specific, Reference; **Reason:** Retain staged startup only if measured launch latency justifies it; do not port title artwork wholesale.
11. **Target-version implications:** Boot artwork/UI and startup state are Horizon-specific. Android surface create/destroy and pause/resume must match the selected Android integration and target client.
12. **Follow-up checks:** Exercise cold start, surface loss during boot, rotation/resize, zero-sized surface, activity pause/resume, renderer failure and queue ordering across handoff.
13. **RustChunk implementation mapping:** Optional staged-startup subsystem; baseline should establish one device/surface owner and a clear lifecycle state machine.
14. **Evidence required before adoption:** Static source inspection only. No Android window, boot screen, surface recreation or GPU handoff was executed.
15. **Completion state:** COMPLETE_STATIC

## 0378 — `crates/horizon-client-render/src/gfx/compositor.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `e3b929d48f08001b292ab048f0e42ce1eef403ac`
3. **Size:** 8218 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Composites offscreen frames into the window surface, including a multi-view/split-screen style path.
6. **Dependencies / cross-references:** wgpu render textures and surface textures, fullscreen copy/blit pipeline, surface format/usage capabilities, view rectangles and present mode.
7. **Implementation / logic:** Copies rendered images into the surface with placement/clipping and presentation configuration; implementation checks a specific Bgra8Unorm path and requires compatible copy-destination usage.
8. **Findings:** Strict surface-format requirements are a portability limitation: another advertised format or missing COPY_DST needs conversion/fallback. Do not assume this surface capability on Android.
9. **RustChunk relevance:** Not needed for first single-player Vanilla frame; multi-view composition is optional.
10. **Decision:** **Primary:** Defer; **Qualifiers:** Platform-specific, Optional, Reference; **Reason:** Keep the general composition concept for later; do not depend on this exact format.
11. **Target-version implications:** Split-screen/multi-view is not a Vanilla 1.20.1 requirement. Rebuild surface format/usage handling from runtime Android capabilities.
12. **Follow-up checks:** Test every advertised surface format/usages, non-BGRA surfaces, resize, clipping edges, suspended surfaces and fallback path.
13. **RustChunk implementation mapping:** Possible later offscreen compositor with explicit conversion selected from actual surface capabilities.
14. **Evidence required before adoption:** Embedded guards/tests were inspected as code only; no renderer or surface test was run.
15. **Completion state:** COMPLETE_STATIC

## 0379 — `crates/horizon-client-render/src/gfx/cull.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `d23f756605d73dd6d53179d2e5f96f7d9a0e6b82`
3. **Size:** 32773 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Implements GPU-assisted occlusion culling, including query/readback feedback and backend-dependent paths that skip terrain draws hidden behind occluders.
6. **Dependencies / cross-references:** wgpu render/compute pipelines, depth targets, indirect draw buffers, adapter features, asynchronous readback buffers and frame submission.
7. **Implementation / logic:** Builds occlusion evidence from depth/visibility passes, reads delayed results through a bounded ring rather than blocking every frame, and selects early or shader-side strategies according to backend support; includes vendor workarounds and disable/fallback policy.
8. **Findings:** Delayed visibility is safe only while camera, occluder and bounds evidence remain valid; stale results can incorrectly hide geometry. The path requires optional GPU features and device-specific exceptions.
9. **RustChunk relevance:** High-scope optimization. A basic CPU frustum/section culler should come first; GPU occlusion only after profiling proves CPU culling is limiting.
10. **Decision:** **Primary:** Defer; **Qualifiers:** Platform-specific, Optional, Performance-sensitive, Reference; **Reason:** Do not adopt vendor-specific GPU culling in first port.
11. **Target-version implications:** Backend workarounds and thresholds target Starling 26.3 and selected hardware; 1.20.1 geometry/draw grouping needs its own correctness baseline.
12. **Follow-up checks:** Test delayed results after teleport, chunk unload/reload, occluder edits, dimension switch, device loss, render-distance changes and unsupported indirect features; compare against CPU oracle.
13. **RustChunk implementation mapping:** Optional culling over deterministic CPU-visible sections, with generation-tagged results and per-backend gates.
14. **Evidence required before adoption:** Only static inspection of implementation and embedded tests/benchmarks. No GPU query, benchmark or test was run.
15. **Completion state:** COMPLETE_STATIC

## 0380 — `crates/horizon-client-render/src/gfx/flat.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `65368c2d859bd26c1c28f21c41b178e493a4d57a`
3. **Size:** 67859 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Uses compute work to flatten per-section geometry/draw information into compact index/draw lists, reducing CPU submission overhead on selected devices.
6. **Dependencies / cross-references:** GPU compute/storage buffers, section mesh arenas/pages, page-grouped draws, indirect draw support, visibility lists, adapter limits and vendor policy.
7. **Implementation / logic:** Maintains per-page block/face tables and origin data, creates compact draw indices via a flattening stage, then emits runs grouped by backing page. Includes platform-specific paths/thresholds and storage growth/reuse logic.
8. **Findings:** Flattening reduces CPU draw overhead but creates a second representation of live geometry. Table arithmetic, storage-binding limits, page reuse and in-flight compute/draw lifetime must be bounded; vendor thresholds are not portable facts.
9. **RustChunk relevance:** Potential later optimization. Start with a simpler correctness-first section list and profile before adding GPU flattening.
10. **Decision:** **Primary:** Defer; **Qualifiers:** Platform-specific, Performance-sensitive, Reference; **Reason:** Reconsider only after a correct 1.20.1 baseline and profiling evidence.
11. **Target-version implications:** GPU features/storage limits and driver workarounds depend on target Android GPU; source thresholds cannot be assumed for Galaxy A22.
12. **Follow-up checks:** Validate storage sizes and multiplication, page/group limits, freed/reused slot while GPU work is pending, reload, device loss and equivalence with CPU draw-list oracle.
13. **RustChunk implementation mapping:** Optional optimization over immutable, generation-tagged mesh/page model; retain CPU fallback and hard allocation budgets.
14. **Evidence required before adoption:** Embedded tests/benchmarks were read; none were run. No device-specific performance evidence exists for the target phone.
15. **Completion state:** COMPLETE_STATIC

## 0381 — `crates/horizon-client-render/src/gfx/frame_policy.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `f519900ed17d68c88866c2d48da95f6072a4b35e`
3. **Size:** 2836 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Chooses frame/output formats for SDR versus higher-precision/HDR rendering, including overlay and presentation expectations.
6. **Dependencies / cross-references:** Graphics settings, adapter format features, surface format, frame/output pipeline and overlay passes.
7. **Implementation / logic:** Resolves requested display mode against available capabilities and chooses frame/overlay formats so later passes know whether the world is rendered to a wide/linear target or normal SDR.
8. **Findings:** Centralized output-format policy prevents world, screenshot, overlay and presentation passes from disagreeing about precision or conversion.
9. **RustChunk relevance:** HDR is not required to reach the first Vanilla playable milestone.
10. **Decision:** **Primary:** Defer; **Qualifiers:** Optional, Platform-specific, Reference; **Reason:** Implement one simple SDR format path first, retaining a narrow extension boundary.
11. **Target-version implications:** Starling HDR/shader-pack formats are not Vanilla 1.20.1 behavior; baseline must match target SDR color/depth conventions.
12. **Follow-up checks:** Test unsupported wide formats, sRGB views, overlay transitions, screenshots, surface reconfiguration and display changes in flight.
13. **RustChunk implementation mapping:** Explicit FrameFormat/OutputPolicy boundary with SDR as the only initial mode.
14. **Evidence required before adoption:** Static source review only; no format-capability or rendered-color tests were executed.
15. **Completion state:** COMPLETE_STATIC

## 0382 — `crates/horizon-client-render/src/gfx/frustum.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `1fe649c045ef8174eed36bfafc0d4e397afa7708`
3. **Size:** 11475 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Provides frustum plane extraction, point/box tests and joined camera/world-view frusta for section, shadow and visibility passes.
6. **Dependencies / cross-references:** View/projection matrices, camera transforms, section/world bounds, shadow-camera logic and render-view configuration.
7. **Implementation / logic:** Extracts planes from clip transforms, normalizes them, tests AABBs and combines visibility constraints across views; helpers also support shadow reach and jitter coverage.
8. **Findings:** Basic camera frustum/AABB testing is reusable. Multi-view unions, shader-pack shadow reach and TAA expansion are optional. Normalization/inversion need explicit treatment of degenerate inputs.
9. **RustChunk relevance:** Core frustum culling is relevant; shadow/extra-view extensions are later work.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Platform-independent, Version-specific, Reference; **Reason:** Keep math primitives, rebuild camera and world-bound semantics for 1.20.1.
11. **Target-version implications:** Projection conventions, reversed-Z, camera rules and world height/border must match target client; do not copy 26.3 shadow assumptions.
12. **Follow-up checks:** Test known inside/outside/intersecting boxes, near/far planes, large coordinates, invalid matrices, camera rotations and jitter margins.
13. **RustChunk implementation mapping:** Small math module with documented matrix convention, finite-value checks and reference tests.
14. **Evidence required before adoption:** Embedded tests were inspected only; no math test suite was executed.
15. **Completion state:** COMPLETE_STATIC

## 0383 — `crates/horizon-client-render/src/gfx/in_flight.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `38a560088ce5fded1b5d99b416646a70bc39f63b`
3. **Size:** 5504 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Tracks GPU submissions with outstanding readback work and bounds in-flight offscreen frames before CPU waits/polls.
6. **Dependencies / cross-references:** wgpu submission indices, mapped buffers, readback queues, device polling, screenshot/copy formats and frame scheduler.
7. **Implementation / logic:** Associates readbacks with submissions, caps outstanding offscreen frames at two and polls/waits with a timeout before admitting more work; readback helpers constrain copy formats.
8. **Findings:** Bounding in-flight submissions helps mobile memory and latency. The inspected wait path ignores timeout outcome, so a configured bound is not proof of successful GPU completion.
9. **RustChunk relevance:** Useful synchronization/memory principle; screenshots can follow basic rendering. Main loop should remain bounded and nonblocking.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Platform-specific, Reference; **Reason:** Keep bounded work and explicit completion states; redesign timeout/error handling.
11. **Target-version implications:** wgpu completion and texture-copy constraints depend on backend; readback must match the chosen renderer API.
12. **Follow-up checks:** Force GPU stall, timeout, device loss and map failure; verify no early resource reuse/free and explicit error rather than false completion.
13. **RustChunk implementation mapping:** Submission tracker with maximum outstanding count and Completed/TimedOut/DeviceLost states.
14. **Evidence required before adoption:** Source and helper tests inspected statically; no GPU waits or screenshot readback were executed.
15. **Completion state:** COMPLETE_STATIC

## 0384 — `crates/horizon-client-render/src/gfx/output.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `d66c45b731f3c79275e57aa631e389469c9f4f8c`
3. **Size:** 32761 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Models display output capabilities and resolves HDR/SDR mode, luminance and wide-frame support from settings and platform reports.
6. **Dependencies / cross-references:** Graphics settings, surface capabilities, platform display reports, adapter texture formats, shader-pack requirements and output policy.
7. **Implementation / logic:** Combines requested HDR mode with reported display parameters, tracks auto/forced/unsupported states and selects frame formats for precision/output.
8. **Findings:** Separating requested from effective capability avoids claiming unsupported features are active. Luminance reports can be guessed or stale and need provenance.
9. **RustChunk relevance:** Optional display feature, not needed for Vanilla SDR baseline.
10. **Decision:** **Primary:** Defer; **Qualifiers:** Optional, Platform-specific, Reference; **Reason:** Do not implement HDR/calibration in first milestone; retain a capability boundary.
11. **Target-version implications:** HDR metadata, scRGB/HDR10 and monitor APIs are platform-specific, not Vanilla 1.20.1 gameplay behavior.
12. **Follow-up checks:** Test unknown/guessed display data, unsupported wide textures, hotplug, surface changes, user override and failed HDR transition; keep SDR fallback deterministic.
13. **RustChunk implementation mapping:** Optional DisplayOutput service distinguishing requested, supported, effective and failed modes; SDR fixed initially.
14. **Evidence required before adoption:** Embedded output tests were read as source only. No display APIs or HDR output were exercised.
15. **Completion state:** COMPLETE_STATIC

## 0385 — `crates/horizon-client-render/src/gfx/output_apply.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `5b9ada05594556aad54d1214b9913e176d4e5b6f`
3. **Size:** 38018 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Applies output changes to an active surface/renderer, coordinating encoding changes, surface reconfiguration, fallback and recovery.
6. **Dependencies / cross-references:** Output effective state, wgpu surface configuration, device/queue, marker files, frame-generation shutdown and platform display events.
7. **Implementation / logic:** Compares desired/applied output keys, avoids redundant reconfiguration, caches rejected encodings, delays Auto decisions and preserves previous applied state when new configuration fails; falls back to SDR and resets rejection state when the surface changes.
8. **Findings:** Display reconfiguration should be transactional: do not replace known-working state until configuration succeeds. Delayed retries and crash markers mitigate drivers but add branches unnecessary for baseline.
9. **RustChunk relevance:** Defer with HDR; transactional-update/fallback pattern may later apply to simpler surface changes.
10. **Decision:** Driver fingerprints, HDR marker and output state are Starling-specific; Android modes must come from RustChunk backend.
11. **Target-version implications:** Inject configure errors, device loss, display changes, unsupported encodings, pending crash marker and overlapping requests; verify no mismatched format/pipeline use.
12. **Follow-up checks:** Prepare candidate configuration, validate/configure, commit on success, otherwise retain prior state or explicit SDR fallback.
13. **RustChunk implementation mapping:** Static source logic and embedded cases only; no surface/device transition was run.
14. **Evidence required before adoption:** High
15. **Completion state:** COMPLETE_STATIC

## 0386 — `crates/horizon-client-render/src/gfx/readback.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `48b48c3e3fd794a5501e390c078e3f3f4476598d`
3. **Size:** 19102 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Provides screenshot/readback targets where the surface cannot be copied from, and blits offscreen frames to the swapchain with conversion.
6. **Dependencies / cross-references:** wgpu render targets/usages, TextureBlitter, screenshot/copy_frame, surface capabilities, wide-frame formats and encoder ordering.
7. **Implementation / logic:** Creates a reusable offscreen frame when surface COPY_SRC constraints require it, can finish wide frames into an 8-bit surface-compatible target, then blits/copies the result.
8. **Findings:** Offscreen indirection solves missing COPY_SRC but costs render-target memory/bandwidth; row alignment and conversion must match exact surface formats. Some source tests are daily/ignored.
9. **RustChunk relevance:** Useful later for screenshot support and incompatible surfaces; not first-playable requirement.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Platform-specific, Optional, Reference; **Reason:** Keep only capability-driven fallback if required; omit HDR-specific passes initially.
11. **Target-version implications:** Vanilla 1.20.1 screenshot behavior and target texture format/alignment need independent verification; Starling wide-frame paths are optional.
12. **Follow-up checks:** Test surfaces with/without COPY_SRC, format mismatch, sRGB, 16-bit conversion, odd row widths, resize and bounded capture memory.
13. **RustChunk implementation mapping:** Optional screenshot service: direct copy if supported, otherwise bounded offscreen fallback.
14. **Evidence required before adoption:** Embedded GPU tests were inspected but not run; no screenshot/readback was produced.
15. **Completion state:** COMPLETE_STATIC

## 0387 — `crates/horizon-client-render/src/gfx/resident.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `91e78f980b95824647c900f0aae8f3ce88963f03`
3. **Size:** 40720 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Stores resident sections in dense slots grouped by chunk column, tracks bounds/marks and produces distance-sorted visible lists.
6. **Dependencies / cross-references:** SectionKey, chunk/section coordinates, frustum predicates, render distance, resident GPU section data and visibility callbacks.
7. **Implementation / logic:** Maintains key-to-slot plus dense values/bounds/mark arrays and per-column lists; column bounds reject groups before section tests. Removal uses swap_remove and repairs moved-slot references; visible results sort by distance and key.
8. **Findings:** Dense slots/column culling reduce hash work and deterministic tie-breaking avoids storage-order dependence. Every removal must repair references; coordinate arithmetic and slot counts need explicit bounds.
9. **RustChunk relevance:** Strong architecture candidate for basic world rendering after target section-key/height model stabilizes.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Platform-independent, Version-specific, Reference; **Reason:** Preserve dense storage and column culling; use 1.20.1 dimension height and coordinate semantics.
11. **Target-version implications:** Starling MIN_Y/dimension height and section layout are newer-version state; never import them into 1.20.1.
12. **Follow-up checks:** Property-test insert/replace/remove/remove-columns/clear, moved slots, negative coordinates, dimension-height changes, extreme-coordinate overflow and equivalence to slow reference.
13. **RustChunk implementation mapping:** Resident section store with stable IDs/generations, dense slots and per-column bounds; keys derive from target dimension metadata.
14. **Evidence required before adoption:** Model-based/reference-equivalence tests are embedded and were read, not executed; benchmarks not run.
15. **Completion state:** COMPLETE_STATIC

## 0388 — `crates/horizon-client-render/src/gfx/reuse.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `dc606d668bfd97e7e5e71dd64a51aaa981d52a1c`
3. **Size:** 9651 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Caches shader modules, bind-group layouts, pipeline layouts and render pipelines across renderer rebuilds on one GPU device.
6. **Dependencies / cross-references:** wgpu descriptors/device objects, renderer generations, mutex maps, shader compilation and error scopes.
7. **Implementation / logic:** Uses descriptor Debug text as keys; marks generation use; finishing a build drops objects not requested in that generation. Optional pipeline creation captures validation/internal errors and caches rejected creation as None.
8. **Findings:** Generations bound retained objects, but Debug output is a fragile implicit key, and concurrent misses can both construct the same object because creation occurs outside the lock.
9. **RustChunk relevance:** Useful after basic renderer to reduce reload/startup time.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Platform-specific, Reference; **Reason:** Use normalized descriptor keys and a defined concurrency policy instead of Debug text.
11. **Target-version implications:** Shader source, entrypoints and layouts must be built for target 1.20.1; only cache mechanics transfer.
12. **Follow-up checks:** Verify key completeness across constants/entrypoints/formats, concurrent misses, generation wrap, failed pipeline caching, device recreation and eviction.
13. **RustChunk implementation mapping:** Renderer cache keyed by normalized descriptor structs plus device generation, with single-flight creation or documented duplicate-miss behavior.
14. **Evidence required before adoption:** Embedded tests cover cache reuse and rejected pipeline creation; source inspected only, tests not run.
15. **Completion state:** COMPLETE_STATIC

## 0389 — `crates/horizon-client-render/src/gfx/solid_paths.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `1ab9ee737e02a10b9a05c31be4ba63a4ca94d745`
3. **Size:** 7871 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Builds alternative solid/cutout terrain pipelines when frame mesh instances satisfy strict shader-state conditions.
6. **Dependencies / cross-references:** Terrain WGSL, section/flat vertex layouts, shader constants, material passes, texture filtering and GPU support.
7. **Implementation / logic:** Creates conventional/settled and static-cutout variants; selects per frame only when instances are unfaded and filtering permits; falls back to usual pipelines when special creation is unavailable.
8. **Findings:** Fast paths must prove identical pixels for each accepted state. This path relies on specific shader payload/UV/fade conventions and measured Adreno behavior; wrong eligibility can corrupt visuals.
9. **RustChunk relevance:** Optional optimization; not required for initial Vanilla rendering.
10. **Decision:** **Primary:** Defer; **Qualifiers:** Platform-specific, Performance-sensitive, Reference, License-review-required; **Reason:** Do not port until baseline correctness and device profiling show benefit.
11. **Target-version implications:** Third-party adaptation/license notices and Starling shader contracts require provenance review; target material rules differ.
12. **Follow-up checks:** Compare specialized vs baseline pixels across fades, cutouts, atlas filtering, flat/section geometry, reload and unsupported pipelines.
13. **RustChunk implementation mapping:** Later optimization behind conservative predicate with fallback to canonical 1.20.1 terrain pipelines.
14. **Evidence required before adoption:** Source and embedded tests were inspected; no GPU pixel comparison or performance run occurred.
15. **Completion state:** COMPLETE_STATIC

## 0390 — `crates/horizon-client-render/src/gfx/submit.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `fce6c300752cbdf9bf4bf6c57e8749d82116cbcd`
3. **Size:** 9339 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Moves command-encoder finish, queue submit and optional present onto a dedicated thread while preserving order with later queue operations.
6. **Dependencies / cross-references:** wgpu CommandEncoder/Queue/SubmissionIndex, job channel, atomics/mutex, readback callbacks and surface textures.
7. **Implementation / logic:** Queues one frame job; subsequent queue dereferences/writes wait for prior submission/presentation; records wait time, falls back inline if thread creation/send fails and joins on drop.
8. **Findings:** Ordering is serialized, but worker panic makes the receiver panic. Source notes Linux benefit and major Metal regression; this is not a universal optimization.
9. **RustChunk relevance:** Not needed for first game loop. Start with one owned queue and add worker only after repeatable device measurements.
10. **Decision:** Android Vulkan/GLES performance must be measured independently; Linux/macOS timing does not predict Galaxy A22.
11. **Target-version implications:** Test worker startup failure/panic/disconnect, writes after deferred submission, present ordering, callback order and shutdown while pending.
12. **Follow-up checks:** Single-threaded baseline queue; optional worker layer with explicit health/error propagation and bounded pending jobs.
13. **RustChunk implementation mapping:** Embedded GPU queue-ordering test was inspected but not executed.
14. **Evidence required before adoption:** High
15. **Completion state:** COMPLETE_STATIC

## 0391 — `crates/horizon-client-render/src/gfx/surface_setup.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `d3eed158650d1c2fe1695001f296e301c1bdb43a`
3. **Size:** 13181 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Selects an adapter that can present and configures a surface using supported formats, usages and present modes.
6. **Dependencies / cross-references:** wgpu Adapter/SurfaceCapabilities/DeviceDescriptor, window size, output policy, device-lost callback and backend opening sequence.
7. **Implementation / logic:** Rejects adapters without compatible formats, ranks presentation-capable adapters, requests feature sets and configures surface; distinguishes cannot-present from general failure and can retry without experimental ray queries.
8. **Findings:** Adapter selection does not prove surface configuration succeeds. Requesting every reported limit/feature may be too aggressive on a constrained phone; request only baseline needs and add optional features incrementally.
9. **RustChunk relevance:** Surface/device bootstrap is essential, but the complete desktop ranking and optional feature set are not.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Platform-specific, Reference; **Reason:** Rebuild minimal Android-first adapter/device/surface setup with capability negotiation and fallback.
11. **Target-version implications:** Backend ranking, ray tracing, OIT, GPU culling and shader-pack capabilities are Starling extras; implement only target renderer features.
12. **Follow-up checks:** Test no present support/format, zero-size surface, configure failure, missing features, low limits, resize/suspend/resume and device loss.
13. **RustChunk implementation mapping:** Android bootstrap: select backend, request minimum device features/limits, choose compatible surface format, configure and fall back between Vulkan/GLES where supported.
14. **Evidence required before adoption:** Static adapter-selection tests inspected; no adapter/device/window was opened.
15. **Completion state:** COMPLETE_STATIC

## 0392 — `crates/horizon-client-render/src/gfx/terrain_model.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `72695de8eda098827529535c4140f3c7982321ea`
3. **Size:** 2940 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Creates native-model terrain pipelines for solid, cutout and mipmapped-cutout rendering, using specialized vertex payload and shader constants.
6. **Dependencies / cross-references:** wgpu pipeline descriptors, common terrain Vertex ABI, native-model shader entrypoints, frame color format and sprite constants.
7. **Implementation / logic:** Builds three variants by changing alpha-cutoff and HDR-light constants; material-specific vertex interpretation reuses fields of the standard vertex record for additional model data.
8. **Findings:** Compact payload reuse saves a new vertex layout but creates a hidden ABI contract between CPU mesh writer and shader; packing must match exactly.
9. **RustChunk relevance:** Native-model pipeline is Starling-specific and optional; build Vanilla cube/model rendering separately first.
10. **Decision:** Model formats, alpha cutoff, shader constants, sprite behavior and vertex payload are version-specific; reconstruct from 1.20.1 model pipeline.
11. **Target-version implications:** Validate CPU/GPU vertex packing, alpha thresholds, mipmapped cutouts, color space, malformed model data and pipeline failure.
12. **Follow-up checks:** Future material pipeline family from explicit 1.20.1 descriptors; avoid overloading vertex fields without documented ABI.
13. **RustChunk implementation mapping:** Source read through EOF; no shader compilation or GPU pipeline creation occurred.
14. **Evidence required before adoption:** High
15. **Completion state:** COMPLETE_STATIC

## 0393 — `crates/horizon-client-render/src/gfx/terrain_source.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `d61979c588320162fdcc21bb679dddddc9882075`
3. **Size:** 5616 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Transforms shared terrain WGSL into a GLES-compatible shader by lowering constructs unsupported by the legacy GLES path.
6. **Dependencies / cross-references:** Included terrain.wgsl and terrain_gles.wgsl.inc, shader parser/validator, emissive lookup data and backend selection.
7. **Implementation / logic:** Vulkan borrows original WGSL unchanged; GLES rewrites nested uniform arrays to flat indexing, lowers an emissive lookup loop into texture access and replaces a source section from an include.
8. **Findings:** Backend source lowering can preserve a canonical shader, but string rewriting depends on exact names/braces and can panic if upstream source structure changes.
9. **RustChunk relevance:** Potentially useful only if RustChunk adopts GLES fallback; it should not define primary shader architecture.
10. **Decision:** Terrain shader declarations/emissive registry/include are Starling 26.3-specific; third-party adaptation notices require provenance review.
11. **Target-version implications:** Validate both variants with Naga; test CRLF/LF, changed function signatures, braces, entrypoints, binding collisions and real GLES visual parity.
12. **Follow-up checks:** Canonical RustChunk WGSL plus explicit validated transform/generation steps; isolate GLES compatibility from Vulkan baseline.
13. **RustChunk implementation mapping:** Embedded Naga validation tests were inspected but not run; no shader compiled on Vulkan/GLES.
14. **Evidence required before adoption:** High
15. **Completion state:** COMPLETE_STATIC

## 0394 — `crates/horizon-client-render/src/gfx/upload.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `66a79065f8a4d6a03621daeeb98c92e62790cc2e`
3. **Size:** 15670 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Uploads per-frame buffer and RGBA8 texture data through a reused wgpu staging belt rather than fresh allocations per queue write.
6. **Dependencies / cross-references:** wgpu StagingBelt, CommandEncoder, target buffers/textures, copy alignment and submission completion/recall.
7. **Implementation / logic:** Allocates aligned mapped staging slices, pads texture rows, records copies in encoder order, rounds oversized writes to power-of-two capacity and recalls buffers after submission.
8. **Findings:** Staging reuse can eliminate allocation spikes, but oversized buffers remain at high-water capacity and need trim/budget policy. Texture row arithmetic and casts need checked bounds.
9. **RustChunk relevance:** Strong reusable upload primitive for chunk meshes/textures after minimal renderer works.
10. **Decision:** Texture formats, mip layout and sprite atlas must be rebuilt for Vanilla 1.20.1; wgpu API/backend must match selected dependency.
11. **Target-version implications:** Test row padding/odd widths, zero dimensions, overflow, buffer alignment, overlapping write order, growing writes and retained-memory high-water.
12. **Follow-up checks:** Bounded renderer upload queue/staging belt with configurable chunk size and high-water memory budget.
13. **RustChunk implementation mapping:** Embedded GPU readback/reuse tests were inspected only; not run.
14. **Evidence required before adoption:** High
15. **Completion state:** COMPLETE_STATIC

## 0395 — `crates/horizon-client-render/src/gfx/view.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `a62b1b9092ee13b79ef365ceca92d90254841a78`
3. **Size:** 6060 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Defines frame camera view/projection and a bounded view set, including camera-relative projection and mirror-matrix helpers.
6. **Dependencies / cross-references:** Camera yaw/pitch, projection parameters, pose transforms, glam matrices, frustum/culling and optional mirror view.
7. **Implementation / logic:** Builds single screen view using game camera and reversed-Z projection; ViewSet tracks primary/culling views and helpers derive projection center and horizontal mirror transforms.
8. **Findings:** Single-view separation is clean and can preserve legacy camera math. Projection inversion rejects non-normal determinant; callers still need finite/range checks for inputs.
9. **RustChunk relevance:** Single camera abstraction applies to any renderer; VR/mirror support is optional.
10. **Decision:** Camera FOV, pose/bobbing, projection depth convention and far distance must match 1.20.1; extra views are not required.
11. **Target-version implications:** Compare new/legacy matrices, test pitch/FOV/aspect bounds, zero viewport, far-plane, mirror transform and singular matrices.
12. **Follow-up checks:** RustChunk CameraState and ViewProjection shared by render/culling/selection; extend only when feature needs multi-view.
13. **RustChunk implementation mapping:** Embedded math-equivalence tests were read but not executed.
14. **Evidence required before adoption:** High
15. **Completion state:** COMPLETE_STATIC

## 0396 — `crates/horizon-client-render/src/gfx/view_sections.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `53c67deb237a40a892911e08de973d2d2b6d5a62`
3. **Size:** 12640 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Collects resident terrain sections for each optional native world view and schedules their solid/translucent draws.
6. **Dependencies / cross-references:** Resident section store, per-view frusta/cameras, native-render hook, culling state, translucent sorter, flat draw lists and GPU encoder.
7. **Implementation / logic:** Requests/orders mod-created views, computes each view frustum, walks resident columns again, adjusts origins to frame camera, sorts unseen translucent sections and appends staged draw ranges.
8. **Findings:** It avoids reusing the main camera's occlusion graph for portal/mirror views, but each extra view adds another visibility walk, sorting and draw budget.
9. **RustChunk relevance:** Optional mod/portal feature, not required for first Vanilla renderer.
10. **Decision:** Hook APIs, MAX_WORLD_VIEWS, clipping and native draw ordering are Horizon-specific, not Vanilla behavior.
11. **Target-version implications:** Test view count, stale/reused IDs, parent order, camera outside frame world, clip plane, dimension mismatch, translucent sort and view removal.
12. **Follow-up checks:** Later bounded multi-view scheduler over stable single-view visibility service.
13. **RustChunk implementation mapping:** Embedded view/section tests were inspected; not executed.
14. **Evidence required before adoption:** High
15. **Completion state:** COMPLETE_STATIC

## 0397 — `crates/horizon-client-render/src/gfx/world_primitives.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `cb41fd441bb8c480b17bccc7638adfb2d9f5b948`
3. **Size:** 38458 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Buffers and draws mod-supplied world lines, quads, beams and text at defined render-level stages, with depth-tested and through-wall variants.
6. **Dependencies / cross-references:** Native mod batches, terrain vertex/atlas format, world shader/light constants, wgpu vertex/index buffers, staging upload, reversed depth and stage order.
7. **Implementation / logic:** Clamps stage-end counts monotonically to actual batch counts, packs quads/line instances into reusable high-water CPU/GPU buffers, refreshes atlas binding only when view changes and draws staged depth-tested/through-wall primitives and mod pipeline runs.
8. **Findings:** Clamping stage ranges and dropping partial quads are defensive patterns. Mod batch sizes still need caps; high-water buffers retain memory and through-wall primitives intentionally bypass depth visibility.
9. **RustChunk relevance:** Not part of Vanilla requirement; future mod/debug drawing layer only.
10. **Decision:** Native callbacks, stage identifiers, atlas glyphs and shader ABI are Horizon-specific. Only generic batch validation can transfer.
11. **Target-version implications:** Fuzz stage_ends, counts/overflow, partial quads, empty batch, atlas replacement, buffer growth, depth ordering, zero viewport and untrusted mod limits.
12. **Follow-up checks:** Optional bounded debug/overlay primitive renderer isolated from Vanilla terrain pipeline.
13. **RustChunk implementation mapping:** Embedded stage/range, reuse, atlas replacement and depth tests were inspected, not run.
14. **Evidence required before adoption:** High
15. **Completion state:** COMPLETE_STATIC

## 0398 — `crates/horizon-client-render/src/gfx/world_views.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `0c04a9b033bff4943d0d126388f81922d3069901`
3. **Size:** 22404 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Renders mod-defined world cameras into retained offscreen color/depth targets, supporting nested views, mirrors, clip planes and per-view terrain/entity passes.
6. **Dependencies / cross-references:** Native WorldView API, frame camera/projection, section visibility, renderer globals, entity/block-entity pipelines, offscreen targets and wgpu encoder.
7. **Implementation / logic:** Builds camera-relative matrices, converts clip plane into reversed-Z near-plane transform, flips winding for mirrors, retains targets by view ID and draws each view's sky/solid/entity/translucent content before reporting result to mod hook.
8. **Findings:** View IDs/targets need reliable cleanup; every view multiplies render-target memory and geometry work. Clip-plane depth bias and mirrored winding are numerically sensitive.
9. **RustChunk relevance:** Optional advanced view/portal support; unnecessary for first Vanilla launch.
10. **Decision:** Native world-view callbacks and composition are Horizon-specific. Reversed-Z/camera rules must independently match 1.20.1.
11. **Target-version implications:** Test nested ordering, removed/reused IDs, size/format changes, zero dimensions, mirror culling, clip plane, entity bias, dimension changes and target memory cap.
12. **Follow-up checks:** Single camera/target baseline; later bounded ViewTargetPool only if a target feature needs secondary views.
13. **RustChunk implementation mapping:** Embedded matrix/clip/mirror tests were inspected only; no GPU view rendered.
14. **Evidence required before adoption:** High
15. **Completion state:** COMPLETE_STATIC

## 0399 — `crates/horizon-client-render/src/gpu_drivers.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `2113887c5b3f3928fd09e9fd50ec20f73013db5c`
3. **Size:** 22454 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Manages optional Android ARM64 custom Vulkan driver packages: enumerates installs, validates manifests/libraries, extracts to app-private storage and falls back after startup failures.
6. **Dependencies / cross-references:** Android arm64 target, ZIP parser, JSON metadata, private app storage, AArch64 ELF validation, libadrenotools and renderer startup/crash markers.
7. **Implementation / logic:** Requires manifest/library pairing, validates plain .so names and ELF64 machine ID, caps extraction at 256 MiB and flat filenames, rejects duplicate basenames, revalidates installed library, tracks startup attempts and reverts to system driver after two failed starts.
8. **Findings:** Private storage, path checks, ELF validation, duplicate rejection and decompression budget are good boundaries. Custom driver loading expands trusted computing base; minApi alone cannot guarantee GPU compatibility.
9. **RustChunk relevance:** Not required and too risky for initial port; use system driver and Vulkan/GLES fallback first.
10. **Decision:** Package schema, adrenotools hook and vendor policy are not Minecraft functionality; separate security/legal review required.
11. **Target-version implications:** Threat-model hostile ZIP paths, duplicate overwrite, symlinks/enclosed names, decompression bombs, truncated ELF, fake GPU compatibility, crash loops and rollback.
12. **Follow-up checks:** Do not expose third-party driver install in early milestones; if ever needed isolate verification/loading and require trusted provenance/compatibility checks.
13. **RustChunk implementation mapping:** Static source inspection and embedded archive/ELF/crash-loop tests only; no packages were installed and no driver loaded.
14. **Evidence required before adoption:** High
15. **Completion state:** COMPLETE_STATIC

## 0400 — `crates/horizon-client-render/src/graphics.rs`

1. **Source repository/ref:** rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976
2. **Source SHA:** `481f8737a989126270fd84e6816e0efe6aea62b4`
3. **Size:** 95785 bytes (pinned Git tree)
4. **Coverage:** Complete UTF-8 source read through EOF in consecutive, non-overlapping ranges (maximum 400 logical lines per range); fetched blob SHA matched the frozen TSV and pinned recursive tree.
5. **Purpose:** Defines Horizon's expanded graphics settings, persistence/migration, presets, mobile defaults, feature availability and output/shader-pack choices.
6. **Dependencies / cross-references:** Vanilla-like game Settings, Horizon graphics file, preset tables, renderer capability reports, GPU culling/driver state, shader packs, mobile tier and output/HDR APIs.
7. **Implementation / logic:** Parses/serializes a separate horizon-graphics.txt schema, supports aliases/migrations and numeric clamps, tracks renderer/HDR crash markers, derives effective settings from capabilities/resource packs and applies tier-based phone defaults for distance/FPS/clouds/workers/far detail.
8. **Findings:** Separating extension settings from vanilla options and parsing defensively are useful. This is a broad 26.3 feature set; its mobile defaults cite Snapdragon 8 Gen 2 and cannot be assumed optimal for Galaxy A22.
9. **RustChunk relevance:** Settings separation and conservative mobile tiering are adaptable; most options should be omitted until baseline is playable and profiled.
10. **Decision:** Option names/defaults, presets, LOD, BlueMap, shader packs, HDR, frame generation, ray tracing and pack rules must be rebuilt for Minecraft 1.20.1.
11. **Target-version implications:** Test malformed/unknown values, migration precedence, save/load, corrupt markers, old defaults, presets, target-device tiering, resource-pack interactions and numeric bounds.
12. **Follow-up checks:** RustChunk settings: preserve vanilla options separately; add only minimal renderer controls with versioned stable schema after each feature exists.
13. **RustChunk implementation mapping:** Extensive parse/migration/preset/mobile-default tests were inspected only, not executed. No Galaxy A22 profiling exists.
14. **Evidence required before adoption:** High
15. **Completion state:** COMPLETE_STATIC
