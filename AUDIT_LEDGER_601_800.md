# RustChunk — Source Review Ledger (IDs 0601–0800)

This is the single cumulative 200-record Ledger for IDs 0601–0800. The active exceptional authorization currently covers only IDs 0601–0700. IDs 0701–0800 must not be inspected or recorded until separately authorized.

No source-review records are present at scope freeze. Add one 15-field record only after its source is actually fetched, verified and reviewed through EOF or under the applicable binary-inspection rule.

## 0601 — `crates/horizon-client-render/src/gfx/pack_uniforms.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a3fc6bd3c4d9bcdec701ce2c9156e526c65c033d`
3. **Size:** 120,213 bytes
4. **Coverage:** Ranges 1–400, 401–800, 801–1200, 1201–1600, 1601–2000, 2001–2400, 2401–2800 and 2801–2880; contiguous through EOF (2,880 logical lines).
5. **Purpose:** Defines the GLSL shader-pack frame and player uniform ABI, including frame timing, matrices, weather, camera, status and scripted time values.
6. **Dependencies / cross-references:** Rust standard library numeric/time types; `glam`; pack shader expression/value types and uniform consumers in `horizon-client-render/src/gfx/pack_*`; Iris 1.11.7 parity notes embedded in code.
7. **Implementation / logic:** Serializes typed uniform values into GPU-compatible layouts; computes camera/projection/shadow matrices, celestial/weather/wetness state and frame clocks; exposes named `FrameData`/`PlayerStatus` values and update/reset logic to pack uniforms.
8. **Findings:** Very large compatibility surface, mostly shader-pack-specific rather than Vanilla client API. Matrix parity and time semantics are deliberately pinned to Iris 1.11.7 observations. The file contains extensive tests, including GPU-dependent/ignored cases; none were run. Unknown/wrong types and absent values have fallback behavior that must be validated against a chosen pack contract.
9. **RustChunk relevance:** Not needed to start Vanilla 1.20.1. Useful only as a map of the optional shader-pack ABI and the extent of version-specific state.
10. **Decision:** Primary: Unnecessary; Qualifiers: Version-specific, Shader-pack-specific, Reference; Reason: this implements a mature optional GLSL pack uniform ABI, not a prerequisite for the first playable Vanilla client.
11. **Target-version implications:** BLOCKED for direct adoption: Starling snapshot is Minecraft 26.3 and Iris 1.11.7-derived; 1.20.1 uniform names, values, units and matrix order must be independently sourced.
12. **Follow-up checks:** Later, compare each required uniform with 1.20.1 Iris/vanilla sources; verify matrix bit parity, float/int coercions, missing and wrong-type handling, time rollover, world transitions and GPU binding.
13. **RustChunk implementation mapping:** Optional future shader-pack compatibility adapter; do not put it in the first vanilla startup/render path.
14. **Evidence required before adoption:** Versioned uniform tables; numeric/matrix fixtures; tests for all conversion branches; known-pack frame captures; Android device memory/performance data; no code or pack-format adoption from this review alone.
15. **Completion state:** COMPLETE_STATIC

## 0602 — `crates/horizon-client-render/src/gfx/pack_uniforms/ftransform_test.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c9f6e2c365b76ee0149a0e482bc7060dd19a35af`
3. **Size:** 9,032 bytes
4. **Coverage:** Single complete read through EOF (220 logical lines).
5. **Purpose:** GPU regression tests for shader-pack `ftransform` matrix composition and transformation output.
6. **Dependencies / cross-references:** Parent `pack_uniforms`/pack shader path; `glam`; `wgpu`; GPU readback; test GPU setup.
7. **Implementation / logic:** Builds a shader pipeline and uniform block, applies model-view and projection matrices, reads output values as integer float bit patterns, and compares them against expected transform order/results.
8. **Findings:** Test-only and GPU-dependent; the fixture validates a specific shader-pack convention but gives no implementation or runtime proof for Minecraft 1.20.1. The source includes a daily/ignored GPU test which was inspected but not executed.
9. **RustChunk relevance:** Only useful much later if shader-pack compatibility becomes an approved milestone.
10. **Decision:** Primary: Unnecessary; Qualifiers: Test-only, GPU-dependent, Shader-pack-specific; Reason: this file is only a shader-pack matrix regression fixture.
11. **Target-version implications:** BLOCKED until a target 1.20.1 transform contract and a supported Android GPU test route exist.
12. **Follow-up checks:** Recreate tests only after identifying the target shader-pack ABI; compare matrix multiplication order, coordinate space and exact float outputs across supported backends.
13. **RustChunk implementation mapping:** Optional shader-pack transform conformance tests; not production renderer code.
14. **Evidence required before adoption:** Target shader-pack specification; known matrix fixtures; deterministic GPU readback on representative Android and desktop backends.
15. **Completion state:** COMPLETE_STATIC

## 0603 — `crates/horizon-client-render/src/gfx/pack_weather.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `69d225293b936473ea69ef8d1337ab9dc0e85b02`
3. **Size:** 10,121 bytes
4. **Coverage:** Single complete read through EOF (273 logical lines).
5. **Purpose:** Generates and uploads rain/snow particles and sprite-backed weather geometry for the shader-pack weather path.
6. **Dependencies / cross-references:** `horizon_shaders` pack weather parameters; sprite atlas/texture views; `wgpu` vertex buffers; pack frame inputs and GPU resource lifecycle.
7. **Implementation / logic:** Computes moving rain and snow columns from time, weather strength and camera state; generates rain/snow UVs, colors and vertices; grows a vertex buffer geometrically; caches up to two sprite atlas views using rectangle-derived keys.
8. **Findings:** Weather simulation and sprite UV behavior are tied to the pack ABI and source client version. Buffer/view caching has state and generation assumptions; CPU tests compare phase results with a parameterized column model, but tests were not run.
9. **RustChunk relevance:** Optional atmospheric pack effects are outside the first playable Vanilla milestone.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-future, Shader-pack-specific, Version-specific; Reason: pack-specific precipitation geometry is not needed for baseline Vanilla playability.
11. **Target-version implications:** BLOCKED pending 1.20.1 weather semantics, resource atlas layout and Android GPU texture limits.
12. **Follow-up checks:** Only revisit after vanilla rain/snow parity is established; check negative/fractional time, large coordinates, sprite rectangle clamping, cache invalidation and GL texture-array behavior.
13. **RustChunk implementation mapping:** Optional shader-pack weather pass.
14. **Evidence required before adoption:** Target-version weather fixtures, atlas UV readbacks, resource reload tests and mobile GPU memory/performance measurements.
15. **Completion state:** COMPLETE_STATIC

