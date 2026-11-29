# RustChunk — Exceptional 100-File Source Review Ledger (IDs 0201–0300)

Source: `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
Pinned tree: `6acb102d50d80693b093ea955441659e2e438a09`
Authorization: 100 source files; user-issued 2026-11-29.
Branch: `audit/initial-review`; main is read-only during this stage.
Selection order: `STARLING_REVIEW_SELECTION_0201_0300.tsv`.
One cumulative Ledger for this authorization; append records 0201–0300 in 25-file checkpoints. Do not reset IDs or inspect beyond 0300.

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

