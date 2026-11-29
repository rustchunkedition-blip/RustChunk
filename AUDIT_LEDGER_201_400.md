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