## 0604 — `crates/horizon-client-render/src/gfx/page_runs.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b7b04f14b804b1927e2a14f425c8ac94df3bc831`
3. **Size:** 7,858 bytes
4. **Coverage:** Single complete read through EOF (216 logical lines).
5. **Purpose:** Groups and coalesces draw runs by page, band and render group to reduce paging/state changes.
6. **Dependencies / cross-references:** Flat draw-call/page metadata; renderer arena/page identifiers; `wgpu` draw-call construction.
7. **Implementation / logic:** Sorts compact keys formed from group, band and page; coalesces adjacent same-key runs while preserving stable order within a key; rebuilds the draw/page vectors with a base offset.
8. **Findings:** Correctness relies on caller invariants: group is expected to fit its encoded range and page/length/start values are cast to 32-bit fields. No explicit public-bound validation was observed. This is a renderer optimization, not game logic.
9. **RustChunk relevance:** Could inform a future arena renderer but is not necessary for initial startup or gameplay.
10. **Decision:** Primary: Adaptable; Qualifiers: Renderer-optimization, Version-specific, Reference; Reason: stable page-run batching is a portable idea, but the exact key layout and draw ABI belong to Starling's renderer.
11. **Target-version implications:** BLOCKED until a RustChunk arena/page design and 1.20.1 render ordering are specified.
12. **Follow-up checks:** Trace every caller's group range and integer bounds; fuzz zero-length, page boundary, equal-key stability and offset overflow; compare output ordering with a non-coalesced baseline.
13. **RustChunk implementation mapping:** Potential render-command/page batching layer after the basic renderer works.
14. **Evidence required before adoption:** Caller invariants, randomized regrouping equivalence tests, boundary/overflow fixtures and device-side visual comparison.
15. **Completion state:** COMPLETE_STATIC

## 0605 — `crates/horizon-client-render/src/gfx/panorama.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `adf52c353585d0851aed616f341abaffa6d559f6`
3. **Size:** 27,015 bytes
4. **Coverage:** Ranges 1–400 and 401–733; contiguous through EOF (733 logical lines).
5. **Purpose:** Loads and renders the title-screen six-face panorama cube, including resource-pack overlay, fallback imagery and Android downscaling.
6. **Dependencies / cross-references:** ResourceSource directory/archive readers; PNG decoder; `wgpu` cube texture, sampler and pipeline; `panorama.wgsl`; Android GLES/GL maximum texture-size policy; third-party attribution/license files.
7. **Implementation / logic:** Loads six equally sized square faces in a fixed layer order, resolves pack overlay over vanilla resources, flips rows for cube-layer orientation, caches decoded texels, builds an inward-facing cube and rotates it from monotonic time. Android GL reduces large faces to an averaged 256-side image; missing/invalid faces use a placeholder fallback.
8. **Findings:** Title-screen-specific and newer-client-specific. Provenance comment says adapted from `Vasysik/horizon-android` and directs to THIRD_PARTY_NOTICES/LICENSE; the exact reusable license/provenance chain still needs separate verification. Some decode fallback paths trade visibility for silent placeholder data.
9. **RustChunk relevance:** Title UI is useful eventually, but the exact 26.3 cube orientation/resource paths must not be copied as 1.20.1 truth.
10. **Decision:** Primary: Adaptable; Qualifiers: Version-specific, Android-memory-bounded, License-review-required, Reference; Reason: the six-face resource/cube approach is useful, while geometry, orientation, fallback and licensing need target-specific work.
11. **Target-version implications:** BLOCKED pending authoritative 1.20.1 title panorama behavior, resource paths, texture formats and license/provenance verification.
12. **Follow-up checks:** Compare all six face orientations, row flips, pack overlay precedence, archive reads, missing/corrupt face behavior, reduced image quality and memory on Android; verify original license and notices.
13. **RustChunk implementation mapping:** Candidate title-screen panorama/resource loader, after startup and basic rendering.
14. **Evidence required before adoption:** Verified license chain and notices; six-face fixtures; cube orientation readbacks; malformed-resource behavior; max texture size and memory tests on target device.
15. **Completion state:** COMPLETE_STATIC

## 0606 — `crates/horizon-client-render/src/gfx/panorama.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `63502d0cdde9728e6d01d3f2df383f5d255eaf5b`
3. **Size:** 831 bytes
4. **Coverage:** Single complete read through EOF (34 logical lines).
5. **Purpose:** WGSL vertex/fragment shader for the title panorama cube.
6. **Dependencies / cross-references:** `panorama.rs` vertex/pipeline setup; cube texture view and sampler; HDR frame helper code included by the caller.
7. **Implementation / logic:** Transforms inward cube vertices with the supplied projection, interpolates direction, samples the cube map and selects HDR output/alpha behavior.
8. **Findings:** Small shader tightly coupled to 0605's cube pipeline and uniform/HDR contract; no target-version or independent shader validation was performed.
9. **RustChunk relevance:** Only relevant if the title-screen panorama is later implemented.
10. **Decision:** Primary: Adaptable; Qualifiers: Version-specific, Reference; Reason: cube sampling and a small pipeline shader are reusable concepts, but the current interface is coupled to Starling's renderer.
11. **Target-version implications:** BLOCKED pending 1.20.1 title-screen target formats and RustChunk shader/pipeline ABI.
12. **Follow-up checks:** Validate WGSL with the intended compiler, check cube-face orientation, mip/sampler state, HDR alpha semantics and GLES fallback interactions.
13. **RustChunk implementation mapping:** Optional title-screen cube shader.
14. **Evidence required before adoption:** Shader parser/validator output and GPU sampling fixtures for every face and format.
15. **Completion state:** COMPLETE_STATIC

## 0607 — `crates/horizon-client-render/src/gfx/pass_timing_api.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `1108edb959ed630643897c3931c272bac0ff9c10`
3. **Size:** 6,621 bytes
4. **Coverage:** Single complete read through EOF (169 logical lines).
5. **Purpose:** Public and internal renderer API for toggling GPU pass timing/detail and exposing medians, counters and capture readouts.
6. **Dependencies / cross-references:** `pack_timing::PassTiming`; native and pack post stages; renderer adapter info; F3 overlay/capture consumers; render-pass timestamp writes.
7. **Implementation / logic:** Creates counted post-culling passes with conditional depth retention; exposes start/stop, sample-gap and retention switches; reads timed frames without waiting on the GPU and exposes own/pack pass medians, parts, counters and adapter metadata.
8. **Findings:** Diagnostics-only surface; results depend on timestamp/statistics support, active pack/native stage selection and timing lifecycle. No timing feature was exercised or tests run.
9. **RustChunk relevance:** Useful after a stable rendering baseline, not required to run Minecraft.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-future, Diagnostics, GPU-feature-sensitive; Reason: profiling controls are not part of the first playable milestone.
11. **Target-version implications:** BLOCKED pending wgpu version and actual Android timestamp-query availability.
12. **Follow-up checks:** Check query feature negotiation, pack-vs-native timer selection, sample gaps, disabled states, buffer/map failures and profiling overhead on target hardware.
13. **RustChunk implementation mapping:** Future diagnostics/profiling API only.
14. **Evidence required before adoption:** Feature matrix and known-workload timing/counter captures on representative Android GPUs.
15. **Completion state:** COMPLETE_STATIC

## 0608 — `crates/horizon-client-render/src/gfx/prepared_model.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `28d3f3345ea9b6530002b7048c23b9ea589e1888`
3. **Size:** 28,412 bytes
4. **Coverage:** Ranges 1–400, 401–800 and 801–833; contiguous through EOF (833 logical lines).
5. **Purpose:** Stores generation-owned prepared model geometry and draws instanced entity copies in order alongside the ordinary CPU entity stream.
6. **Dependencies / cross-references:** `EntityPipelineOptions` and entity shader; `wgpu` vertex/index/instance buffers and pipeline; `glam`; resource generation and reusable pipeline state; HDR mark pass.
7. **Implementation / logic:** Defines packed vertex/instance layouts, camera-relative transform subtraction in f64, inverse-transpose normal data and a batch-local normal-matrix cache. Coalesces same-cut/generation/slot copies into indexed instance runs while preserving stream order; validates buffer byte sizes and generation/slot access; maps data only after clean GPU error scopes.
8. **Findings:** Goodly covered by CPU and GPU test source, but tests were not executed. `PreparedModels::create` checks empty and max-buffer conditions, while visible code derives face indices by integer division of vertex count and accepts supplied slot ranges without local validation; caller preconditions need audit before trusting arbitrary geometry. Stale generations are rejected.
9. **RustChunk relevance:** Optional entity-render optimization. A useful design reference for instancing, but not a prerequisite for launching the game.
10. **Decision:** Primary: Adaptable; Qualifiers: Optional-future, GPU-resource-sensitive, Version-specific, Reference; Reason: generation-safe instancing/order design may help later, but resource layouts and caller invariants need redesign for RustChunk.
11. **Target-version implications:** BLOCKED pending 1.20.1 entity model/vertex ABI and Android GPU limits.
12. **Follow-up checks:** Trace all callers and producers of vertices/ranges; validate multiple-of-four face input and range bounds; test singular transforms, signed zero/NaNs, overflow, generation changes, upload failures and HDR mark parity.
13. **RustChunk implementation mapping:** Potential prepared-entity geometry subsystem after normal entity rendering works.
14. **Evidence required before adoption:** Validated mesh invariants, buffer/index bounds, stale-generation tests, GPU readbacks and Android memory/performance measurements.
15. **Completion state:** COMPLETE_STATIC

## 0609 — `crates/horizon-client-render/src/gfx/ray_query.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c42e3da141d5ebe116a4e53b3d3b46ec9b4fede9`
3. **Size:** 5,988 bytes
4. **Coverage:** Single complete read through EOF (166 logical lines).
5. **Purpose:** Negotiates optional hardware ray-query support and exposes enablement, feature and BLAS input helpers.
6. **Dependencies / cross-references:** `wgpu::Features::EXPERIMENTAL_RAY_QUERY`; adapter extension checks; `horizon-extras`; Starling ray-tracing option; `ray_scene.rs` and pack `rt.rs`.
7. **Implementation / logic:** Requests ray queries only when user or environment opts in and the adapter advertises support; reports missing Vulkan extensions; enables wgpu experimental features only for a device created with the required feature.
8. **Findings:** Experimental hardware/API support is platform and driver-dependent; comments explicitly say nothing draws with this feature yet. This is not a fallback renderer and carries no evidence of working on Android Adreno.
9. **RustChunk relevance:** Outside initial Vanilla playability; high compatibility and driver risk.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-future, Experimental, GPU-feature-sensitive; Reason: ray queries are an unfinished, opt-in feature and not needed for 1.20.1 vanilla rendering.
11. **Target-version implications:** BLOCKED until wgpu version, Vulkan driver extensions and target-device ray-query capability are proven; assume unavailable in the first milestone.
12. **Follow-up checks:** Check compile-time feature gating, env/UI precedence, missing extension diagnostics, device feature request and behavior when the feature is not present.
13. **RustChunk implementation mapping:** Optional experimental ray-query capability gate, never part of startup requirements.
14. **Evidence required before adoption:** Target-device adapter/extension logs, feature-negotiation tests and an end-to-end rendering use case before any implementation decision.
15. **Completion state:** COMPLETE_STATIC

## 0610 — `crates/horizon-client-render/src/gfx/ray_scene.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2935e91fd019ebfa8c7c1243f85f7aa8e4f9be34`
3. **Size:** 20,099 bytes
4. **Coverage:** Ranges 1–400 and 401–539; contiguous through EOF (539 logical lines).
5. **Purpose:** Builds and maintains a terrain acceleration-structure scene with one BLAS per nearby solid chunk section and a TLAS around the camera.
6. **Dependencies / cross-references:** `ray_query.rs` capability gate; `wgpu` BLAS/TLAS; terrain mesher/SectionGpu; resident sections; arena pages; `rt_unpack.wgsl`; camera-column math.
7. **Implementation / logic:** Marks changed sections dirty; builds at most 512 BLASes per frame within configurable chunk reach; unpacks compact arena vertices to BLAS-input layout; compacts BLASes asynchronously; prunes beyond reach+2; rebuilds TLAS when membership or anchor changes.
8. **Findings:** File comments explicitly state no ray queries are issued yet. Default reach is eight chunks; environment input is parsed without a visible clamp, so negative/extreme values and integer arithmetic assumptions merit caller/config validation. It is an optional path gated by hardware support.
9. **RustChunk relevance:** Not needed for first playable build; substantial GPU memory and CPU overhead for optional ray features.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-future, Experimental, GPU-memory-sensitive; Reason: this acceleration scene is not used by baseline Vanilla draw and has no current ray-tracing consumer in this file's stated state.
11. **Target-version implications:** BLOCKED pending 1.20.1 geometry, hardware capability and target-device memory/performance evidence.
12. **Follow-up checks:** Trace actual construction/use and compare with `rt.rs`; test negative/extreme reach, camera-column transitions, duplicate dirty keys, arena growth/OOM, compaction invalidation and TLAS capacity.
13. **RustChunk implementation mapping:** Optional future acceleration-structure subsystem, separate from base terrain renderer.
14. **Evidence required before adoption:** Proof of active ray-query consumer, bounded memory, driver compatibility and lifecycle tests on target GPU.
15. **Completion state:** COMPLETE_STATIC

## 0611 — `crates/horizon-client-render/src/gfx/rt.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `85df69325b3c668e85b754be1c117dcb08201c67`
3. **Size:** 18,329 bytes
4. **Coverage:** Ranges 1–220, 221–400 and 401–446; contiguous through EOF (446 logical lines).
5. **Purpose:** Implements a separate shader-pack ray-tracing world containing world-space triangle soups, section BLASes and a TLAS.
6. **Dependencies / cross-references:** `wgpu` ray-query BLAS/TLAS and acceleration flags; renderer SectionKey; arena allocator; TerrainVertex; shader-pack RT consumers; `ray_query` feature gate.
7. **Implementation / logic:** Expands solid quads into world-space triangle soup, stages section uploads, drops or replaces entries on remesh/unload, bounds builds per frame, allocates GPU arena pages, creates BLASes and rebuilds a capped nearest-first TLAS.
8. **Findings:** This is distinct from `ray_scene.rs`: comments describe a pack-facing world with a separate arena and no translucent/entities/far tiles, while `ray_scene.rs` describes Horizon terrain section structures. Both remain optional and hardware-gated. No actual ray tracing was exercised.
9. **RustChunk relevance:** Useful only if optional shader-pack ray-tracing support is approved after baseline playability.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-future, Experimental, Shader-pack-specific, GPU-memory-sensitive; Reason: it is an optional RT subsystem separate from the vanilla renderer.
11. **Target-version implications:** BLOCKED pending 1.20.1 pack compatibility, wgpu experimental API and Android GPU memory/extension support.
12. **Follow-up checks:** Audit caller wiring relative to `ray_scene`; test arena release on replacement/unload, OOM retention, build limits, TLAS truncation and device-loss paths.
13. **RustChunk implementation mapping:** Optional shader-pack acceleration-structure service; do not merge with `ray_scene` without a documented ownership model.
14. **Evidence required before adoption:** Proof of consumer wiring, bounded resource lifecycle, ray-query integration and known-scene GPU results.
15. **Completion state:** COMPLETE_STATIC

## 0612 — `crates/horizon-client-render/src/gfx/screenshot.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0b339acf44a9f49016517a7ecfaa10a151eb8d66`
3. **Size:** 16,475 bytes
4. **Coverage:** Ranges 1–220 and 221–420; contiguous through EOF (420 logical lines).
5. **Purpose:** Validates, saves and optionally background-encodes screenshots supplied to the game's hook, including an HDR sibling PNG.
6. **Dependencies / cross-references:** `mod_api::ScreenshotImage`; PNG encoder; HDR ICC/cICP/cLLI helpers; `std::fs` and path APIs; worker thread/channel; screenshot hook and destination root.
7. **Implementation / logic:** Validates nonzero dimensions and exact RGBA byte count; exposes mutable image for hooks; writes SDR PNG and optional 16-bit HDR PNG; supports background writer; restricts mod path to relative portable components and checks symlink components before directory creation/write.
8. **Findings:** Path validation is careful but there is a possible TOCTOU window between symlink metadata checks and later directory creation/file open; the root directory itself is assumed trusted. HDR is written before SDR, so a later SDR write failure may leave an HDR sibling. Tests cover traversal/symlink/invalid image handling but were not run.
9. **RustChunk relevance:** Screenshot functionality is not required for the initial playable Vanilla milestone, but path-hardening patterns are relevant to future file-output boundaries.
10. **Decision:** Primary: Adaptable; Qualifiers: Security-sensitive, Version-specific, Reference; Reason: validation and asynchronous ownership concepts are useful, but filesystem boundaries and HDR behavior need independent design.
11. **Target-version implications:** BLOCKED pending RustChunk screenshot API, Android storage permissions/scoped-storage model and 1.20.1 hook behavior.
12. **Follow-up checks:** Audit root path trust, TOCTOU-resistant directory/file creation, HDR/SDR atomicity, symlink races, Windows reserved names and Android output permissions.
13. **RustChunk implementation mapping:** Potential screenshot export/save subsystem after base game and storage handling.
14. **Evidence required before adoption:** Security review of path operations, race-resistant writes, file-format fixtures and Android storage permission tests.
15. **Completion state:** COMPLETE_STATIC

## 0613 — `crates/horizon-client-render/src/gfx/screenshot_readback.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4de6820ceab4e2ce64c90fec0bc83d43c6f506b3`
3. **Size:** 9,252 bytes
4. **Coverage:** Single complete read through EOF (249 logical lines).
5. **Purpose:** Reads GPU screenshot buffers asynchronously on a worker and returns pixels to the client-side screenshot hook.
6. **Dependencies / cross-references:** `wgpu` buffer map/poll and copy alignment; screenshot requests and `PendingScreenshot`; HDR conversion and square downscale helpers; channels and worker threads.
7. **Implementation / logic:** Maps the readback buffer, waits on the worker for GPU mapping completion, strips row padding, swaps BGRA to RGBA when needed, applies optional centre-square downscale and reads HDR separately with warning fallback; polls pending requests in queue order.
8. **Findings:** Readback intentionally may wait indefinitely on a worker rather than the render thread; FIFO polling means a slow first request can delay later completed ones. HDR read failure degrades to SDR. GPU daily test is in source but was not run.
9. **RustChunk relevance:** Not necessary to start the game; can inform later capture/thumbnail feature.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-future, GPU-dependent, Threading-sensitive; Reason: screenshot readback is ancillary to gameplay.
11. **Target-version implications:** BLOCKED pending target wgpu map semantics and Android surface/readback format support.
12. **Follow-up checks:** Check worker shutdown, device loss, queue ordering, row padding, BGRA/RGBA, resize/downscale and HDR failure paths.
13. **RustChunk implementation mapping:** Future GPU screenshot readback worker.
14. **Evidence required before adoption:** GPU readback pixel fixtures, thread/lifecycle tests and Android backend validation.
15. **Completion state:** COMPLETE_STATIC

## 0614 — `crates/horizon-client-render/src/gfx/section_fade.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f18ecb68824c5ece531d0800080a19226c7ba804`
3. **Size:** 2,684 bytes
4. **Coverage:** Single complete read through EOF (60 logical lines).
5. **Purpose:** Encodes section fade-in visibility into terrain instance data and calculates elapsed fade progress.
6. **Dependencies / cross-references:** `Renderer` section upload/retirement lifecycle; `terrain.wgsl` instance decoding; `lod::instance`; `Instant`; section visibility threshold for block entities.
7. **Implementation / logic:** Computes normalized fade progress, quantizes 1-visibility into 23 mantissa bits of a UV step stored in an f32, encodes LOD/fade values in the sign/magnitude path and calculates monotonic elapsed milliseconds.
8. **Findings:** Bit-packing assumes the UV step remains a power of two and shader decode remains exactly synchronized; non-finite/out-of-range visibility behavior is clamped only in the fade==0 branch. Source is newer-client-specific.
9. **RustChunk relevance:** Useful for visual fidelity after basic chunk rendering, but safe to omit from the first draw path.
10. **Decision:** Primary: Adaptable; Qualifiers: Version-specific, Shader-coupled, Reference; Reason: fade state is a portable renderer concern, but its packed representation and thresholds are Starling-specific.
11. **Target-version implications:** BLOCKED pending 1.20.1 chunk fade timing and RustChunk vertex/instance layout.
12. **Follow-up checks:** Compare target upload/fade timing and threshold; validate bit-level encoder/decoder for boundaries, NaN/infinity, negative fade and step changes.
13. **RustChunk implementation mapping:** Optional terrain section fade state and instance encoding.
14. **Evidence required before adoption:** 1.20.1 reference behavior, bit-exact shader round-trip tests and visual transition captures.
15. **Completion state:** COMPLETE_STATIC

## 0615 — `crates/horizon-client-render/src/gfx/solid_paths/tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0773e101d9b1425ee800973e28a72d9dfb840c03`
3. **Size:** 28,267 bytes
4. **Coverage:** Ranges 1–400 and 401–765; contiguous through EOF (765 logical lines).
5. **Purpose:** GPU integration/regression tests compare optimized solid/cutout terrain pipeline paths against ordinary terrain rendering.
6. **Dependencies / cross-references:** Terrain WGSL, HDR light prelude, `SolidPaths`, `Reuse`, flat/page draw paths, WGPU adapter/device and pixel readback.
7. **Implementation / logic:** Builds synthetic textured/alpha/fog/light/emission scenes; renders ordinary, split, settled and flat/page variants; requires exact pixel equality; checks draw-path eligibility for whole/fading/Lod instances.
8. **Findings:** Test-only and backend dependent. It can skip without adapter or flat-draw support. Source gives a valuable parity method, but no test was executed and no device output was observed.
9. **RustChunk relevance:** Not required for the first renderer; test methodology can be recreated after a functional baseline exists.
10. **Decision:** Primary: Unnecessary; Qualifiers: Test-only, GPU-dependent, Renderer-optimization; Reason: this file contains comparison tests for a specialized optimized path, not production behavior.
11. **Target-version implications:** BLOCKED until RustChunk's 1.20.1 terrain shader and renderer baseline exist.
12. **Follow-up checks:** Recreate pixel-equivalence matrix for alpha threshold, texture holes, fog, colored light, emission, fade and flat/page sources on supported Android and desktop backends.
13. **RustChunk implementation mapping:** Future regression harness for any optimized terrain pipeline.
14. **Evidence required before adoption:** Baseline and optimized render captures, deterministic GPU pixel comparisons across representative hardware.
15. **Completion state:** COMPLETE_STATIC

## 0616 — `crates/horizon-client-render/src/gfx/sprite_arrays_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `50bed31b356a4dbafe71684cb6659d946a98046a`
3. **Size:** 7,199 bytes
4. **Coverage:** Single complete read through EOF (181 logical lines).
5. **Purpose:** GPU test for shader/mod texture sampling through split sprite texture arrays with nearest filtering and repeat behavior.
6. **Dependencies / cross-references:** `array_layers`, `sprite_views`, sprite sampler constants; WGPU textures/bind groups/render pipeline; test GPU lock.
7. **Implementation / logic:** Creates two 2D-array textures, writes distinct 2x2 texels into a chosen layer, samples array 1 at several UV coordinates and checks the five output texels including fallback array 0.
8. **Findings:** Test fixture only; it checks one nearest-sampling/layer path and depends on a working GPU adapter. It does not cover all filtering modes, dimensions or mobile driver quirks; not run.
9. **RustChunk relevance:** Could help later test atlas/array handling, but does not advance first game launch.
10. **Decision:** Primary: Unnecessary; Qualifiers: Test-only, GPU-dependent, Fixture-only; Reason: this is a narrow sprite-array sampling test, not runtime code.
11. **Target-version implications:** BLOCKED pending RustChunk texture-array strategy and actual Android backend selection.
12. **Follow-up checks:** Extend with layer boundaries, GL array split, non-nearest filters, array exhaustion and missing-layer behavior if sprite arrays are adopted.
13. **RustChunk implementation mapping:** Future texture-array GPU regression tests.
14. **Evidence required before adoption:** GPU readback fixtures for each texture-array layout and Android driver.
15. **Completion state:** COMPLETE_STATIC

## 0617 — `crates/horizon-client-render/src/gfx/stars.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `78a984786af6b6251e9dff95491f99ed242556f4`
3. **Size:** 9,873 bytes
4. **Coverage:** Single complete read through EOF (269 logical lines).
5. **Purpose:** Generates the deterministic sky star mesh and renders it with a compact per-frame rotation/brightness/HDR uniform.
6. **Dependencies / cross-references:** `horizon_core::random::LegacyRandom`; `glam`; `wgpu`; `stars.wgsl`; HDR/linear blend helpers; upload scheduler.
7. **Implementation / logic:** Uses fixed seed 10842 to generate up to 1,500 small quads on a radius-100 sphere, transforms each quad toward the sky center and spins it; uploads static vertex data once and updates a small uniform per frame.
8. **Findings:** Geometry and random sequence are intended to match a specific vanilla client version (comments cite SkyRenderer); color blend and HDR marking depend on Starling's pipeline. Test checks deterministic output and radius, but not executed.
9. **RustChunk relevance:** Sky is part of the visible world, so deterministic star generation may inform later visual parity; exact 26.3 algorithm is not assumed to be 1.20.1.
10. **Decision:** Primary: Adaptable; Qualifiers: Version-specific, Reference, GPU-pipeline-coupled; Reason: static star geometry and fixed-seed generation are useful reference patterns but need target-source parity.
11. **Target-version implications:** BLOCKED pending authoritative 1.20.1 star seed/geometry, sky rotation and frame blend rules.
12. **Follow-up checks:** Compare LegacyRandom output, skip thresholds, quad winding/orientation, star brightness, rotation and far/late depth on target version.
13. **RustChunk implementation mapping:** Optional world sky star mesh and draw stage.
14. **Evidence required before adoption:** Deterministic vertex fixtures and screenshots/readbacks against official 1.20.1 behavior.
15. **Completion state:** COMPLETE_STATIC

## 0618 — `crates/horizon-client-render/src/gfx/stars.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `777dc51b09ba1b257352fb9c699ea4d15a814d06`
3. **Size:** 1,479 bytes
4. **Coverage:** Single complete read through EOF (34 logical lines).
5. **Purpose:** WGSL shader for normal and late/far-plane sky stars with HDR-aware color output.
6. **Dependencies / cross-references:** `stars.rs` uniform layout; `hdr_light.wgsl` helpers; renderer star pipeline and late sky depth convention.
7. **Implementation / logic:** Transforms sky positions by projection/view rotation, moves late stars to the far depth plane and outputs brightness premultiplied color or HDR-marked output according to compile-time and uniform flags.
8. **Findings:** Directly coupled to Starling's uniform layout, depth convention and HDR alpha meaning. No standalone validation or GPU execution was performed.
9. **RustChunk relevance:** Potentially useful after target sky/star behavior and core terrain rendering are established.
10. **Decision:** Primary: Adaptable; Qualifiers: Version-specific, Shader-coupled, Reference; Reason: shader structure is small but its depth and HDR contracts are renderer-specific.
11. **Target-version implications:** BLOCKED pending 1.20.1 sky depth and output-format semantics plus RustChunk shader ABI.
12. **Follow-up checks:** Validate WGSL; compare normal/late depth, all HDR_WRITE_LIGHT branches, premultiplication and blend state.
13. **RustChunk implementation mapping:** Optional star vertex/fragment shader pair.
14. **Evidence required before adoption:** Shader validation, format matrix, blend-state readback and target-version screenshots.
15. **Completion state:** COMPLETE_STATIC

## 0619 — `crates/horizon-client-render/src/gfx/sunrise_fan.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `06aa39dbdadb132f05db10b3c2de7507f6cf183b`
3. **Size:** 10,692 bytes
4. **Coverage:** Single complete read through EOF (274 logical lines).
5. **Purpose:** Constructs a 16-triangle sunrise/sunset fan and precomputes normals used to replace per-pixel ray/triangle intersection work.
6. **Dependencies / cross-references:** `glam::Vec3`; terrain WGSL sunrise weighting; sun direction/alpha input; GPU fan mesh/uniform consumer.
7. **Implementation / logic:** Computes apex and rim geometry from sunrise alpha and sun orientation; derives 32 normal/weight vectors; emits triangle-list vertices with apex interpolation weights; includes a sector-search shortcut and reference implementation in tests.
8. **Findings:** Optimization is mathematically specialized to the source shader and assumptions about the fan/rim. Tests compare against the reference over deterministic random and angular directions, including a daily exhaustive case; none ran.
9. **RustChunk relevance:** Could inform a later sky optimization but is unnecessary for basic rendering.
10. **Decision:** Primary: Adaptable; Qualifiers: Version-specific, Shader-coupled, Reference; Reason: precomputing sky geometry is a valid design idea, but exact mesh/algorithm must be re-derived for 1.20.1.
11. **Target-version implications:** BLOCKED pending 1.20.1 sunrise fan geometry, shader weighting and frame timing.
12. **Follow-up checks:** Reproduce vanilla fan vertices; independently derive intersection/sector math; test edge rays, near-parallel cases, both horizons and alpha extremes.
13. **RustChunk implementation mapping:** Optional sunrise geometry and shader input builder.
14. **Evidence required before adoption:** Mathematical derivation, reference-vs-optimized numeric tests and GPU image comparisons.
15. **Completion state:** COMPLETE_STATIC

## 0620 — `crates/horizon-client-render/src/gfx/terrain_gles.wgsl.inc`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a8c55fd2e2bc67883fe12f3b97f87ed30c8728cf`
3. **Size:** 3,272 bytes
4. **Coverage:** Single complete read through EOF (51 logical lines).
5. **Purpose:** Legacy GLES shader include for selecting sprite texture-array layers and sampling rotated-grid filtered textures.
6. **Dependencies / cross-references:** Included into `terrain.wgsl`; sprite bindings `sprites` through `sprites_7`; `SPRITE_ARRAYS`, `SPRITE_SPLIT`, filter uniforms and texture sampling functions.
7. **Implementation / logic:** Maps a logical layer to array index and local layer, samples gradients or explicit LOD, and implements a four-tap rotated-grid filter; comments cite an Adreno 304 compiler/linker crash workaround that avoids local indexed offset arrays.
8. **Findings:** Platform/driver-specific shader branch. The final default samples `sprites_7` for array indices not matched earlier, so callers must ensure logical layers fit the supported split range. Source is MIT-attributed but complete upstream notice chain still needs checking.
9. **RustChunk relevance:** Android relevance is real only if RustChunk selects GLES and uses split texture arrays; not a universal Android renderer requirement.
10. **Decision:** Primary: Adaptable; Qualifiers: Android-specific, Driver-workaround, Shader-coupled, License-review-required; Reason: useful compatibility technique, but only for a verified GLES path and bounded array mapping.
11. **Target-version implications:** BLOCKED pending choice of Android graphics backend, 1.20.1 atlas rules and license confirmation.
12. **Follow-up checks:** Trace `SPRITE_ARRAYS/SPLIT` producers, test layer indices at 0/last/overflow, derivatives and filtering LOD; confirm Adreno driver scope and licensing.
13. **RustChunk implementation mapping:** Optional GLES sprite-layer sampling include if GLES is chosen.
14. **Evidence required before adoption:** Backend-specific shader validation and pixel fixtures on Adreno-class GPU; verified license/provenance.
15. **Completion state:** COMPLETE_STATIC

## 0621 — `crates/horizon-client-render/src/gfx/test_gpu.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `fdbb9a41eeb5b7ecabe65e1211f2cf069b9cec2f`
3. **Size:** 6,403 bytes
4. **Coverage:** Single complete read through EOF (166 logical lines).
5. **Purpose:** Shared test-only GPU adapter/device initialization, capability checks and serialization for GPU tests.
6. **Dependencies / cross-references:** `wgpu`; `pollster`; renderer flat/culling paths; Vulkan, DirectX 12 and optional DXC/FXC backends; test harness.
7. **Implementation / logic:** Provides a global GPU mutex; optional adapter/device helpers; format/depth capability gates; selects primary backends on Windows to avoid a WGL driver deadlock; conditionally exercises indirect-count culling only on supporting hardware.
8. **Findings:** Test support only. Capability-based skips are explicit and a device-creation failure after capability checks is treated as a hard failure. It is not game startup code.
9. **RustChunk relevance:** No direct requirement for RustChunk's playable milestone; only a potential test-architecture reference.
10. **Decision:** Primary: Unnecessary; Qualifiers: Test-only, Fixture-only, Platform-specific; Reason: this is infrastructure for Starling's GPU regression suite.
11. **Target-version implications:** BLOCKED until RustChunk's own target test matrix and wgpu backend are chosen.
12. **Follow-up checks:** Design test fixture lifetime/lock rules for Android and desktop; verify skip-vs-fail policy and backend selection with actual CI devices.
13. **RustChunk implementation mapping:** Future renderer GPU test harness, rewritten for RustChunk.
14. **Evidence required before adoption:** CI backend matrix, serialized device lifetime tests and deterministic cleanup behavior.
15. **Completion state:** COMPLETE_STATIC

## 0622 — `crates/horizon-client-render/src/gfx/timing.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d90cd826b8a65c6f27979e24b88169a9c1006a19`
3. **Size:** 15,423 bytes
4. **Coverage:** Single complete read through EOF (378 logical lines).
5. **Purpose:** Implements nonblocking GPU frame duration measurement with timestamp queries and delayed readback.
6. **Dependencies / cross-references:** `wgpu` timestamp queries, queue completion callbacks, asynchronous buffer mapping, atomic slot states, render target and marker shader/pipeline.
7. **Implementation / logic:** Uses eight rotating readback slots; records timestamps directly when supported or brackets start/end with compute/render markers on backends lacking inside-encoder timestamps; resolves and maps asynchronously; returns milliseconds when slots reach MAPPED; permanently stops if readback/device state enters FAILED.
8. **Findings:** Designed to avoid CPU waits and to skip frames whose slots are busy. Metal-specific marker ordering is documented. Failure intentionally disables further timing. GPU tests are present but were not run.
9. **RustChunk relevance:** Diagnostics only; not required for startup/gameplay. Valuable later to profile after renderer stabilization.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-future, Diagnostics, GPU-feature-sensitive; Reason: frame timing is an optional development aid, not a runtime dependency.
11. **Target-version implications:** BLOCKED pending wgpu version and actual Android timestamp-query support.
12. **Follow-up checks:** Test slot reuse/races, device-loss after map, marker ordering, period conversion, queue submission failures and zero-feature fallback on Android/desktop backends.
13. **RustChunk implementation mapping:** Optional GPU frame profiler.
14. **Evidence required before adoption:** Cross-backend timestamp fixture, fake readback failures, device-loss regression and measured overhead.
15. **Completion state:** COMPLETE_STATIC

## 0623 — `crates/horizon-client-render/src/gfx/translucency.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4c1ad66839147cd3d3f8824c0d5f5e053e38d534`
3. **Size:** 5,356 bytes
4. **Coverage:** Single complete read through EOF (162 logical lines).
5. **Purpose:** Sorts translucent quad indices by camera distance while preserving vertex buffers and uses viewpoint caching to avoid redundant resorting.
6. **Dependencies / cross-references:** `MeshData`/`VertexSorting` compatibility comments; quad centroid inputs; camera/world section origin; renderer index buffer.
7. **Implementation / logic:** Computes quad center from opposite vertices, sorts descending squared distance with stable ties, emits six indices per quad and caches results by block/viewpoint; large LOD tiles use a stricter block-change re-sort.
8. **Findings:** Algorithm preserves mesh vertex order and reverses only index order. Casts enumeration index to u32 and multiplies by four/six without visible explicit overflow checks; reasonable only under bounded mesh sizes. Compatibility claim cites newer vanilla 26.3 semantics.
9. **RustChunk relevance:** Transparency sorting is part of a correct 3D renderer, though exact tie/order behavior must be recovered from Minecraft 1.20.1.
10. **Decision:** Primary: Adaptable; Qualifiers: Version-specific, Renderer-core, Reference; Reason: sorting transparent geometry is relevant, but camera cache and centroid rules need 1.20.1 parity.
11. **Target-version implications:** BLOCKED pending target-version `VertexSorting` behavior and RustChunk mesh limits.
12. **Follow-up checks:** Compare opposite-corner centroid definition, stable tie behavior, far-to-near order, negative/large coordinates, LOD viewpoint caching and index overflow constraints.
13. **RustChunk implementation mapping:** Potential transparent-quad sorting and index generation subsystem.
14. **Evidence required before adoption:** 1.20.1 source comparison, deterministic sorting fixtures and screenshots for overlapping translucent geometry.
15. **Completion state:** COMPLETE_STATIC

## 0624 — `crates/horizon-client-render/src/gfx/view_frustum.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `71da9ffcf1ace75f7418f06ca80c2d7b37447055`
3. **Size:** 10,270 bytes
4. **Coverage:** Single complete read through EOF (252 logical lines).
5. **Purpose:** Implements camera-relative frustum box/sphere/point tests, depth-only culling and perspective frustum pullback.
6. **Dependencies / cross-references:** `glam::Vec3/Vec4/Mat4`; renderer frustum plane extraction and world projection; particles and shadow-pass culling consumers.
7. **Implementation / logic:** Tests boxes by positive/negative plane vertices, tests spheres against normalized planes, conservatively retains non-finite sphere/point inputs, performs depth-only tests and shifts planes along an estimated view axis for camera pullback.
8. **Findings:** Conservative retention of invalid inputs avoids accidental particle loss. Box `intersects` and `contains` rely on finite ordered bounds from callers; no guard is present there. Orthographic and no-depth-plane pullback are explicitly no-ops. Test sources cover perspective/rotated/orthographic cases but were not run.
9. **RustChunk relevance:** Frustum culling is relevant to performance and rendering correctness after baseline display; equations are independent concepts, but plane order/depth convention are Starling-specific.
10. **Decision:** Primary: Adaptable; Qualifiers: Renderer-core, Version-specific, Reference; Reason: geometric culling is reusable, but clip-space/depth and pullback semantics must match RustChunk's projection.
11. **Target-version implications:** BLOCKED pending 1.20.1 projection/depth convention and actual RustChunk camera matrices.
12. **Follow-up checks:** Validate all six planes with target reverse/forward depth, non-finite and inverted bounds, orthographic/shadow views, TAA jitter and rotated camera fixtures.
13. **RustChunk implementation mapping:** Candidate frustum culling subsystem for terrain/entities/particles.
14. **Evidence required before adoption:** Known projection fixtures, culling false-positive/negative tests and visual debug-bound captures.
15. **Completion state:** COMPLETE_STATIC

## 0625 — `crates/horizon-client-render/src/gfx/visbuffer.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9a9065b062b45a3b09c4cc674a433cb010adf45d`
3. **Size:** 18,181 bytes
4. **Coverage:** Ranges 1–400 and 401–418; contiguous through EOF (418 logical lines).
5. **Purpose:** Optional visibility-buffer terrain renderer: first pass stores winning quad/page IDs and depth; second fullscreen pass resolves and shades visible terrain.
6. **Dependencies / cross-references:** `Flat` page draws and arena; `terrain_shader`/`visbuffer.wgsl`; block tables and section origins; `pack_timing::PassTiming`; storage-buffer and integer texture limits.
7. **Implementation / logic:** Enabled only by HORIZON_VISBUFFER=1 and sufficient fragment storage-buffer capacity; restricted to flat-draw frames and falls back for title, shader-pack/material/shadow/surface-target cases. Binds up to 16 pages per resolve draw and splits more pages into additional draws; allocates ID texture and page block-table buffers.
8. **Findings:** High-complexity optimization with multiple strict eligibility conditions and a fallback path; storage-buffer count is checked, but page-buffer allocation sizes and `next_power_of_two` resource limits need device-bound review. Source contains no proof of benefit on target Adreno.
9. **RustChunk relevance:** Not required for first playable Vanilla; must not displace simple baseline terrain renderer.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-future, Performance-optimization, GPU-limit-sensitive; Reason: multi-pass visibility-buffer shading is a late optimization with significant device/format constraints.
11. **Target-version implications:** BLOCKED pending a stable RustChunk flat renderer, 1.20.1 terrain parity, fragment storage limits and Android performance proof.
12. **Follow-up checks:** Trace page ID encoding/decoding, >16 and >64 page fallback, depth preservation through occlusion phase 2, zero-size resize, integer target support, allocation overflow and shader-pack bypass.
13. **RustChunk implementation mapping:** Optional visibility-buffer optimization after a conventional terrain path passes tests.
14. **Evidence required before adoption:** GPU pixel parity with ordinary path, device limit/format matrix, memory budget and representative Android frame-time evidence.
15. **Completion state:** COMPLETE_STATIC

