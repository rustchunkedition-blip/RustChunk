# RustChunk — Source Review Ledger (IDs 0601–0800)

This is the single cumulative 200-record Ledger for IDs 0601–0800. The 0601–0700 exceptional grant is complete. A new exceptional 100-file authorization for IDs 0701–0800 is active; only its frozen source paths may be reviewed.

The first 100 records (0601–0700) are complete. Append records 0701–0800 to this same 200-ID window only after each source is fetched at the pinned commit, SHA/size verified, and fully reviewed. Each new record must contain exactly 15 ordered, populated fields.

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

## 0626 — `crates/horizon-client-render/src/gfx/weather.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a50448e0dc41e6cf16ba1ae0d676e845e4593440`
3. **Size:** 22,500 bytes
4. **Coverage:** Ranges 1–400 and 401–544; contiguous through EOF (544 logical lines).
5. **Purpose:** Renders native rain/snow weather quads and integrates shader-pack weather substitutions into the world/entity rendering path.
6. **Dependencies / cross-references:** `wgsl_prefix.rs`; `wgpu` render pipelines and vertex buffers; entity atlas and lightmap; weather state and camera/time inputs; shader-pack-generated WGSL prelude.
7. **Implementation / logic:** Builds weather geometry and sprite UVs from weather intensity, camera and tick inputs; grows a vertex buffer to a power-of-two capacity; submits weather quads with depth testing but without depth writes; builds a combined shader path for pack compatibility.
8. **Findings:** Quad vertex counts are converted to `u32` and draw counts use groups of four vertices; correctness depends on the producer preserving that quad invariant. The pack-generated branch and GPU UV tests are present but were not executed. Exact weather intensity, UV and ordering behavior are newer-client-specific.
9. **RustChunk relevance:** Weather effects belong to a faithful world renderer, but this implementation is not required for the first successful frame and needs 1.20.1 parity.
10. **Decision:** Primary: Adaptable; Qualifiers: Renderer-feature, Version-specific, Shader-pack-interop; Reason: the weather pass and depth-state pattern are reusable, while geometry inputs, shader interface and scheduling must be matched to 1.20.1.
11. **Target-version implications:** BLOCKED for direct adoption until 1.20.1 rain/snow geometry, atlas coordinates, weather strength and render ordering are independently established.
12. **Follow-up checks:** Trace geometry producers and validate vertex multiples of four, buffer growth and overflow, camera-relative offsets, rain/snow UV orientation, depth interactions and shader-pack fallback.
13. **RustChunk implementation mapping:** Candidate native weather render pass after terrain/entities render correctly.
14. **Evidence required before adoption:** 1.20.1 reference-source comparison, deterministic vertex fixtures, shader validation and in-game captures on Android.
15. **Completion state:** COMPLETE_STATIC

## 0627 — `crates/horizon-client-render/src/gfx/wgsl_prefix.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `03d84a56e41339a37abfce08c95673669c891637`
3. **Size:** 4,424 bytes
4. **Coverage:** Single complete read through EOF (124 logical lines).
5. **Purpose:** Renames renderer WGSL top-level identifiers when embedding renderer shader code into a combined shader-pack module.
6. **Dependencies / cross-references:** WGSL source strings from native renderer shaders; shader-pack prefix and WGSL composition path; tests for token classification and rewriting.
7. **Implementation / logic:** Scans WGSL lines for top-level declarations and prefixes relevant identifiers with `horizon_`; builds section ranges from newline boundaries and rewrites declaration/reference tokens for combined modules.
8. **Findings:** The transformation is a purpose-built textual/token pass rather than a complete WGSL AST rewrite. Its correctness depends on line structure, top-level detection and a stable declaration vocabulary; comments or unusual multiline declarations deserve edge-case fixtures. Missing expected sections can panic. Not a general-purpose shader translator.
9. **RustChunk relevance:** Not needed for a Vanilla-only first milestone; useful only if RustChunk later supports combined shader-pack shaders.
10. **Decision:** Primary: Unnecessary; Qualifiers: Shader-pack-specific, Textual-rewrite, Compatibility-layer; Reason: this exists to avoid symbol collisions in Starling's shader-pack integration.
11. **Target-version implications:** Do not port for Vanilla. If pack compatibility is later approved, replace or validate it against the target Naga/WGSL parser and actual 1.20.1 shader sources.
12. **Follow-up checks:** Test multiline declarations, comments, nested scopes, attributes, duplicate names, identifiers sharing prefixes, newline variants and missing section behavior.
13. **RustChunk implementation mapping:** Optional shader-pack module composer, isolated from core Vanilla shaders.
14. **Evidence required before adoption:** Parser-backed rewrite tests, collision fixtures and compile validation against supported shader packs.
15. **Completion state:** COMPLETE_STATIC

## 0628 — `crates/horizon-client-render/src/gfx/world_post.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0b6c818e3065315a42ed529000236426870bfd7b`
3. **Size:** 39,255 bytes
4. **Coverage:** Ranges 1–400, 401–800 and 801–970; contiguous through EOF (970 logical lines).
5. **Purpose:** Manages world post-processing targets and passes, including resolution scaling, FXAA/TAA history, sharpening and fallback when render-target allocation fails.
6. **Dependencies / cross-references:** `wgpu` textures/views/samplers and render pipelines; camera matrices and jitter; history buffers; HDR and shader-pack state; renderer scale and device texture limits.
7. **Implementation / logic:** Chooses scaled target sizes within device limits; creates/resizes world color/depth/history resources; applies antialiasing and temporal history reprojection; derives jitter from a deterministic low-discrepancy sequence; resets history on selected scene/pack changes; reduces scale and retries after allocation failure.
8. **Findings:** Complex stateful GPU resource lifecycle with several target formats and histories. TAA reprojection is based on camera history and may not fully account for independently moving geometry; ghosting/edge behavior requires real image tests. Allocation fallback and 8192 limits are version/device-specific. Tests in source were not run.
9. **RustChunk relevance:** Post-processing can improve final image quality but should remain behind a stable basic renderer; not a prerequisite for first launch.
10. **Decision:** Primary: Adaptable; Qualifiers: Renderer-core-later, GPU-memory-sensitive, Version-specific; Reason: render-target scaling and temporal post-process architecture are reusable, but formats, jitter and history rules require target-version redesign.
11. **Target-version implications:** BLOCKED pending 1.20.1 post-process reference behavior, selected `wgpu` version, Android texture limits and HDR format decisions.
12. **Follow-up checks:** Trace every target creation/destruction path; test resize/minimized windows, allocation failure, history invalidation, camera cuts, dynamic geometry, depth reprojection, TAA ghosting and memory peaks.
13. **RustChunk implementation mapping:** Future post-processing subsystem after a correct direct-render baseline.
14. **Evidence required before adoption:** 1.20.1 reference comparison, target lifecycle tests, GPU image-difference fixtures and memory/frame-time captures on Galaxy-class hardware.
15. **Completion state:** COMPLETE_STATIC

## 0629 — `crates/horizon-client-render/src/gfx/world_primitives.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f893d02ff0e452318d8fadf5f7cbef9e154b55c8`
3. **Size:** 3,128 bytes
4. **Coverage:** Single complete read through EOF (77 logical lines).
5. **Purpose:** WGSL vertex/fragment stages for simple world-space quads and screen-width line primitives.
6. **Dependencies / cross-references:** World primitive vertex layout; camera-relative and jittered view-projection uniforms; entity/lightmap atlas and frame color encoding.
7. **Implementation / logic:** Transforms quad vertices into clip space; samples atlas textures; draws beam-like quads with light values encoded in packed color; expands line primitives in pixel space and decodes packed ARGB colors.
8. **Findings:** Line expansion relies on usable direction and screen-size inputs; degenerate endpoints or zero/invalid viewport dimensions could make normalization or pixel conversion unstable. Exact depth/jitter and packed-light meanings are pipeline contracts outside this shader.
9. **RustChunk relevance:** Useful for selection outlines, beams or debug/world overlays, but ancillary to the minimum renderer.
10. **Decision:** Primary: Adaptable; Qualifiers: Shader-coupled, Renderer-utility, Version-specific; Reason: simple primitives are portable, while vertex ABI, light encoding and clip-space conventions are Starling-specific.
11. **Target-version implications:** BLOCKED pending RustChunk world primitive vertex ABI, 1.20.1 overlay semantics and depth convention.
12. **Follow-up checks:** Validate zero-length lines, viewport resize/zero dimensions, near-plane clipping, camera jitter, winding, color packing and depth behavior.
13. **RustChunk implementation mapping:** Optional line/quad overlay pass after world geometry.
14. **Evidence required before adoption:** WGSL validation, deterministic geometry fixtures and GPU image comparisons for degenerate and boundary cases.
15. **Completion state:** COMPLETE_STATIC

## 0630 — `crates/horizon-client-render/src/gfx/world_text.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `cbe1f8e8171827f896f4aa5278788155aa504744`
3. **Size:** 8,720 bytes
4. **Coverage:** Single complete read through EOF (219 logical lines).
5. **Purpose:** Creates and draws the native world-text GPU pipeline, with alpha blending and the renderer's text vertex layout.
6. **Dependencies / cross-references:** `wgpu`; HUD/text atlas and vertex definitions; world projection and depth state; pack text shader and related text pipeline consumers.
7. **Implementation / logic:** Creates shader/pipeline and bind resources for world text; configures alpha blending, back-face culling and depth behavior; separates native and resource-pack shader routes.
8. **Findings:** Pipeline state is coupled to Starling's text geometry and depth conventions. Depth writes combined with translucent text can affect later fragments depending on draw order; the caller's ordering is part of correctness. Embedded GPU tests were not run.
9. **RustChunk relevance:** World labels/text are useful but can be deferred until terrain and entities render reliably.
10. **Decision:** Primary: Adaptable; Qualifiers: Renderer-feature, Depth-order-sensitive, Version-specific; Reason: native world text is a reusable renderer feature, but its projection, depth and shader interfaces need 1.20.1 parity.
11. **Target-version implications:** BLOCKED pending 1.20.1 world-text geometry, depth-write policy and target atlas behavior.
12. **Follow-up checks:** Trace all callers and compare translucent ordering, occlusion, back-face visibility, depth writes and pack override behavior.
13. **RustChunk implementation mapping:** Candidate world-label/text pass after basic world rendering.
14. **Evidence required before adoption:** 1.20.1 behavior fixtures, depth ordering cases and GPU screenshots across overlapping world text.
15. **Completion state:** COMPLETE_STATIC

## 0631 — `crates/horizon-client-render/src/graphics_preset.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `16d98f5d389d80c142150c354ac2ea2ad28a2535`
3. **Size:** 5,819 bytes
4. **Coverage:** Single complete read through EOF (169 logical lines).
5. **Purpose:** Defines named graphics presets and applies groups of Vanilla and Horizon rendering options.
6. **Dependencies / cross-references:** `Settings`; `Preset` and `graphics_style`/`graphics_ui`; render distance, clouds, particles, LOD, culling, resolution, shadows and cache options.
7. **Implementation / logic:** Maps preset selection to a collection of render and performance settings, including a lower-resolution/full-performance mode and higher-quality modes; explicit user changes can move the selection to Custom.
8. **Findings:** Preset contents include many Horizon-only options and 26.3-era settings and defaults. Applying a preset is a bulk settings mutation, not evidence that every option is supported on Android; persistence and capability gating belong to the surrounding settings shell.
9. **RustChunk relevance:** Useful later as a user-facing configuration feature, but not required for first startup.
10. **Decision:** Primary: Adaptable; Qualifiers: Settings-layer, Version-specific, Device-policy; Reason: preset-driven settings are transferable, but all values and available controls must be re-derived for 1.20.1 and the target device.
11. **Target-version implications:** BLOCKED until RustChunk's actual 1.20.1 settings schema, supported renderer features and low-memory policy are decided.
12. **Follow-up checks:** Check every preset field against settings serialization, capability gates, user overrides and preset/custom transitions; ensure unsupported options do not break startup.
13. **RustChunk implementation mapping:** Future settings preset layer, separate from renderer startup.
14. **Evidence required before adoption:** 1.20.1 option mapping, round-trip settings tests and performance/memory measurements before assigning device-specific defaults.
15. **Completion state:** COMPLETE_STATIC

## 0632 — `crates/horizon-client-render/src/graphics_style.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `da83d9e9250e14d77253a72f5b4ad7aeaac57586`
3. **Size:** 14,443 bytes
4. **Coverage:** Ranges 1–400 and 401–434; contiguous through EOF (434 logical lines).
5. **Purpose:** Draws the visual style and reusable controls for Horizon's graphics settings screen.
6. **Dependencies / cross-references:** `menu_style::SettingsColours`; HUD drawing primitives; text, clipping, scrolling labels, slider/cycler and checkbox layout; `hud_kit::fit`.
7. **Implementation / logic:** Defines cost categories and palette-based colors, transparent panels, groups, rows, buttons, checkboxes, sliders, cyclers, focus rings and scrolling labels; uses a centralized settings palette.
8. **Findings:** Style is coupled to Horizon's `menu_style` and GUI pixel dimensions. It deliberately sits outside vanilla display lists, so replacing it wholesale would risk changing the game's own HUD rather than only the settings overlay.
9. **RustChunk relevance:** Potentially useful for a custom RustChunk settings screen; not a gameplay dependency.
10. **Decision:** Primary: Adaptable; Qualifiers: UI-only, Theme-coupled, Version-specific; Reason: centralized palette and reusable control drawing are portable patterns, but the menu theme and sizes should be rebuilt for RustChunk.
11. **Target-version implications:** BLOCKED pending RustChunk UI framework, menu design and localization decisions.
12. **Follow-up checks:** Check contrast, scale, clipping, controller focus, disabled controls, high-DPI and small-screen layouts; verify palette fallback and theme lifecycle.
13. **RustChunk implementation mapping:** Optional custom graphics-settings UI theme, isolated from vanilla HUD rendering.
14. **Evidence required before adoption:** UI screenshots at device resolutions, accessibility/contrast checks and input-navigation tests.
15. **Completion state:** COMPLETE_STATIC

## 0633 — `crates/horizon-client-render/src/graphics_ui.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8eb2c4880ccac8f26357bb4308635214770b55c9`
3. **Size:** 137,081 bytes
4. **Coverage:** Ranges 1–400, 401–800, 801–1200, 1201–1600, 1601–2000, 2001–2400, 2401–2800 and 2801–3214; contiguous through EOF (3,214 logical lines).
5. **Purpose:** Implements Horizon's graphics options screen, including pages, groups, search, labels, sliders, toggles, keyboard/controller input, preset behavior and HDR/capability-dependent controls.
6. **Dependencies / cross-references:** `graphics_preset.rs`; `graphics_style.rs`; Settings serialization; renderer capability/output reporting; localization; GUI/HUD layout; undo and screen navigation.
7. **Implementation / logic:** Builds the options catalogue and page/group layout; renders setting rows; routes click, keyboard and controller changes; gates options on device/backend support; tracks custom presets and undo state; handles HDR modes, output reports and calibration navigation.
8. **Findings:** Very large, highly coupled settings UI with many 26.3-specific and Horizon-only features. Visibility and blocked-state logic depends on runtime capability reports; saved unsupported settings may display as Off while retaining stored values. Localization keys and input geometry are covered by source tests but were not run.
9. **RustChunk relevance:** A usable options screen is important eventually, but this full feature set is not necessary to get the first Vanilla 1.20.1 frame on Android.
10. **Decision:** Primary: Rewrite required; Qualifiers: Large UI subsystem, Version-specific, Capability-sensitive; Reason: the existing screen targets a newer game and a custom Horizon settings model, so porting it verbatim would import unrelated settings and assumptions.
11. **Target-version implications:** BLOCKED until RustChunk has its own 1.20.1 settings types, Android capability model, navigation shell and localization contract.
12. **Follow-up checks:** Extract only the required options; audit every setting against 1.20.1; test unsupported capabilities, HDR absent/present, undo, focus/keyboard/controller, search, slider boundaries, presets and translation fallback.
13. **RustChunk implementation mapping:** Future RustChunk graphics/settings screen; rebuild around a minimal Android-first feature set.
14. **Evidence required before adoption:** 1.20.1 options inventory, capability matrix, locale resources, UI interaction fixtures and device screenshots.
15. **Completion state:** COMPLETE_STATIC

## 0634 — `crates/horizon-client-render/src/graphics_ui_hdr_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f275382d612ab65ab9c0f3c393bf00df554177c6`
3. **Size:** 15,261 bytes
4. **Coverage:** Single complete read through EOF (380 logical lines).
5. **Purpose:** Test-only coverage of HDR settings UI against device output capability reports, per-window HDR state, calibration and undo.
6. **Dependencies / cross-references:** `graphics_ui.rs`; `EffectiveOutput`; wgpu format/capability representations; settings and calibration screen state.
7. **Implementation / logic:** Constructs fake output reports and tests HDR Auto/On/Off transitions, unsupported 16-bit frame behavior, pack-owned lighting restrictions, per-window display reports, slider gating, calibration actions and the rule that undo does not restore a failed HDR-start hold.
8. **Findings:** Test source only; some assertions exercise platform/display semantics but no GPU or window test was run here. Coverage is tied to current HDR settings and renderer API.
9. **RustChunk relevance:** Not needed for initial Vanilla launch; it documents how a future HDR settings feature could be tested.
10. **Decision:** Primary: Unnecessary; Qualifiers: Test-only, HDR-specific, Capability-fixture; Reason: this is a regression test module, not runtime implementation.
11. **Target-version implications:** Do not port until RustChunk defines an HDR target; adapt tests to actual supported Android formats and display APIs.
12. **Follow-up checks:** Recreate tests for unsupported format, output changes, per-window report, Auto values, failed start, undo and calibration route if HDR is approved.
13. **RustChunk implementation mapping:** Future HDR options regression suite.
14. **Evidence required before adoption:** Actual Android HDR capability/device matrix, deterministic output-report fixtures and UI interaction results.
15. **Completion state:** COMPLETE_STATIC

## 0635 — `crates/horizon-client-render/src/hdr.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4e4e971c53353d6416610f294acc286c52473841`
3. **Size:** 18,817 bytes
4. **Coverage:** Single complete read through EOF (395 logical lines).
5. **Purpose:** WGSL HDR output and tone-mapping shader for HDR10/PQ and scRGB, including black-level lift, display calibration, HUD composition and screenshot conversion.
6. **Dependencies / cross-references:** `hdr_calibration.rs`; `hdr_light.wgsl`; frame/world/coverage/HUD textures; BT.709-to-BT.2020 matrix; PQ/ST 2084; HDR swapchain formats and screenshot paths.
7. **Implementation / logic:** Converts rendered frame data to linear light; detects surviving world pixels and marked light sources; applies calibrated paper white/peak/black levels; supports HDR10 PQ and scRGB output; composes layered HUD; applies tone curve and optional deterministic 10-bit dithering; produces SDR screenshot output.
8. **Findings:** Color science, precision, frame alpha marking, layer coverage and swapchain format are tightly coupled. Small differences in transfer functions, matrix coefficients or mark quantization can produce visible or unsafe luminance errors. PC HDR output paths do not imply Android HDR support. Embedded source comments attribute the PC implementation; no shader validation was run.
9. **RustChunk relevance:** Not a first-milestone requirement; baseline SDR rendering should work before considering HDR.
10. **Decision:** Primary: Unnecessary; Qualifiers: Advanced-display, Platform-specific, Shader-critical; Reason: HDR10/scRGB output and calibration are optional PC-oriented features outside the initial Android Vanilla path.
11. **Target-version implications:** BLOCKED unless the Android device/backend exposes a usable HDR swapchain and 1.20.1 output behavior is verified.
12. **Follow-up checks:** Validate transfer functions, color matrices, max luminance/black lift, alpha-mark precision, UI composition, dither endpoints, screenshot tone curve, format negotiation and device capabilities.
13. **RustChunk implementation mapping:** Optional HDR output pipeline, isolated behind runtime capability gates.
14. **Evidence required before adoption:** Shader compiler validation, reference color patches, measured luminance/color output and Android backend capability evidence.
15. **Completion state:** COMPLETE_STATIC

## 0636 — `crates/horizon-client-render/src/hdr_calibration.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `05968d3cb63747f0b1fefedc8a18e8d385edb474`
3. **Size:** 21,413 bytes
4. **Coverage:** Ranges 1–400 and 401–581; contiguous through EOF (581 logical lines).
5. **Purpose:** Implements the three-stage full-screen HDR calibration interface for black level, peak brightness and paper white.
6. **Dependencies / cross-references:** `hdr.wgsl` calibration pictures; `Settings`; `EffectiveOutput` display report; font/HUD drawing and UI input; wgpu/window fullscreen state.
7. **Implementation / logic:** Initializes calibration from saved settings and display reports; provides quantized sliders for black, peak and paper-white nits; draws test pictures and control band; supports mouse drag and keyboard navigation; writes settings only on Save and preserves Auto values when unchanged.
8. **Findings:** Behavior assumes the renderer/display report is trustworthy and that switching fullscreen can later restore the prior window state. Values and nits scales are bound to PC HDR output conventions. Tests cover step ranges, saved values, layout and window restoration but were not run.
9. **RustChunk relevance:** Not relevant to the initial Android SDR launch; only a reference if a supported HDR path exists.
10. **Decision:** Primary: Unnecessary; Qualifiers: Display-calibration, PC-window-specific, HDR-only; Reason: this calibration flow has no role without the platform HDR output path.
11. **Target-version implications:** Do not port until Android HDR output, reliable display peak reporting and a window/surface lifecycle model exist.
12. **Follow-up checks:** Check display report trust, Auto retention, cancel/save separation, fullscreen restoration, very small GUI sizes and exact slider endpoints.
13. **RustChunk implementation mapping:** Optional HDR calibration page if platform support is proved.
14. **Evidence required before adoption:** Android display luminance/capability APIs, measured device behavior and UI lifecycle tests.
15. **Completion state:** COMPLETE_STATIC

## 0637 — `crates/horizon-client-render/src/hdr_light.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a8a70aa7289725334e7510d04310992d7377a1e0`
3. **Size:** 4,504 bytes
4. **Coverage:** Single complete read through EOF (96 logical lines).
5. **Purpose:** Shared WGSL functions for converting gamma-space frame colors, decoding HDR marks and computing light-source/surface lighting gains.
6. **Dependencies / cross-references:** `hdr.wgsl`; `hdr_stats.wgsl`; terrain/entity shaders' HDR mark alpha; linear versus compatibility frame mode and shader-pack frame contract.
7. **Implementation / logic:** Provides gamma/linear conversions, mark quantization and HDR light-source/surface gains; separates lifted tiers and optional easing/tone-curve behavior; returns both light color and whether the pixel was lifted.
8. **Findings:** Correctness depends on mark alpha bands and exact coordination with terrain/entity writers and HDR output shader; comments describe compatibility with a specific pack shader API. It is not a standalone shader and no runtime shader validation was performed.
9. **RustChunk relevance:** Not a baseline renderer dependency; only belongs to an optional HDR implementation.
10. **Decision:** Primary: Unnecessary; Qualifiers: HDR-only, Shader-contract-coupled, Version-specific; Reason: these helpers implement Starling's optional HDR lighting conventions.
11. **Target-version implications:** Do not port independently; only revisit together with a fully specified target HDR frame-mark ABI.
12. **Follow-up checks:** Verify quantization, tier boundaries, alpha range, gamma exponent, no-lift clipping and parity between compatibility and float frames.
13. **RustChunk implementation mapping:** Shared helper for a future HDR shader suite, not a Vanilla render stage.
14. **Evidence required before adoption:** Cross-shader contract tests, numeric reference vectors and GPU output captures.
15. **Completion state:** COMPLETE_STATIC

## 0638 — `crates/horizon-client-render/src/hdr_stats.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f4ca3aaf9dc9d329db269a2657efed6504339e59`
3. **Size:** 3,127 bytes
4. **Coverage:** Single complete read through EOF (73 logical lines).
5. **Purpose:** Computes per-sprite brightness thresholds and opacity flags for HDR light-source classification.
6. **Dependencies / cross-references:** `hdr_light.wgsl`/`hdr.wgsl`; sprite texture arrays; per-array layer index and brightness threshold uniform values.
7. **Implementation / logic:** Scans every texel of each sprite layer across up to eight arrays; computes min/max linear brightness over opaque texels and emits per-sprite thresholds plus an opaque marker.
8. **Findings:** The fragment work scales with sprite pixel area times the number of layers. Array selection falls through to the last bound array for unmatched indices, so producer limits must match the eight-array layout; identical dimensions across arrays are assumed. No GPU profiling or shader validation was done.
9. **RustChunk relevance:** Only relevant to the optional HDR pipeline; not needed to show the Vanilla world.
10. **Decision:** Primary: Unnecessary; Qualifiers: HDR-only, GPU-workload, Array-layout-coupled; Reason: this is an HDR asset-analysis pass outside the first playable baseline.
11. **Target-version implications:** Do not port until the target renderer's sprite-array strategy and HDR asset classification are specified.
12. **Follow-up checks:** Check array index bounds, texture dimensions, all-transparent sprites, very large atlases, scan cost and resource limits.
13. **RustChunk implementation mapping:** Optional sprite HDR classification compute/fragment pass.
14. **Evidence required before adoption:** GPU workload measurements, array-boundary fixtures and verified HDR light-source expectations.
15. **Completion state:** COMPLETE_STATIC

## 0639 — `crates/horizon-client-render/src/hud.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c9067069a80caad5b46008d430518764ede1456c`
3. **Size:** 6,565 bytes
4. **Coverage:** Single complete read through EOF (140 logical lines).
5. **Purpose:** WGSL HUD shader for atlas sprites, text/item glint, crosshair, vignette, CIT glints and End portal composition.
6. **Dependencies / cross-references:** `HudRenderer`; `HudUniform`; HUD atlas/sampler bindings; CIT texture arrays; vanilla glint and portal resources.
7. **Implementation / logic:** Transforms GUI vertices into clip coordinates; samples atlas and glint textures; handles alpha discard and optional tinting; samples CIT layer slots and blends portal layers using fixed colors and time inputs.
8. **Findings:** Binding numbers, packed UV ranges and vertex color semantics form a strict CPU/GPU ABI. Slot index is decoded from normalized red byte and assumes at most 256 slots. Portal and CIT features are version/mod-specific; no shader validation was run.
9. **RustChunk relevance:** HUD rendering is a core game feature, but this combined shader includes many optional mod and title-screen paths and should not be ported wholesale.
10. **Decision:** Primary: Rewrite required; Qualifiers: HUD-core-plus-optional, Shader-ABI, Version-specific; Reason: the shader mixes essential GUI drawing with CIT glint and End portal support under Starling's new vertex/binding layout.
11. **Target-version implications:** BLOCKED until RustChunk's 1.20.1 HUD vertex format, atlas and shader interfaces are defined.
12. **Follow-up checks:** Separate base atlas/HUD sampling from glint, portal and mod paths; verify UV ranges, alpha thresholds, depth, blending, slot bounds, texture arrays and GLES shader translation.
13. **RustChunk implementation mapping:** Rebuilt base HUD shader plus isolated optional glint/portal variants.
14. **Evidence required before adoption:** 1.20.1 HUD rendering reference, bind-group layouts, shader compilation and GPU pixel fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0640 — `crates/horizon-client-render/src/hud/animate.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `3cec883b042c2a9e19cf35a88240525fc7420b5f`
3. **Size:** 2,435 bytes
4. **Coverage:** Single complete read through EOF (61 logical lines).
5. **Purpose:** Updates animated GUI atlas sprite rectangles at frame/tick changes, including interpolated mcmeta or Polytone animation modes.
6. **Dependencies / cross-references:** `HudRenderer` sprite-animation records; `SpriteAnimator`; texture rectangle metadata; texture uploads and wgpu command encoder.
7. **Implementation / logic:** Computes the animation state for each sprite; skips unchanged frame/next/blend tuples; resizes selected frames; optionally blends current and next pixel arrays; uploads only the affected atlas rectangle.
8. **Findings:** Correctness depends on `blend.millis` remaining within 0..1000 and on rectangle coordinates/extent matching the atlas texture. Animation state and Polytone mode inputs are from a newer resource pipeline. No runtime upload test was run.
9. **RustChunk relevance:** Animated GUI sprites matter to menu/HUD fidelity, but can follow initial static atlas rendering.
10. **Decision:** Primary: Adaptable; Qualifiers: GUI-resource, Animation-state-coupled, Mod-extension; Reason: frame-delta uploads and interpolation are reusable; animation metadata and mode selection need 1.20.1 behavior.
11. **Target-version implications:** BLOCKED pending 1.20.1 GUI sprite animation rules and RustChunk atlas/texture upload design.
12. **Follow-up checks:** Verify frame bounds, interpolated pixel count, millis endpoints, atlas rectangle rounding, resize behavior and resource reload/lifecycle.
13. **RustChunk implementation mapping:** Future animated GUI atlas updater after static texture uploads.
14. **Evidence required before adoption:** Deterministic animation fixtures for mcmeta, interpolation, resource reload and GPU rectangle upload.
15. **Completion state:** COMPLETE_STATIC

## 0641 — `crates/horizon-client-render/src/hud/cit_glint.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b0754829398448b949906c9567c00da3f28d0064`
3. **Size:** 23,485 bytes
4. **Coverage:** Ranges 1–400 and 401–576; contiguous through EOF (576 logical lines).
5. **Purpose:** Loads and renders OptiFine CIT enchantment glint textures for GUI items with per-layer UV motion, color/intensity and blend modes.
6. **Dependencies / cross-references:** `horizon_optifine::cit`; HUD atlas and vertex format; wgpu texture arrays, samplers, blend states and pipeline; CIT texture resource loader.
7. **Implementation / logic:** Loads up to 256 glint layers; bounds shared dimensions to 1024 per side and a 64 MiB image budget by resizing; stores per-rule slots and blend pipeline mapping; uploads a texture array; computes scrolling/rotation UVs and vertex slot/intensity encoding.
8. **Findings:** Feature is mod-specific and resource-heavy. Actual GPU array depth may further limit slots; layers beyond the supported count are dropped. UV slot encoding, texture-array padding for OpenGL and texture dimension/budget assumptions require driver-specific validation. Unit tests exist but were not run.
9. **RustChunk relevance:** Not required for first Vanilla gameplay; a later compatibility feature only.
10. **Decision:** Primary: Unnecessary; Qualifiers: Mod-compatibility, GPU-memory-bounded, API-specific; Reason: OptiFine CIT glint is optional compatibility behavior.
11. **Target-version implications:** Do not port until OptiFine/CIT support is approved and Android texture-array support is measured.
12. **Follow-up checks:** Check max array layers, OpenGL padding, texture upload size, u8 slot bounds, blend factors, resource failures and memory budget.
13. **RustChunk implementation mapping:** Optional CIT item-glint subsystem separated from base HUD.
14. **Evidence required before adoption:** Mod fixtures, GPU array capability matrix, blend pixel tests and target-device memory captures.
15. **Completion state:** COMPLETE_STATIC

## 0642 — `crates/horizon-client-render/src/hud/coverage_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5126a471d0853cde78f127e12530d6478d6b3539`
3. **Size:** 15,488 bytes
4. **Coverage:** Ranges 1–400 and 401–455; contiguous through EOF (455 logical lines).
5. **Purpose:** GPU integration tests for HUD coverage masks, blend preservation, discard/depth behavior, picture resource release and pack-text fragment output handling.
6. **Dependencies / cross-references:** `HudRenderer`; `hud_coverage`; wgpu test adapter/device; CIT glints; core shader/Naga parser; screenshot/coverage textures and readback.
7. **Implementation / logic:** Builds offscreen GPU scenes; compares coverage-enabled and ordinary color output; checks alpha coverage for multiple blend types and depth order; verifies weak picture references release and malformed text shader outputs are rejected.
8. **Findings:** Test-only and GPU/backend dependent; can skip when adapter lacks independent blending or R8 render support. Source tests may block on GPU readback but have no runtime result here. No tests were executed.
9. **RustChunk relevance:** Provides useful future verification strategy, not production implementation.
10. **Decision:** Primary: Unnecessary; Qualifiers: Test-only, GPU-dependent, Coverage-regression; Reason: this file is exclusively a test harness.
11. **Target-version implications:** Recreate only after RustChunk's HUD blending/coverage architecture exists and Android GPU capabilities are known.
12. **Follow-up checks:** Ensure tests distinguish skip from failure; cover all blend paths, discard, depth, shader outputs and weak resource cleanup on each backend.
13. **RustChunk implementation mapping:** Future HUD GPU regression suite.
14. **Evidence required before adoption:** CI results on Vulkan/GLES Android devices, readback fixtures and backend capability matrix.
15. **Completion state:** COMPLETE_STATIC

## 0643 — `crates/horizon-client-render/src/hud/gui_sprite.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9fe0466d9de7f9ad1a5885a09afda65858ab767c`
3. **Size:** 1,707 bytes
4. **Coverage:** Single complete read through EOF (41 logical lines).
5. **Purpose:** Resolves inline GUI atlas sprite identifiers and returns the missing-sprite fallback when appropriate.
6. **Dependencies / cross-references:** `HudAtlas.sprites`; `MISSING_SPRITE`; inline text objects; atlas namespace/key conventions.
7. **Implementation / logic:** Normalizes `minecraft:` and other namespaces to `gui/sprites/...`; searches the chosen atlas-specific and fallback keys; returns the configured missing sprite where no key exists.
8. **Findings:** Namespace and atlas path mapping is a contract with the atlas builder and 1.20.1 text inline-object parser. Missing fallback only works if atlas construction guarantees that sprite exists.
9. **RustChunk relevance:** Inline sprites and missing-texture fallback are useful HUD/text functionality.
10. **Decision:** Primary: Adaptable; Qualifiers: Resource-lookup, Atlas-contract, Version-specific; Reason: lookup precedence and namespacing are portable, but path conventions must match 1.20.1.
11. **Target-version implications:** BLOCKED until RustChunk's atlas key rules and inline text object model are defined.
12. **Follow-up checks:** Test minecraft/default namespace, foreign namespace, atlas order, missing entry, alias collisions and malformed IDs.
13. **RustChunk implementation mapping:** Candidate inline GUI sprite lookup.
14. **Evidence required before adoption:** Resource pack fixtures with aliases, multiple namespaces and missing-sprite fallback.
15. **Completion state:** COMPLETE_STATIC

## 0644 — `crates/horizon-client-render/src/hud/menu_pictures.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `039d8c08a6886a6a723f441381bd6ef847cf750d`
3. **Size:** 1,969 bytes
4. **Coverage:** Single complete read through EOF (48 logical lines).
5. **Purpose:** Identifies menu textures that remain standalone pictures rather than being packed into the GUI atlas.
6. **Dependencies / cross-references:** Resource path parser; GUI atlas builder; title panorama and world-preset menu image consumers.
7. **Implementation / logic:** Parses namespaced asset texture paths and leaves selected panorama faces and Isles preset image in the atlas while excluding other title-background and preset pictures for on-demand drawing.
8. **Findings:** Hard-coded exceptions encode assumptions about which resources the menu or atlas loads. A path change in 1.20.1 or a mod namespace may alter classification; tests cover several examples only and were not run.
9. **RustChunk relevance:** Useful menu memory optimization but not needed for gameplay.
10. **Decision:** Primary: Adaptable; Qualifiers: Menu-resource, Hard-coded-policy, Version-specific; Reason: excluding large standalone menu images from the shared atlas is a useful memory pattern, but the allowlist must be re-derived.
11. **Target-version implications:** BLOCKED pending target-version resource paths and RustChunk atlas memory policy.
12. **Follow-up checks:** Test base and mod namespaces, added/removed panorama faces, preset images and duplicate atlas registrations.
13. **RustChunk implementation mapping:** Optional lazy menu-picture resource classifier.
14. **Evidence required before adoption:** 1.20.1 resource manifest, atlas-size comparison and menu image lifetime/memory tests.
15. **Completion state:** COMPLETE_STATIC

## 0645 — `crates/horizon-client-render/src/hud/model_reducing.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e8852a57ec2576f266220cbd4ce72ea92b95316f`
3. **Size:** 4,377 bytes
4. **Coverage:** Single complete read through EOF (107 logical lines).
5. **Purpose:** Reduces eligible model sprite texture resolution when the shared HUD atlas cannot otherwise fit within its size limit.
6. **Dependencies / cross-references:** `HudAtlas::layout`; `PackedImage`; GUI sizes; atlas source alias detection; bitmap font texture list; resource pack roots.
7. **Implementation / logic:** Classifies model sprites as reducible while protecting GUI/font/bordered/runtime-slot images; drops extra CIT textures as an earlier fallback; halves selected model images until packing succeeds while retaining original logical GUI dimensions.
8. **Findings:** Resolution fallback changes image quality and relies on correct source/alias classification. Multiplication and pixel indexing assume dimensions and RGBA payloads are consistent; malformed or extreme dimensions need bounds checks. Font and UI protection is important to avoid corrupting readable text.
9. **RustChunk relevance:** Memory management is particularly relevant to Android, but image quality and atlas stability must be considered.
10. **Decision:** Primary: Adaptable; Qualifiers: Android-memory-relevant, Quality-fallback, Resource-pack-sensitive; Reason: progressive texture reduction can help constrained devices, but exact classification and filtering policy must be redesigned.
11. **Target-version implications:** BLOCKED pending RustChunk atlas limit, image decoder bounds and target-device memory budget.
12. **Follow-up checks:** Validate RGBA payload length, integer allocation arithmetic, minimum 16-texel rule, namespace aliases, fonts/borders protection and repeated reduction termination.
13. **RustChunk implementation mapping:** Possible low-memory resource atlas fallback after normal loading is stable.
14. **Evidence required before adoption:** Malformed-image fixtures, atlas packing boundary tests and measured peak memory on the target Android device.
15. **Completion state:** COMPLETE_STATIC

## 0646 — `crates/horizon-client-render/src/hud/pack_text.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `df980363ba5d6d660ceaccb5e60c4c8b5dfeaaaa`
3. **Size:** 15,226 bytes
4. **Coverage:** Single complete read through EOF (374 logical lines).
5. **Purpose:** Loads, translates and draws resource-pack core text shaders on GUI/world text, bridging vanilla-style vertex/uniform inputs to the pack shader.
6. **Dependencies / cross-references:** `core_shader::translate_core`; WGSL/Naga modules; `Glue`; `HudBatch/HudVertex`; standard uniform blocks; atlas sampler and coverage pipeline.
7. **Implementation / logic:** Loads changed vertex/fragment stages over defaults; resolves includes; translates via the core shader bridge; creates a pipeline and binds four fixed-offset uniform blocks and atlas samplers; prepares uniforms and splits draw ranges into text/non-text runs.
8. **Findings:** Fixed block offsets/sizes, GL-to-wgpu depth conversion and six-vertex-to-four-corner index mapping are strict compatibility contracts. Shader compilation errors are caught and pack text is dropped rather than wrapped. This is a shader-pack path; tests were not run.
9. **RustChunk relevance:** Vanilla text rendering is important, but resource-pack core shader translation is optional and should not gate the initial HUD.
10. **Decision:** Primary: Unnecessary; Qualifiers: Resource-pack-specific, Shader-translation, GPU-ABI; Reason: this is the compatibility bridge for custom pack text shaders.
11. **Target-version implications:** Do not port to the Vanilla core path; consider only after resource-pack shader compatibility becomes a distinct milestone.
12. **Follow-up checks:** Verify std140 offsets/alignment, sampler declarations, include resolution/namespace precedence, vertex ID mapping, no-color fragment outputs and GPU validation failure handling.
13. **RustChunk implementation mapping:** Optional resource-pack GUI text shader adapter.
14. **Evidence required before adoption:** Known pack fixtures, translation conformance tests and Vulkan/GLES pipeline validation.
15. **Completion state:** COMPLETE_STATIC

## 0647 — `crates/horizon-client-render/src/hud/pictures.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c06ce89562b865eda0f6ca3a12918366df231f70`
3. **Size:** 7,559 bytes
4. **Coverage:** Single complete read through EOF (220 logical lines).
5. **Purpose:** Loads standalone GUI pictures lazily and keeps decoded pixels and GPU textures only while a screen/frame references them.
6. **Dependencies / cross-references:** `ResourceSource`; PNG/texture decoder; `TextureFlags` metadata; `HudBatch`; `HudRenderer`; wgpu textures, sampler and bind groups.
7. **Implementation / logic:** Uses weak-reference entries in a cache across pack/default roots; draws a picture as an ordered blend run; prepares per-picture texture/bind-group on demand; removes GPU cache entries when batches stop referencing them; skips textures over device dimension limits.
8. **Findings:** Missing resources are stored as `None` in the cache and therefore negatively cached for the cache lifetime; this is only safe if resource roots are immutable during that lifetime. GPU texture creation silently skips oversized images, so caller behavior on missing draw needs to be explicit. Exact pixel payload size relies on decoder correctness.
9. **RustChunk relevance:** Lazy menu/HUD image loading is useful for constrained Android memory and avoids inflating the shared atlas.
10. **Decision:** Primary: Adaptable; Qualifiers: Lazy-resource, Weak-cache, GPU-limit-sensitive; Reason: lifetime and lazy upload design are reusable, but reload/invalidation and dimension policy must be aligned with RustChunk.
11. **Target-version implications:** BLOCKED pending resource reload model, Android GPU dimension limits and target image decoder.
12. **Follow-up checks:** Test negative-cache invalidation after pack reload, weak-reference release, missing/oversized images, upload errors, duplicate IDs and ordered blend runs.
13. **RustChunk implementation mapping:** Potential lazy GUI picture service, separated from atlas packing.
14. **Evidence required before adoption:** Resource reload tests, GPU resource lifetime checks and memory measurements on Android.
15. **Completion state:** COMPLETE_STATIC

## 0648 — `crates/horizon-client-render/src/hud/pictures/tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4feaaa3242ee48822164c3956c178cbfd1d73cd4`
3. **Size:** 3,878 bytes
4. **Coverage:** Single complete read through EOF (110 logical lines).
5. **Purpose:** Tests lazy picture loading, weak-reference sharing/release, pack-over-default precedence and exclusion of large menu pictures from the startup atlas.
6. **Dependencies / cross-references:** `pictures::Cache`; `HudAtlas`; filesystem temp roots; PNG encoder and texture metadata.
7. **Implementation / logic:** Creates test PNGs and metadata; verifies decoded picture cache shares live Arc values, releases them after the last strong reference, then loads an overriding resource pack copy; daily ignored test checks startup atlas dimensions despite large menu pictures.
8. **Findings:** Test-only. One atlas-size test is marked daily/ignored. No test was run; filesystem behavior and cache timing are only source-level evidence.
9. **RustChunk relevance:** Useful test patterns for Android memory/lifecycle work, not runtime code.
10. **Decision:** Primary: Unnecessary; Qualifiers: Test-only, Resource-lifecycle; Reason: this module only validates GUI picture cache behavior.
11. **Target-version implications:** Recreate when RustChunk has its own resource source and lazy image cache.
12. **Follow-up checks:** Exercise pack replacement/invalidation, file cleanup on failure, ignored-test policy and atlas-size regression.
13. **RustChunk implementation mapping:** Future lazy-picture cache tests.
14. **Evidence required before adoption:** Executed unit tests on filesystem and Android asset-backed resource sources.
15. **Completion state:** COMPLETE_STATIC

## 0649 — `crates/horizon-client-render/src/hud/sprite_modifiers.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0d4fefbbc2717f68ca2fafcc9491692b192383a9`
3. **Size:** 11,488 bytes
4. **Coverage:** Single complete read through EOF (325 logical lines).
5. **Purpose:** Applies Polytone screen-sprite modifiers to GUI sprites, including texture replacement, movement, resize, recolor, UV edits and overlays.
6. **Dependencies / cross-references:** `horizon_polytone::sprites`; resource pack JSON; HudAtlas sprite keys; GUI sprite draw calls and ABGR color conversion.
7. **Implementation / logic:** Reads overlay modifier JSON files; selects the last matching modifier by load order; maps sprite IDs to atlas keys; computes changed rectangles/colors/offsets and draws overlays using their own texture's modifiers.
8. **Findings:** Mod-specific and version-specific. Offsets and UV coordinates are applied directly from parsed modifier data without local clamping; correctness relies on the parser/consumer to reject invalid values. Nested overlay-modifier behavior is deliberately one level of lookup and needs spec-based verification.
9. **RustChunk relevance:** Not required for Vanilla HUD; optional resource-pack feature later.
10. **Decision:** Primary: Unnecessary; Qualifiers: Mod-compatibility, Resource-pack-specific, UV/geometry-input; Reason: Polytone sprite modifiers are optional pack/mod functionality.
11. **Target-version implications:** Do not port to first Vanilla HUD; revisit only after resource-pack compatibility is explicitly prioritized.
12. **Follow-up checks:** Test malformed JSON, unknown sprite/texture, extreme offsets, UV outside atlas, modifier precedence and overlay recursion/order.
13. **RustChunk implementation mapping:** Optional Polytone GUI sprite modifier layer, isolated from base GUI sprite lookup.
14. **Evidence required before adoption:** Mod version fixtures, parser validation guarantees, atlas bounds tests and GPU captures.
15. **Completion state:** COMPLETE_STATIC

## 0650 — `crates/horizon-client-render/src/hud_kit.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f29fa975bdd6563540917fdf39e53a5d5bac5b31`
3. **Size:** 1,704 bytes
4. **Coverage:** Single complete read through EOF (42 logical lines).
5. **Purpose:** Declares a small immediate-mode HUD component kit for custom Horizon overlays and exposes a named-color packing helper.
6. **Dependencies / cross-references:** `fit`, `hint`, `icon`, `motion`, `plate`, `room`, `shapes` and `tabs`; HUD batch and overlay caller APIs.
7. **Implementation / logic:** Exports independent HUD UI modules for layout, text fitting, hints, icons, motion, plates, shapes and tabs; `colour` converts an RGB value and alpha into HUD RGBA encoding.
8. **Findings:** Documentation explicitly says vanilla display lists do not use this kit and that game code must build overlay inputs; it is an optional presentation system, not gameplay logic.
9. **RustChunk relevance:** Could support future custom overlay UI but adds no prerequisite for getting Minecraft to render.
10. **Decision:** Primary: Unnecessary; Qualifiers: Overlay-toolkit, UI-only, Optional-future; Reason: this module is a convenience kit for Horizon's own overlays and is outside the Vanilla startup requirement.
11. **Target-version implications:** Do not port until RustChunk has an approved custom overlay/UI milestone.
12. **Follow-up checks:** Only check that submodules are individually justified, accessible on mobile screens and do not intercept Vanilla HUD behavior.
13. **RustChunk implementation mapping:** Optional RustChunk overlay component library, if custom overlays are later approved.
14. **Evidence required before adoption:** Overlay use cases, mobile layout captures and isolated input/navigation tests.
15. **Completion state:** COMPLETE_STATIC

## 0651 — `crates/horizon-client-render/src/hud_kit/fit.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `361fdb3567fcb1d7de0aa282552b8747a12d2bd5`
3. **Size:** 11,772 bytes
4. **Coverage:** Single complete read through EOF (292 lines).
5. **Purpose:** Fits and wraps text for Horizon overlays, including ellipsizing and fitting text to a circular region.
6. **Dependencies / cross-references:** HudAtlas font metrics; bidi visual string helper; styled text; overlay consumers.
7. **Implementation / logic:** Uses a fast glyph-advance path for plain LTR text and a shaped-width path for bidi/styled text; provides word wrapping and circle chord/room geometry.
8. **Findings:** Width depends on font and bidi shaping. Combining marks/grapheme clusters are not treated as indivisible user-perceived characters; non-finite and negative geometry inputs are not normalized at every entry point. The full translation-corpus equivalence test is ignored and was not run.
9. **RustChunk relevance:** Useful for Horizon-style menus/overlays, not required for Vanilla startup.
10. **Decision:** Primary: Adaptable; Qualifiers: UI-only, Font/bidi-coupled, Geometry-input; Reason: text fitting and circle layout are reusable UI techniques, but font and bidi contracts must be recreated against RustChunk 1.20.1 text handling.
11. **Target-version implications:** Do not replace Minecraft's own screen clipping/scrolling; keep only for approved custom overlays.
12. **Follow-up checks:** Test grapheme clusters, combining marks, RTL mixed with formatting codes, non-finite widths, long text and exact font rounding.
13. **RustChunk implementation mapping:** Optional custom HUD/settings text-layout helper, isolated from vanilla screen rendering.
14. **Evidence required before adoption:** Translation-corpus equivalence, width-bound property tests and multi-script GUI captures.
15. **Completion state:** COMPLETE_STATIC

## 0652 — `crates/horizon-client-render/src/hud_kit/hint.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `1cfc6c9c6bde434a8a6d3a1d3892ed87b052b93d`
3. **Size:** 15,584 bytes
4. **Coverage:** Ranges 1–200 and 201–405; contiguous through EOF (405 lines).
5. **Purpose:** Measures, fits and draws controller glyph prompts and captions for Horizon notices, guide rows and split-screen prompts.
6. **Dependencies / cross-references:** pad_glyph; HudAtlas/HudBatch; text fitting; plate drawing; controller glyph resolution.
7. **Implementation / logic:** Defines leading/trailing glyph placement, caption colors/shadows, spacing looks, fitting and plated drawing; retains glyphs while ellipsizing caption; exports plain-text labels for keyboard hints.
8. **Findings:** If glyph art alone exceeds available width, row can remain wider than requested width because glyphs are deliberately retained. Output depends on glyph lookup and font metrics. Migration tests were inspected but not run.
9. **RustChunk relevance:** Could support Android touch/controller guidance later; not a prerequisite for Vanilla rendering.
10. **Decision:** Primary: Adaptable; Qualifiers: Optional-overlay, Gamepad/UI, Atlas-coupled; Reason: prompt measurement/drawing is useful, but Horizon theme, glyph API and screen layouts are not part of Vanilla core.
11. **Target-version implications:** Keep separate from native HUD and use only after RustChunk input glyphs and Android touch hints are decided.
12. **Follow-up checks:** Check narrow portrait layouts, absent glyphs, glyph-only overflow, RTL caption alignment, scale changes and controller selection.
13. **RustChunk implementation mapping:** Future custom controller/touch hint component.
14. **Evidence required before adoption:** UI layout fixtures on tall Android aspect ratios, glyph atlas coverage and input-mode tests.
15. **Completion state:** COMPLETE_STATIC

## 0653 — `crates/horizon-client-render/src/hud_kit/icon.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `6a559ab1ac5046eabb71cc64032a4449f7d67997`
3. **Size:** 8,908 bytes
4. **Coverage:** Single complete read through EOF (255 lines).
5. **Purpose:** Draws GUI icons from atlas sprites, controller glyphs, item models or player face through a game-provided painter.
6. **Dependencies / cross-references:** HudAtlas sprites; pad glyphs; IconPainter implemented by gameplay for items and player skins; HudBatch alpha.
7. **Implementation / logic:** Preserves aspect ratio inside a square; routes item/face rendering through a trait so renderer code avoids gameplay dependency; missing sprites or unavailable painters draw nothing; applies alpha to newly added vertices.
8. **Findings:** Sprite namespace and missing-sprite behavior depend on atlas construction. Return boolean reflects painter/sprite presence, not successful GPU submission.
9. **RustChunk relevance:** Reusable UI abstraction if RustChunk creates custom screens; not a game-start prerequisite.
10. **Decision:** Primary: Adaptable; Qualifiers: UI-abstraction, Gameplay-trait-boundary, Atlas-coupled; Reason: separation of render-only icons from game-owned item/skin drawing is sound, while identifiers/layout need adaptation.
11. **Target-version implications:** Do not import into initial Vanilla startup path.
12. **Follow-up checks:** Test missing atlas key, painter failure after writing vertices, empty batches, alpha edge values, invalid aspect dimensions and player skin lifecycle.
13. **RustChunk implementation mapping:** Potential custom UI icon service with RustChunk-owned item/skin painter.
14. **Evidence required before adoption:** Resource pack aliases, painter contract tests and GPU alpha/scale captures.
15. **Completion state:** COMPLETE_STATIC

## 0654 — `crates/horizon-client-render/src/hud_kit/motion.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ad2a3a9fa17da296cb121ac255df60c7553de5f8`
3. **Size:** 8,527 bytes
4. **Coverage:** Single complete read through EOF (227 lines).
5. **Purpose:** Provides deterministic time-based easing helpers for Horizon overlay transitions.
6. **Dependencies / cross-references:** Instant/Duration; Horizon theme curves/durations; per-frame Clock supplied by callers.
7. **Implementation / logic:** Implements cubic-bezier easing by binary-searching curve parameter, tween progress, still-clock settling, fade/scale/slide/flash and shortest-path angle turn.
8. **Findings:** Curve control points are accepted without validation; CSS cubic-bezier x monotonicity and y overshoot assumptions are unchecked. Instant makes it a local UI utility, not simulation/game time. Tests inspected, not run.
9. **RustChunk relevance:** Custom UI polish only; base game loop should not depend on it.
10. **Decision:** Primary: Adaptable; Qualifiers: UI-animation, Theme-coupled, Time-source; Reason: pure tween functions are portable, but clocks/curves must match RustChunk pause and frame semantics.
11. **Target-version implications:** Use only for optional interface animation after input and frame timing are stable.
12. **Follow-up checks:** Test malformed control points, zero duration, pre-start timestamps, pause/resume, replay determinism, angle wrap and long frame stalls.
13. **RustChunk implementation mapping:** Optional UI tween helper separate from game tick/world simulation.
14. **Evidence required before adoption:** Curve property tests, deterministic replay fixtures and pause/resume interaction tests.
15. **Completion state:** COMPLETE_STATIC

## 0655 — `crates/horizon-client-render/src/hud_kit/plate.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0cf860cc817bd55e1ff63f9e0f630ccab7e239c9`
3. **Size:** 2,485 bytes
4. **Coverage:** Single complete read through EOF (70 lines).
5. **Purpose:** Draws reusable background plates for Horizon custom overlays using notice and translucent backing styles.
6. **Dependencies / cross-references:** HudAtlas/HudBatch; RGBA packing; GUI area supplied by overlay callers.
7. **Implementation / logic:** Defines two plate variants and draws fill plus optional one-pixel inner border.
8. **Findings:** Colors and geometry are simple, but rectangle dimensions are accepted as caller inputs and are not clipped or validated. Explicitly serves Horizon overlays rather than vanilla display lists.
9. **RustChunk relevance:** Could be reused for a custom settings/help UI, not game logic.
10. **Decision:** Primary: Adaptable; Qualifiers: UI-only, Theme-specific; Reason: reusable panel drawing is straightforward but colors and spacing should follow RustChunk's own interface design.
11. **Target-version implications:** Exclude from core Vanilla rendering; optional after custom UI approved.
12. **Follow-up checks:** Validate empty/negative areas, fractional GUI scaling, edge overlap at one-pixel dimensions and contrast in dark/light modes.
13. **RustChunk implementation mapping:** Optional common panel/plate renderer for custom Android UI.
14. **Evidence required before adoption:** Pixel fixtures at supported GUI scales and accessibility contrast review.
15. **Completion state:** COMPLETE_STATIC

## 0656 — `crates/horizon-client-render/src/hud_kit/room.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9a47742b4a48d59fd3cf92c7552d6a9ff3b7ac43`
3. **Size:** 6,180 bytes
4. **Coverage:** Single complete read through EOF (169 lines).
5. **Purpose:** Calculates free HUD overlay space around boss bars at top and status rows around hotbar at bottom.
6. **Dependencies / cross-references:** boss bar layout helper; gameplay Game::hud_room; overlay layout callers.
7. **Implementation / logic:** Stores typed keep-outs, calculates top/bottom extents and supplies usable view or position below boss bars with a two-pixel gap.
8. **Findings:** Only positive width/height is checked before storing keep-outs; NaN, infinity, negative origins or off-viewport rectangles can distort layout. Assumes caller passes same GUI size used for drawing.
9. **RustChunk relevance:** Could help avoid collisions on small Android screens, but does not affect Vanilla core HUD placement.
10. **Decision:** Primary: Adaptable; Qualifiers: HUD-layout, Caller-invariant, UI-only; Reason: keep-out placement is useful but needs robust bounds and target HUD measurements.
11. **Target-version implications:** Rebuild around RustChunk 1.20.1 HUD geometry only if custom overlays are planned.
12. **Follow-up checks:** Test finite bounds, offscreen/overlapping keep-outs, multiple boss bars, safe areas, portrait ratios and status rows.
13. **RustChunk implementation mapping:** Optional custom-overlay layout service.
14. **Evidence required before adoption:** Property tests over random keep-out rectangles and screenshots on short/tall mobile displays.
15. **Completion state:** COMPLETE_STATIC

## 0657 — `crates/horizon-client-render/src/hud_kit/shapes.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `eb977959b89a0c7a8d7a3c002c8b5c92400a673a`
3. **Size:** 17,974 bytes
4. **Coverage:** Ranges 1–200 and 201–467; contiguous through EOF (467 lines).
5. **Purpose:** Adds triangles, fans, arcs, rings, discs, gradients and vertex-range transforms to HUD batch.
6. **Dependencies / cross-references:** HudBatch/HudVertex; white atlas texel; six-vertex primitive convention; radial dial/overlay consumers.
7. **Implementation / logic:** Generates primitives as six-vertex units; splits arcs by edge step and maximum segment cap; interpolates gradient stops and modifies alpha/translation for vertices after a supplied index.
8. **Findings:** Gradient stop ordering/fractions and finite radii/angles are not validated. Radii round/clamp nonnegative, but invalid inner/outer relationships may yield no geometry. Six-vertex shape layout must match batch clipping/blend routines. Tests not run.
9. **RustChunk relevance:** Useful for optional radial menus/custom overlays, not required for gameplay rendering.
10. **Decision:** Primary: Adaptable; Qualifiers: UI-geometry, Vertex-layout-coupled; Reason: procedural shape generation is reusable, but batch ABI and visual scale belong to RustChunk.
11. **Target-version implications:** Keep separate from terrain/entity geometry; custom HUD utility only if needed.
12. **Follow-up checks:** Fuzz NaN/infinite stops, unordered gradient fractions, negative/reversed radii, huge spans, segment cap, empty stops and invalid vertex offsets.
13. **RustChunk implementation mapping:** Optional UI-only geometry extension to RustChunk HUD batch.
14. **Evidence required before adoption:** Vertex-count invariants, gradient numeric tests and GPU pixel fixtures at multiple GUI scales.
15. **Completion state:** COMPLETE_STATIC

## 0658 — `crates/horizon-client-render/src/hud_kit/tabs.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d802467786ce41f518d25a066d699d88e069dbf9`
3. **Size:** 25,320 bytes
4. **Coverage:** Ranges 1–200, 201–400 and 401–625; contiguous through EOF (625 lines).
5. **Purpose:** Measures and paints collapsed page selectors and horizontally scrolling/fading tab strips for Horizon settings and radial-dial pages.
6. **Dependencies / cross-references:** HudAtlas/HudBatch; text fitting; menu theme palette; UI screen supplies names, selected index and scroll offset.
7. **Implementation / logic:** Builds collapsed label with arrows and pips; calculates tab widths and fade by distance; selects collapsed mode when row cannot fit; clips tab drawing to area.
8. **Findings:** Selected-index clamping handles empty/out-of-range names; layout trusts finite GUI geometry and scroll offsets. Text widths, palette and tab caps reflect Horizon design. Click/navigation is left to caller.
9. **RustChunk relevance:** Potential future settings navigation pattern, not a first-launch requirement.
10. **Decision:** Primary: Adaptable; Qualifiers: UI-navigation, Theme-coupled, Caller-input; Reason: layout and clipping are portable, but interaction, theme and screen dimensions need RustChunk design.
11. **Target-version implications:** Do not import as an app-wide navigation framework; optional widget after base settings screen exists.
12. **Follow-up checks:** Test empty names, extreme indices, non-finite area/scroll, one/two tabs, narrow widths, translation expansion and controller focus.
13. **RustChunk implementation mapping:** Optional settings-page strip or radial-dial header.
14. **Evidence required before adoption:** Localized UI screenshots and keyboard/controller/touch interaction tests.
15. **Completion state:** COMPLETE_STATIC

## 0659 — `crates/horizon-client-render/src/hud_overlays.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `bc68006c3b28bb14db3cd490f01e1d63a3a2f5c0`
3. **Size:** 58,340 bytes
4. **Coverage:** Ranges 1–400, 401–800, 801–1200, 1201–1600 and 1601–1728; contiguous through EOF (1,728 lines).
5. **Purpose:** Builds HUD overlay draw commands for effects, titles/action bar, selected item name, boss bars, jump bar, scoreboard, item decorations, vignette/camera overlays, sleep and sound subtitles.
6. **Dependencies / cross-references:** Font/Text; HUD draw primitives; potions/effects and scoreboard models; player/camera/sound listener state; vanilla HUD render hooks.
7. **Implementation / logic:** Separates overlay state inputs from draw generation; implements stable Java-like sorts for effects/scoreboard; calculates fading titles and selected-item highlights, boss bar layout, camera overlays and subtitle locations/directional captions.
8. **Findings:** Mod-facing boss color/overlay ordinals index arrays without range checks and can panic on invalid external values. Spyglass divides by min viewport dimension, requiring nonzero viewport. Subtitle brightness divides by notification-time multiplier, requiring positive caller validation. Some geometry arithmetic assumes normal GUI bounds.
9. **RustChunk relevance:** HUD overlays are gameplay-visible but this 26.3/NeoForge implementation must not be copied as 1.20.1 truth.
10. **Decision:** Primary: Rewrite required; Qualifiers: Gameplay-HUD, Version-specific, Mod-input-sensitive; Reason: overlay categories transfer, but state models, timing, ordering and APIs must be recovered from Minecraft 1.20.1.
11. **Target-version implications:** Wait for 1.20.1 HUD source map and RustChunk GUI draw model.
12. **Follow-up checks:** Validate boss ordinal ranges, zero viewport, subtitle multiplier, NaN progress/brightness, extreme scoreboard strings, mod callbacks, subtitle expiry and effect ordering.
13. **RustChunk implementation mapping:** Roadmap for implementing 1.20.1 HUD overlays in isolated modules.
14. **Evidence required before adoption:** 1.20.1 behavior reference, deterministic draw-command fixtures, malformed mod-input tests and mobile GUI captures.
15. **Completion state:** COMPLETE_STATIC

## 0660 — `crates/horizon-client-render/src/inventory_effects.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ec42fae5d24be4b98fad732237d40671fc7ab308`
3. **Size:** 11,642 bytes
4. **Coverage:** Single complete read through EOF (345 lines).
5. **Purpose:** Lays out and paints active potion-effect panels beside inventory screens, including compact icons and hover tooltips.
6. **Dependencies / cross-references:** EffectInstance/potion definitions; HUD atlas and batch; text translation/width; effect ordering; brewing tick-duration formatter.
7. **Implementation / logic:** Calculates available right-side space; hides below 32 GUI px, switches to compact below 120; sorts effects; builds translated names/levels/durations; draws sliced background, icon, clipped text and tooltips.
8. **Findings:** Inventory origin/effect count are caller inputs; vertical spacing compresses when crowded and panels can overlap intentionally. Tick rate and translated width affect layout. No GUI execution.
9. **RustChunk relevance:** Inventory effects are recognizable gameplay UI but can follow player/world startup.
10. **Decision:** Primary: Adaptable; Qualifiers: Inventory-HUD, Localization, Version-specific; Reason: compact panel layout and tooltip policy are reusable, but potion data and 1.20.1 screen dimensions need parity.
11. **Target-version implications:** Defer until inventory GUI works; do not make renderer initialization depend on it.
12. **Follow-up checks:** Test narrow widths, recipe-book shift, many effects, long translations, amplifier boundaries, infinite duration and invalid tick rates.
13. **RustChunk implementation mapping:** Future inventory-side potion effect panel.
14. **Evidence required before adoption:** 1.20.1 inventory fixtures, translated UI screenshots and panel overlap/tooltip tests.
15. **Completion state:** COMPLETE_STATIC

## 0661 — `crates/horizon-client-render/src/java_text.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `47a35372999b5bdc5841c06cbd840c16e24ad6d7`
3. **Size:** 15,372 bytes
4. **Coverage:** Single complete read through EOF (450 lines).
5. **Purpose:** Implements Gson-like JSON escaping, lenient JSON parsing, Java integer/double conversions and strict parsing of string lists.
6. **Dependencies / cross-references:** horizon_core Java number compatibility; options/config consumers; string and JSON compatibility layer.
7. **Implementation / logic:** Escapes HTML-sensitive characters and controls; parses comments, single-quoted strings, arrays, objects and lenient literals; models arrays/scalars; parses strict nullable string lists.
8. **Findings:** Three correctness risks: parse_lenient skips trailing-content validation when parsed value is Json::Null, so null followed by junk may pass; strict-list parser returns immediately after null or closing bracket without checking end-of-input; Unicode \uXXXX decoding replaces each UTF-16 surrogate code unit independently, so valid surrogate pairs become replacement characters. Object parse validates but discards contents into unit Object.
9. **RustChunk relevance:** Legacy options/resource parsing compatibility can be critical; errors may silently accept malformed config or corrupt international text.
10. **Decision:** Primary: Rewrite required; Qualifiers: Compatibility-critical, Parser-correctness, Unicode; Reason: current implementation has observable strictness and surrogate-pair risks that must be corrected against exact Java/Gson behavior.
11. **Target-version implications:** Do not adopt directly; map exact 1.20.1 Gson/JsonReader behavior and caller expectations first.
12. **Follow-up checks:** Add negative tests for null x, [] x, [a] x; valid/invalid surrogate pairs; lone surrogates; object nesting; trailing commas; huge exponents and malformed escapes.
13. **RustChunk implementation mapping:** Dedicated Java/Gson compatibility parser with clear syntax-validation versus object-materialization behavior.
14. **Evidence required before adoption:** Reference Java/Gson differential corpus, Unicode vectors, strict trailing-input tests and malformed-options recovery tests.
15. **Completion state:** COMPLETE_STATIC

## 0662 — `crates/horizon-client-render/src/jei_recipes/LICENSE.txt`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ec2d94f07d3c3772386e0bd018c56861c92ff53b`
3. **Size:** 1,076 bytes
4. **Coverage:** Complete text read through EOF (1,076 bytes).
5. **Purpose:** License notice accompanying JEI recipe GUI image assets.
6. **Dependencies / cross-references:** MIT License text; copyright notice names mezz and years 2014–2015.
7. **Implementation / logic:** Grants permission to use/modify/distribute/sublicense/sell subject to retaining copyright and permission notice; includes as-is warranty/liability disclaimer.
8. **Findings:** File gives no URL, repository or individual image provenance. Record only the notice present; do not infer each image's author/source beyond the notice scope.
9. **RustChunk relevance:** Licensing is a necessary gate before copying these images into RustChunk.
10. **Decision:** Primary: Adaptable; Qualifiers: License-notice, Provenance-limited; Reason: included MIT notice is permissive if applicable, but provenance and notice propagation must be verified before redistributing assets.
11. **Target-version implications:** Retain notice with any copied substantial portion if applicable scope is confirmed; do not strip attribution.
12. **Follow-up checks:** Trace original asset source/history, confirm notice applies to all listed files and preserve MIT notice in distribution.
13. **RustChunk implementation mapping:** Retain license notice beside a future recipe UI asset package only after provenance verification.
14. **Evidence required before adoption:** Upstream origin evidence, commit history, license coverage and final distribution notice audit.
15. **Completion state:** COMPLETE_STATIC

## 0663 — `crates/horizon-client-render/src/jei_recipes/button_disabled_v2.png`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `1e36ce40e03150a6fb2a5f4a7b7abbc538b958dd`
3. **Size:** 200 bytes
4. **Coverage:** Fetched complete Git blob as Base64, decoded as PNG and visually inspected; 20×20 px, 200 bytes.
5. **Purpose:** Disabled-state button background for JEI recipe GUI.
6. **Dependencies / cross-references:** JEI recipe screen button state; PNG alpha/color pixels.
7. **Implementation / logic:** Small dark/low-contrast square button surface, visibly distinct from enabled/highlight variants.
8. **Findings:** No embedded text. Exact per-image provenance is not individually identified by the notice.
9. **RustChunk relevance:** Only useful if JEI/recipe browsing is ported.
10. **Decision:** Primary: Adaptable; Qualifiers: Binary-image, JEI-specific, License-check; Reason: small button art can be reused only with verified licensing and matching recipe UI.
11. **Target-version implications:** Not needed for Vanilla-first launch.
12. **Follow-up checks:** Confirm license coverage and nine-slice/stretch behavior in consumer.
13. **RustChunk implementation mapping:** Optional disabled button texture for recipe-browser screen.
14. **Evidence required before adoption:** Original provenance, consumer UV/layout and Android density screenshots.
15. **Completion state:** COMPLETE_STATIC

## 0664 — `crates/horizon-client-render/src/jei_recipes/button_enabled_v2.png`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f9849151553dcf7c4794ce78913ee6b6e3b0b5e0`
3. **Size:** 276 bytes
4. **Coverage:** Fetched complete Git blob as Base64, decoded as PNG and visually inspected; 20×20 px, 276 bytes.
5. **Purpose:** Enabled-state button background for JEI recipe GUI.
6. **Dependencies / cross-references:** JEI recipe screen button state; PNG alpha/color pixels.
7. **Implementation / logic:** Small light-gray square surface used as enabled variant.
8. **Findings:** Pure UI art; exact source not stated separately.
9. **RustChunk relevance:** Only useful with a later recipe-browser UI.
10. **Decision:** Primary: Adaptable; Qualifiers: Binary-image, JEI-specific, License-check; Reason: enabled-state texture is reusable if licensing and screen contract are verified.
11. **Target-version implications:** Not required for first Vanilla launch.
12. **Follow-up checks:** Check hover/focus precedence, tint behavior, scaling and MIT notice scope.
13. **RustChunk implementation mapping:** Optional enabled button texture for recipe UI.
14. **Evidence required before adoption:** Original provenance and pixel-level UI state fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0665 — `crates/horizon-client-render/src/jei_recipes/button_highlight_v2.png`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `59fbf1025eca727953650ac58e97d8c4d7747c67`
3. **Size:** 284 bytes
4. **Coverage:** Fetched complete Git blob as Base64, decoded as PNG and visually inspected; 20×20 px, 284 bytes.
5. **Purpose:** Highlighted/hover button background for JEI recipe GUI.
6. **Dependencies / cross-references:** JEI recipe UI hover/focus state; PNG alpha/color pixels.
7. **Implementation / logic:** Small square surface with brighter border/contrast than disabled/enabled states.
8. **Findings:** Hover is desktop-style; Android touch focus may need separate pressed/focus policy. Exact provenance is not stated individually.
9. **RustChunk relevance:** Useful only if JEI recipe UI is ported.
10. **Decision:** Primary: Adaptable; Qualifiers: Binary-image, JEI-specific, Input-state; Reason: highlight texture is portable UI art but interaction state/licensing need revalidation.
11. **Target-version implications:** Exclude from initial playable baseline.
12. **Follow-up checks:** Compare hover vs keyboard focus vs touch pressed states; inspect scaling/alpha on mobile.
13. **RustChunk implementation mapping:** Optional active/focus button texture.
14. **Evidence required before adoption:** Touch/controller interaction spec, provenance and visual fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0666 — `crates/horizon-client-render/src/jei_recipes/config_button.png`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `cf3b3e54b8f33260581d498d74b87412f785bb1e`
3. **Size:** 169 bytes
4. **Coverage:** Fetched complete Git blob as Base64, decoded as PNG and visually inspected; 16×16 px, 169 bytes.
5. **Purpose:** Small configuration button icon for recipe GUI.
6. **Dependencies / cross-references:** JEI config entry point; PNG sprite/atlas sampling.
7. **Implementation / logic:** Compact square with centered wrench/tool-style symbol.
8. **Findings:** No embedded text; precise origin not individually identified.
9. **RustChunk relevance:** Only relevant with custom recipe browser/settings integration.
10. **Decision:** Primary: Adaptable; Qualifiers: Binary-image, JEI-specific, License-check; Reason: icon could be substituted or redrawn in later recipe UI, subject to provenance.
11. **Target-version implications:** Not necessary to start Minecraft.
12. **Follow-up checks:** Verify target density, disabled tint and whether 1.20.1 recipe UI uses same action.
13. **RustChunk implementation mapping:** Optional recipe-viewer settings icon.
14. **Evidence required before adoption:** Original provenance and mobile-size legibility checks.
15. **Completion state:** COMPLETE_STATIC

## 0667 — `crates/horizon-client-render/src/jei_recipes/icons/arrow_next_v2.png`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2cf2ce251661cbf7c6c9decddf422653e50b9a96`
3. **Size:** 113 bytes
4. **Coverage:** Fetched complete Git blob as Base64, decoded as PNG and visually inspected; 9×7 px, 113 bytes.
5. **Purpose:** Next-page navigation arrow for recipe lists.
6. **Dependencies / cross-references:** JEI pagination controls; PNG icon and button state.
7. **Implementation / logic:** Very small right-pointing arrow glyph.
8. **Findings:** Low-resolution raster may blur if scaled; no text/animation.
9. **RustChunk relevance:** Only useful in a recipe browser or paged list.
10. **Decision:** Primary: Adaptable; Qualifiers: Binary-image, JEI-specific, Low-resolution; Reason: simple navigation symbol is easy to adapt or redraw for mobile.
11. **Target-version implications:** Not a world-render dependency.
12. **Follow-up checks:** Check filtering and tap-target size around glyph.
13. **RustChunk implementation mapping:** Optional next-page icon, likely better redrawn as vector at Android scale.
14. **Evidence required before adoption:** Mobile tap-target/contrast fixture and licensing provenance.
15. **Completion state:** COMPLETE_STATIC

## 0668 — `crates/horizon-client-render/src/jei_recipes/icons/arrow_previous_v2.png`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `be4a8a66431e4d0b6aad9a131e06ebbdb12f6fad`
3. **Size:** 107 bytes
4. **Coverage:** Fetched complete Git blob as Base64, decoded as PNG and visually inspected; 9×7 px, 107 bytes.
5. **Purpose:** Previous-page navigation arrow for recipe lists.
6. **Dependencies / cross-references:** JEI pagination controls; PNG icon and button state.
7. **Implementation / logic:** Very small left-pointing arrow mirroring next-page arrow.
8. **Findings:** Low-resolution raster; no embedded text. Origin not individually identified.
9. **RustChunk relevance:** Only useful in paginated recipe UI.
10. **Decision:** Primary: Adaptable; Qualifiers: Binary-image, JEI-specific, Low-resolution; Reason: navigation cue is reusable but may be clearer as vector on mobile.
11. **Target-version implications:** Not required for first startup.
12. **Follow-up checks:** Verify mirror symmetry, filtering and surrounding tap target.
13. **RustChunk implementation mapping:** Optional previous-page icon.
14. **Evidence required before adoption:** Mobile density screenshots and provenance check.
15. **Completion state:** COMPLETE_STATIC

## 0669 — `crates/horizon-client-render/src/jei_recipes/icons/list_badge.png`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `268e3bd7b146bfb6eb3fb8c43d5f994a495354cc`
3. **Size:** 90 bytes
4. **Coverage:** Fetched complete Git blob as Base64, decoded as PNG and visually inspected; 9×9 px, 90 bytes.
5. **Purpose:** List-view badge/icon for recipe GUI navigation.
6. **Dependencies / cross-references:** JEI list mode or recipe collection control; PNG sprite.
7. **Implementation / logic:** Small square showing three horizontal list-like strokes.
8. **Findings:** Very small raster marks; clarity depends on scale/contrast.
9. **RustChunk relevance:** Only relevant to later recipe browsing.
10. **Decision:** Primary: Adaptable; Qualifiers: Binary-image, JEI-specific, Low-resolution; Reason: common list symbol is easily redrawn for higher-density mobile UI.
11. **Target-version implications:** Not needed for Vanilla playability.
12. **Follow-up checks:** Check tint, contrast and whether list mode exists in target UI.
13. **RustChunk implementation mapping:** Optional list-mode icon.
14. **Evidence required before adoption:** Android density fixture and provenance/license check.
15. **Completion state:** COMPLETE_STATIC

## 0670 — `crates/horizon-client-render/src/jei_recipes/ingredient_list_slot_background_v2.png`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5efbd42887bcfb8a5626da2b14f009e728f81b07`
3. **Size:** 103 bytes
4. **Coverage:** Fetched complete Git blob as Base64, decoded as PNG and visually inspected; 18×18 px, 103 bytes.
5. **Purpose:** Background for ingredient slot in recipe ingredient list.
6. **Dependencies / cross-references:** JEI ingredient list slot layout; PNG nine-slice/tiled consumer.
7. **Implementation / logic:** Small square slot background with dark-gray surface and lighter top/left edge.
8. **Findings:** Likely relies on repeated/stretch sampling; exact consumer slicing is not specified in asset.
9. **RustChunk relevance:** Only relevant to optional recipe UI.
10. **Decision:** Primary: Adaptable; Qualifiers: Binary-image, JEI-specific, Nine-slice-contract; Reason: slot background is reusable if texture slicing and state contract are verified.
11. **Target-version implications:** Not necessary for initial Vanilla milestone.
12. **Follow-up checks:** Trace UV/stretch behavior, selected/hover states and recipe UI scale.
13. **RustChunk implementation mapping:** Optional ingredient slot texture.
14. **Evidence required before adoption:** Consumer UV source, atlas packing behavior and device screenshot.
15. **Completion state:** COMPLETE_STATIC

## 0671 — `crates/horizon-client-render/src/jei_recipes/interactive_ingredient_tooltip_background.png`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `814a80740a2f6114b92b0d2418ed9cdf4c089a9e`
3. **Size:** 147 bytes
4. **Coverage:** Fetched complete Git blob as Base64, decoded as PNG and visually inspected; 64×64 px, 147 bytes.
5. **Purpose:** Background tile for interactive ingredient tooltips.
6. **Dependencies / cross-references:** JEI tooltip rendering; repeated/tiled background; PNG alpha.
7. **Implementation / logic:** Square light-gray tile with darker outline/border appearance.
8. **Findings:** Tile/edge repetition cannot be determined from pixels alone; no embedded text.
9. **RustChunk relevance:** Recipe tooltips are optional UI and can be postponed.
10. **Decision:** Primary: Adaptable; Qualifiers: Binary-image, JEI-specific, Tiling-contract; Reason: background tile is reusable only with verified nine-slice/tile semantics and licensing.
11. **Target-version implications:** Not part of world rendering/startup.
12. **Follow-up checks:** Inspect consumer for edge/corner preservation, tooltip alpha, contrast and scaling.
13. **RustChunk implementation mapping:** Optional interactive tooltip background.
14. **Evidence required before adoption:** Consumer UV mapping and screenshot fixtures with long tooltips.
15. **Completion state:** COMPLETE_STATIC

## 0672 — `crates/horizon-client-render/src/jei_recipes/recipe_preview_background_v2.png`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ec3be629e6ee8f89f89585a762b1278a2fe98f0b`
3. **Size:** 172 bytes
4. **Coverage:** Fetched complete Git blob as Base64, decoded as PNG and visually inspected; 64×64 px, 172 bytes.
5. **Purpose:** Background tile for recipe preview panels.
6. **Dependencies / cross-references:** JEI recipe preview UI; repeated background and panel sizing.
7. **Implementation / logic:** Square tile with light center and dark/contrasting border pattern.
8. **Findings:** Border repetition may be intended for panel resizing; file alone does not establish exact nine-slice cuts.
9. **RustChunk relevance:** Optional recipe preview UI only.
10. **Decision:** Primary: Adaptable; Qualifiers: Binary-image, JEI-specific, Nine-slice-contract; Reason: panel background can be retained if slicing and license coverage are confirmed.
11. **Target-version implications:** Not required for first game launch.
12. **Follow-up checks:** Check center stretch, corners, border thickness, alpha and accessibility contrast.
13. **RustChunk implementation mapping:** Optional recipe preview panel background.
14. **Evidence required before adoption:** Consumer UV/slice values, target-resolution screenshots and license provenance.
15. **Completion state:** COMPLETE_STATIC

## 0673 — `crates/horizon-client-render/src/jei_recipes/scrollbar_background_v2.png`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `37205d04c3fad0bdbfb5d002f1f3ba719f07b549`
3. **Size:** 133 bytes
4. **Coverage:** Fetched complete Git blob as Base64, decoded as PNG and visually inspected; 14×50 px, 133 bytes.
5. **Purpose:** Vertical track/background for recipe-list scrollbar.
6. **Dependencies / cross-references:** JEI list scrolling; scrollbar track sprite.
7. **Implementation / logic:** Tall narrow gray vertical bar with subtle texture.
8. **Findings:** Track asset does not define thumb size, hit testing or drag behavior; interaction comes from consumer code.
9. **RustChunk relevance:** Only needed if recipe browsing is ported.
10. **Decision:** Primary: Adaptable; Qualifiers: Binary-image, JEI-specific, Scrollbar-contract; Reason: vertical track is simple UI art but must pair with mobile-friendly scroll interaction.
11. **Target-version implications:** Not a game-world dependency.
12. **Follow-up checks:** Check stretch direction, insets, minimum drag handle and accessibility/touch area.
13. **RustChunk implementation mapping:** Optional recipe-list scrollbar track.
14. **Evidence required before adoption:** Recipe UI consumer and mobile scrolling behavior tests.
15. **Completion state:** COMPLETE_STATIC

## 0674 — `crates/horizon-client-render/src/jei_recipes/scrollbar_marker_v2.png`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d6dfe30212a56bf2487643eda6b0553bb1b24566`
3. **Size:** 142 bytes
4. **Coverage:** Fetched complete Git blob as Base64, decoded as PNG and visually inspected; 12×15 px, 142 bytes.
5. **Purpose:** Thumb/marker for recipe-list scrollbar.
6. **Dependencies / cross-references:** JEI list scrollbar; scroll position/drag feedback.
7. **Implementation / logic:** Small light-gray rectangular thumb with three darker horizontal strokes.
8. **Findings:** Small raster thumb; hit area must be much larger than visual bounds on touch devices.
9. **RustChunk relevance:** Only used by a recipe browser.
10. **Decision:** Primary: Adaptable; Qualifiers: Binary-image, JEI-specific, Touch-target; Reason: visual thumb can be reused/redrawn but mobile interaction region must be redesigned.
11. **Target-version implications:** Not required for first launch.
12. **Follow-up checks:** Validate thumb minimum size, track range, high-density rendering and touch hitbox.
13. **RustChunk implementation mapping:** Optional recipe-list scrollbar thumb.
14. **Evidence required before adoption:** Android touch test, scale screenshots and provenance/license confirmation.
15. **Completion state:** COMPLETE_STATIC

## 0675 — `crates/horizon-client-render/src/jei_recipes/search_background_v2.png`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a8acffcb409b183f58bdebcbd2d040a852af86ae`
3. **Size:** 111 bytes
4. **Coverage:** Fetched complete Git blob as Base64, decoded as PNG and visually inspected; 20×20 px, 111 bytes.
5. **Purpose:** Background sprite for recipe search field.
6. **Dependencies / cross-references:** JEI search text input; field border/fill and text clipping.
7. **Implementation / logic:** Small square dark-gray surface with lighter outline/edge suitable for tiled search box.
8. **Findings:** Does not include search icon or input logic. Border stretch/tile and focus/error colors belong to consumer.
9. **RustChunk relevance:** Only useful with recipe search UI.
10. **Decision:** Primary: Adaptable; Qualifiers: Binary-image, JEI-specific, Input-state; Reason: simple search art can be reused if text-input/mobile focus contract is rebuilt.
11. **Target-version implications:** Not required for Vanilla startup.
12. **Follow-up checks:** Trace nine-slice behavior, focus state, selection, IME integration, clear action and touch sizing.
13. **RustChunk implementation mapping:** Optional recipe search-field background.
14. **Evidence required before adoption:** Recipe search consumer, Android IME/input tests and UI screenshots.
15. **Completion state:** COMPLETE_STATIC

## 0676 — `crates/horizon-client-render/src/jei_recipes/slot.png`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5efbd42887bcfb8a5626da2b14f009e728f81b07`
3. **Size:** 103 bytes
4. **Coverage:** Complete Base64 Git blob decoded and visually inspected; PNG 18×18, 103 bytes.
5. **Purpose:** JEI ingredient slot background.
6. **Dependencies / cross-references:** JEI recipe UI sprite table, HudAtlas and local MIT/third-party notices.
7. **Implementation / logic:** Small gray slot with raised edge and inset.
8. **Findings:** Optional JEI asset; MIT notice is adjacent; preserve notice and verify provenance.
9. **RustChunk relevance:** Potential later subsystem requiring target-version adaptation.
10. **Decision:** Primary: Adaptable; Qualifiers: JEI-specific, License-sensitive; Reason: recipe UI is optional and needs license/consumer verification.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0677 — `crates/horizon-client-render/src/jei_sprites.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d8be6036842cc10471544b4dc33d4abcac0f330c`
3. **Size:** 1,816 bytes
4. **Coverage:** Full text through EOF; 1,816 bytes.
5. **Purpose:** Static sprite registry for 14 embedded JEI images.
6. **Dependencies / cross-references:** JEI recipe UI sprite table, HudAtlas and local MIT/third-party notices.
7. **Implementation / logic:** Maps logical names to include_bytes assets.
8. **Findings:** Source comment points to official Just Enough Items and MIT notices; embedding adds assets even when UI unused.
9. **RustChunk relevance:** Potential later subsystem requiring target-version adaptation.
10. **Decision:** Primary: Adaptable; Qualifiers: JEI-specific, License-sensitive; Reason: recipe UI is optional and needs license/consumer verification.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0678 — `crates/horizon-client-render/src/jigsaw_block.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b25bc68d9a021183e85c36b978d7430b70a3eaf4`
3. **Size:** 5,240 bytes
4. **Coverage:** Full text through EOF; 5,240 bytes.
5. **Purpose:** JigsawBlockEntity state and NBT persistence.
6. **Dependencies / cross-references:** HUD atlas, settings/menu consumers, NBT or diagnostic subsystem.
7. **Implementation / logic:** Stores name/target/pool/joint/final_state/priorities; default joint depends on orientation.
8. **Findings:** final_state arbitrary text; priorities numeric-cast to i32; 1.20.1 parity unproven.
9. **RustChunk relevance:** Potential later subsystem requiring target-version adaptation.
10. **Decision:** Primary: Adaptable; Qualifiers: Version-specific, Optional-future; Reason: concepts may transfer only after target-version comparison.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0679 — `crates/horizon-client-render/src/lod.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `28ef9b94c6bb4bbe8aaceb2ce319199d889c2031`
3. **Size:** 246,267 bytes
4. **Coverage:** Full source through EOF in contiguous ≤400-line chunks; final range 6001–EOF.
5. **Purpose:** Far-terrain LOD planning/sampling/meshing/cache orchestration.
6. **Dependencies / cross-references:** LOD samples/tiles, generator, worker pool, cache and renderer upload.
7. **Implementation / logic:** Multi-level tile plan; worker jobs; pending/ready/stale states; refinement, cutouts, retained tiles and renderer handoff.
8. **Findings:** Large 26.3-specific optional subsystem; CPU/RAM/I/O/thermal costs unmeasured on Android; not needed for first playable world.
9. **RustChunk relevance:** Optional / not required for initial Vanilla playability.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-feature, Version-specific; Reason: not a first-launch Vanilla dependency.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0680 — `crates/horizon-client-render/src/lod/bake.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a19b0999fb27707733d9d02f99886af0e8d5f362`
3. **Size:** 19,315 bytes
4. **Coverage:** Full text through EOF in contiguous chunks; ranges 1–400 and 401–EOF.
5. **Purpose:** Persistent baked far-terrain sample buckets.
6. **Dependencies / cross-references:** LOD samples/tiles, generator, worker pool, cache and renderer upload.
7. **Implementation / logic:** Fingerprints inputs, reads indexed records, decodes compressed payloads and appends updates.
8. **Findings:** Append storage can grow; fingerprint completeness and torn-write recovery require tests.
9. **RustChunk relevance:** Optional / not required for initial Vanilla playability.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-feature, Version-specific; Reason: not a first-launch Vanilla dependency.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0681 — `crates/horizon-client-render/src/lod/cache.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `7b5b688f5b77bce9b33c7ae2dec114fe2dd6fa4d`
3. **Size:** 12,805 bytes
4. **Coverage:** Full text through EOF; 12,805 bytes.
5. **Purpose:** Compressed per-region LOD disk cache.
6. **Dependencies / cross-references:** LOD samples/tiles, generator, worker pool, cache and renderer upload.
7. **Implementation / logic:** Validates headers/record sizes, bounds decompression, reads/writes region data.
8. **Findings:** Global mutex serializes unrelated region I/O; filesystem I/O under shared lock.
9. **RustChunk relevance:** Optional / not required for initial Vanilla playability.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-feature, Version-specific; Reason: not a first-launch Vanilla dependency.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0682 — `crates/horizon-client-render/src/lod/detail.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `1e74632611c200ac62e5f2b5cedaf5dcda624a10`
3. **Size:** 826 bytes
4. **Coverage:** Full text through EOF; 826 bytes.
5. **Purpose:** Changes far-detail coarseness and invalidates pending/ready tiles.
6. **Dependencies / cross-references:** LOD samples/tiles, generator, worker pool, cache and renderer upload.
7. **Implementation / logic:** Marks keys stale and updates atomic approximate-mode flag.
8. **Findings:** Rapid toggling may cause broad resampling; allowed u8 range is caller-validated only.
9. **RustChunk relevance:** Optional / not required for initial Vanilla playability.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-feature, Version-specific; Reason: not a first-launch Vanilla dependency.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0683 — `crates/horizon-client-render/src/lod/kept.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `cc97261368d56a36c7f8a6303ca69a7449a98f27`
3. **Size:** 7,227 bytes
4. **Coverage:** Full text through EOF; 7,227 bytes.
5. **Purpose:** Temporarily retains far tiles after leaving active LOD plan.
6. **Dependencies / cross-references:** LOD samples/tiles, generator, worker pool, cache and renderer upload.
7. **Implementation / logic:** Ten-minute retention, view-scaled budget, fine/old eviction.
8. **Findings:** 512 MiB configured max at 512-chunk view; byte estimate omits allocator, Vec capacity, HashMap and Arc overhead.
9. **RustChunk relevance:** Optional / not required for initial Vanilla playability.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-feature, Version-specific; Reason: not a first-launch Vanilla dependency.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0684 — `crates/horizon-client-render/src/lod/mesh.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ab6a940cb915d6b307bb4036937b9b8517fdc50c`
3. **Size:** 67,610 bytes
4. **Coverage:** Full source through EOF in five contiguous ranges ending at 1601–EOF.
5. **Purpose:** Builds far-terrain mesh from sampled columns/spans.
6. **Dependencies / cross-references:** LOD samples/tiles, generator, worker pool, cache and renderer upload.
7. **Implementation / logic:** Finds exposed faces, merges rectangles, emits geometry and handles packing fallback.
8. **Findings:** Tile-edge, span ordering, neighbor and winding invariants are version-specific; not a normal chunk mesher.
9. **RustChunk relevance:** Optional / not required for initial Vanilla playability.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-feature, Version-specific; Reason: not a first-launch Vanilla dependency.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0685 — `crates/horizon-client-render/src/lod/packed.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c62ad33f321b26a477dbd7a9ed490c31ed7ce777`
3. **Size:** 16,247 bytes
4. **Coverage:** Full text through EOF; 16,247 bytes.
5. **Purpose:** Packs far-terrain quads into 24-byte records.
6. **Dependencies / cross-references:** LOD samples/tiles, generator, worker pool, cache and renderer upload.
7. **Implementation / logic:** Accepts compact form only when reconstructed vertices match original bits; otherwise spills full vertices.
8. **Findings:** CPU/GPU decoder and arena index contract must stay bit-identical.
9. **RustChunk relevance:** Optional / not required for initial Vanilla playability.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-feature, Version-specific; Reason: not a first-launch Vanilla dependency.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0686 — `crates/horizon-client-render/src/lod/samples.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ef02208f0aeaa3f16c490e3d692dd6b5d255aa10`
3. **Size:** 3,682 bytes
4. **Coverage:** Full text through EOF; 3,682 bytes.
5. **Purpose:** Shard-based shared LOD sample snapshots.
6. **Dependencies / cross-references:** LOD samples/tiles, generator, worker pool, cache and renderer upload.
7. **Implementation / logic:** 8×8 tile shards, Arc clones and copy-on-write updates.
8. **Findings:** Hot-shard churn with retained snapshots can duplicate allocations.
9. **RustChunk relevance:** Optional / not required for initial Vanilla playability.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-feature, Version-specific; Reason: not a first-launch Vanilla dependency.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0687 — `crates/horizon-client-render/src/logging.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a8529bcd345b20d891807f9a0740f7f61b50fc1a`
3. **Size:** 41,463 bytes
4. **Coverage:** Full source through EOF in contiguous ranges ending at 801–EOF.
5. **Purpose:** File logging, Android logcat, rollover, rate limiting, memory tap and crash reporting.
6. **Dependencies / cross-references:** HUD atlas, settings/menu consumers, NBT or diagnostic subsystem.
7. **Implementation / logic:** Creates sinks, routes events, suppresses floods and rotates daily logs.
8. **Findings:** Some fallback writes may lack equivalent locking; rollover reads whole current log into memory, peak RAM depends on log size.
9. **RustChunk relevance:** Potential later subsystem requiring target-version adaptation.
10. **Decision:** Primary: Rewrite required; Qualifiers: Android-diagnostics, Locking, Memory; Reason: useful behavior requires Android-private paths and bounded rollover.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0688 — `crates/horizon-client-render/src/mark_sprite.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8d5a3f44a8f032c8d8adae8838327cba86e9afc2`
3. **Size:** 550 bytes
4. **Coverage:** Full text through EOF; 550 bytes.
5. **Purpose:** Embeds Horizon brand mark as HUD sprite.
6. **Dependencies / cross-references:** HUD atlas, settings/menu consumers, NBT or diagnostic subsystem.
7. **Implementation / logic:** Decodes included project PNG into one atlas entry.
8. **Findings:** Horizon branding, not a Minecraft resource; omit from Vanilla renderer.
9. **RustChunk relevance:** Optional / not required for initial Vanilla playability.
10. **Decision:** Primary: Unnecessary; Qualifiers: Branding, Horizon-specific; Reason: unrelated project branding is not Minecraft content.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0689 — `crates/horizon-client-render/src/menu_blur.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ff0a0aab10027a071fa4560fe367546c8d1a69d6`
3. **Size:** 23,545 bytes
4. **Coverage:** Full source through EOF in ranges 1–400 and 401–EOF.
5. **Purpose:** Six-pass menu background box blur and paused-frame cache.
6. **Dependencies / cross-references:** Menu rendering pipeline, GPU textures/pipelines and UI style.
7. **Implementation / logic:** Ping-pong render targets; three horizontal/vertical rounds; optional half-size software path.
8. **Findings:** Optional visual polish; texture memory/bandwidth and surface format/copy constraints.
9. **RustChunk relevance:** Optional / not required for initial Vanilla playability.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-feature, Version-specific; Reason: not a first-launch Vanilla dependency.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0690 — `crates/horizon-client-render/src/menu_blur.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d8b15fa94478a46a2dd06f0081ab932b259b10c9`
3. **Size:** 1,151 bytes
4. **Coverage:** Full text through EOF; 1,151 bytes.
5. **Purpose:** WGSL single directional box-blur shader.
6. **Dependencies / cross-references:** Menu rendering pipeline, GPU textures/pipelines and UI style.
7. **Implementation / logic:** Full-screen triangle and averaged bilinear samples across configured radius.
8. **Findings:** Assumes sane radius/nonzero dimensions and filterable texture; host pipeline ABI required.
9. **RustChunk relevance:** Optional / not required for initial Vanilla playability.
10. **Decision:** Primary: Unnecessary; Qualifiers: Optional-feature, Version-specific; Reason: not a first-launch Vanilla dependency.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0691 — `crates/horizon-client-render/src/menu_style.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4a3f24c9e74a6b339a1d73e40432c1ddc2944068`
3. **Size:** 4,756 bytes
4. **Coverage:** Full text through EOF; 4,756 bytes.
5. **Purpose:** Global Horizon menu/overlay palette.
6. **Dependencies / cross-references:** Menu rendering pipeline, GPU textures/pipelines and UI style.
7. **Implementation / logic:** Once-only style initialization and named colors.
8. **Findings:** Theme/UI-only global singleton; not native Minecraft UI.
9. **RustChunk relevance:** Potential later subsystem requiring target-version adaptation.
10. **Decision:** Primary: Adaptable; Qualifiers: Version-specific, Optional-future; Reason: concepts may transfer only after target-version comparison.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0692 — `crates/horizon-client-render/src/mesher/fluid.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c49671d01eaeae42936e71b04983ff1054b56d45`
3. **Size:** 25,241 bytes
4. **Coverage:** Full source through EOF in ranges 1–400 and 401–EOF.
5. **Purpose:** Fluid tessellation for water/lava/custom fluid faces.
6. **Dependencies / cross-references:** Terrain mesher, block/fluid state, sprite registry, section mesh and optional mod callback API.
7. **Implementation / logic:** Corner heights, side occlusion, flow orientation, lighting and sprite selection.
8. **Findings:** Comparison record reports 26/343 water-top mismatches; exact 1.20.1 fluid algorithm must be re-derived.
9. **RustChunk relevance:** Potential later subsystem requiring target-version adaptation.
10. **Decision:** Primary: Adaptable; Qualifiers: Terrain-core, Parity-unproven; Reason: fluid meshing is needed but this exact algorithm has comparison mismatches.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0693 — `crates/horizon-client-render/src/mesher/leaf_culling.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `bd3585be4e3d719f2a903064da2b8ed0ebef7c3f`
3. **Size:** 25,104 bytes
4. **Coverage:** Full source through EOF in ranges 1–400 and 401–EOF.
5. **Purpose:** Leaf solidifying/hiding classification from padded block snapshot.
6. **Dependencies / cross-references:** Terrain mesher, block/fluid state, sprite registry, section mesh and optional mod callback API.
7. **Implementation / logic:** Builds unknown/open/leaf/opaque mask then bounded BFS connectivity.
8. **Findings:** Depends on padding and snapshot freshness; CPU/scratch memory cost per section.
9. **RustChunk relevance:** Potential later subsystem requiring target-version adaptation.
10. **Decision:** Primary: Adaptable; Qualifiers: Version-specific, Optional-future; Reason: concepts may transfer only after target-version comparison.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0694 — `crates/horizon-client-render/src/mesher/leaf_culling_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `1dc93738ca1e70369a5f312a0fba714686299d7b`
3. **Size:** 12,529 bytes
4. **Coverage:** Full source through EOF in ranges 1–400 and 401–EOF.
5. **Purpose:** Leaf-culling regression fixtures.
6. **Dependencies / cross-references:** Terrain mesher, block/fluid state, sprite registry, section mesh and optional mod callback API.
7. **Implementation / logic:** Tests canopy/open/opaque/unknown neighborhoods and generated resource cases.
8. **Findings:** Some ignored/daily/resource-dependent; not executed.
9. **RustChunk relevance:** Optional / not required for initial Vanilla playability.
10. **Decision:** Primary: Unnecessary; Qualifiers: Test-only, Version-specific; Reason: source tests were inspected but not executed.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0695 — `crates/horizon-client-render/src/mesher/lighting.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9aaf1716c9e1aa880e37576057d06698cbb4f280`
3. **Size:** 21,576 bytes
4. **Coverage:** Full source through EOF in ranges 1–400 and 401–EOF.
5. **Purpose:** Terrain block/sky light, directional shade and smooth ambient occlusion.
6. **Dependencies / cross-references:** Terrain mesher, block/fluid state, sprite registry, section mesh and optional mod callback API.
7. **Implementation / logic:** Samples padded block/light arrays and computes face shade/AO weights.
8. **Findings:** Index validity and padded bounds are caller invariants; calculations are version-specific and need 1.20.1 rewrite.
9. **RustChunk relevance:** Potential later subsystem requiring target-version adaptation.
10. **Decision:** Primary: Rewrite required; Qualifiers: Terrain-core, Version-specific; Reason: essential terrain lighting must be re-derived for 1.20.1.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0696 — `crates/horizon-client-render/src/mesher/mod_geometry.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f4ee26dafcdff7854f4da64588dd8cde7e970cb4`
3. **Size:** 11,956 bytes
4. **Coverage:** Full text through EOF; 11,956 bytes.
5. **Purpose:** Bounded mod-generated section geometry callback API.
6. **Dependencies / cross-references:** Terrain mesher, block/fluid state, sprite registry, section mesh and optional mod callback API.
7. **Implementation / logic:** Registers callbacks, validates geometry/resources, enforces per-renderer and global budgets, catches callback panic.
8. **Findings:** Limits 262,144 quads/section, 32 MiB/section, 128 MiB in-flight; u16 layer narrowing needs validation.
9. **RustChunk relevance:** Potential later subsystem requiring target-version adaptation.
10. **Decision:** Primary: Adaptable; Qualifiers: Mod-API, Callback-safety; Reason: optional mod APIs need stronger validation and lifecycle rules.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0697 — `crates/horizon-client-render/src/mesher/mod_geometry_diagnostic_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `64f925ca927b085c36e758d17e49cb309a6a68c4`
3. **Size:** 887 bytes
4. **Coverage:** Full text through EOF; 887 bytes.
5. **Purpose:** Tests bounded Unicode diagnostic messages for mod geometry.
6. **Dependencies / cross-references:** Terrain mesher, block/fluid state, sprite registry, section mesh and optional mod callback API.
7. **Implementation / logic:** Long Unicode sprite identifier test validates bounded rejection diagnostics.
8. **Findings:** Test-only and narrow; not executed.
9. **RustChunk relevance:** Optional / not required for initial Vanilla playability.
10. **Decision:** Primary: Unnecessary; Qualifiers: Test-only, Version-specific; Reason: source tests were inspected but not executed.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0698 — `crates/horizon-client-render/src/mesher/mod_geometry_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c19b0c06c3fac8813154cdfd7f7d59c24a4fc346`
3. **Size:** 12,269 bytes
4. **Coverage:** Full source through EOF in ranges 1–400 and 401–EOF.
5. **Purpose:** Mod geometry registration/validation/budget tests.
6. **Dependencies / cross-references:** Terrain mesher, block/fluid state, sprite registry, section mesh and optional mod callback API.
7. **Implementation / logic:** Tests valid/invalid quads, mapping, callback failure/panic and budget release.
8. **Findings:** Some resource-backed/ignored daily; not executed.
9. **RustChunk relevance:** Optional / not required for initial Vanilla playability.
10. **Decision:** Primary: Unnecessary; Qualifiers: Test-only, Version-specific; Reason: source tests were inspected but not executed.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0699 — `crates/horizon-client-render/src/mesher/mod_tint.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c75541e43a7b0f7dae3dc1cc3d2444a2ed6c1c92`
3. **Size:** 15,433 bytes
4. **Coverage:** Full text through EOF; 15,433 bytes.
5. **Purpose:** Mod block tint source and biome color resolver registry.
6. **Dependencies / cross-references:** Terrain mesher, block/fluid state, sprite registry, section mesh and optional mod callback API.
7. **Implementation / logic:** OnceLock callback registry, state/layer mapping and tint application.
8. **Findings:** Biome resolver panic caught; direct BlockTintSource callback in ask() lacks equivalent containment; state/layer bounds and reload lifecycle need review.
9. **RustChunk relevance:** Potential later subsystem requiring target-version adaptation.
10. **Decision:** Primary: Adaptable; Qualifiers: Mod-API, Callback-safety; Reason: optional mod APIs need stronger validation and lifecycle rules.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0700 — `crates/horizon-client-render/src/mesher/mod_tint_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e5ca9249d66b8b3efcc9405bf74c8e3bb2e97a6f`
3. **Size:** 20,134 bytes
4. **Coverage:** Full source through EOF in ranges 1–400 and 401–EOF.
5. **Purpose:** Mod tint registration and callback tests.
6. **Dependencies / cross-references:** Terrain mesher, block/fluid state, sprite registry, section mesh and optional mod callback API.
7. **Implementation / logic:** Exercises mappings, color resolution, fallbacks and resolver panic.
8. **Findings:** No matching direct BlockTintSource panic test observed; tests not executed.
9. **RustChunk relevance:** Optional / not required for initial Vanilla playability.
10. **Decision:** Primary: Unnecessary; Qualifiers: Test-only, Version-specific; Reason: source tests were inspected but not executed.
11. **Target-version implications:** The Starling snapshot is newer than Minecraft Java 1.20.1; do not treat its API, defaults or output as target-version truth.
12. **Follow-up checks:** Compare with authoritative 1.20.1 source, validate caller invariants and run deterministic unit/property/GPU tests only after the corresponding RustChunk subsystem exists.
13. **RustChunk implementation mapping:** Potential future isolated subsystem; keep outside initial Vanilla startup unless explicitly listed as a milestone.
14. **Evidence required before adoption:** 1.20.1 reference-source mapping, boundary/error fixtures and Android device memory/performance results where applicable.
15. **Completion state:** COMPLETE_STATIC

## 0701 — `crates/horizon-client-render/src/mesher/opaque_ice_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ef3e24de459637679af4dd6b0d15cb9b81076373`
3. **Size:** 4,939 bytes
4. **Coverage:** 1–149 EOF (149 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Ignored resource-backed regression tests for opaque ice culling and layer classification in terrain meshing, covering regular ice, opaque-ice mode, adjacent ice faces, slime leaves and frosted ice.
6. **Dependencies / cross-references:** Mesher fixtures, pinned Starling 26.3 prepared resources, terrain render layers and ice block states.
7. **Implementation / logic:** Builds small chunk fixtures and invokes the mesher to inspect emitted face layers and visibility for ice variants.
8. **Findings:** No production logic is present. Tests depend on a prepared 26.3 resource fixture and are marked ignored; they are not executed and do not establish 1.20.1 behavior.
9. **RustChunk relevance:** Reference for the translucent/opaque face rules a future 1.20.1 mesher must implement; not a runtime dependency.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Version-specific, Fixture-dependent; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Starling snapshot is Minecraft 26.3; rebuild ice and leaf render-layer expectations against exact 1.20.1 block-state rules.
12. **Follow-up checks:** Create equivalent 1.20.1 registry/resource fixtures and assert ice face-layer/culling behavior.
13. **RustChunk implementation mapping:** Reference tests for terrain meshing parity only.
14. **Evidence required before adoption:** Pinned 1.20.1 block registry fixture, deterministic mesher tests, face-layer assertions and executed test results.
15. **Completion state:** COMPLETE_STATIC

## 0702 — `crates/horizon-client-render/src/mesher/packed.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `1b75e8e0b06a17e301400066a1f5c15d4117e1a2`
3. **Size:** 16,204 bytes
4. **Coverage:** 1–424 EOF (424 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Packs four compatible solid terrain vertices into six u32 words (24 bytes), reconstructing their position/UV/light/color information exactly; incompatible quads spill to full vertices.
6. **Dependencies / cross-references:** TerrainVertex layout, fixed-point block coordinates and UVs, per-quad tint metadata, light values, padded index and mesh buffer layout.
7. **Implementation / logic:** `pack_quad` verifies grid-aligned positions, plane/corners, UV/light step constraints and tint/color reconstruction, then compares reconstructed vertices; placement/layout helpers interleave packed records and spill vertices.
8. **Findings:** Fast-path helpers depend on strict bit-level invariants. `layout_into` zips quads and tints without checking equal lengths; `place_into` assumes records correspond to quads. `packed_vertex` assumes a corner index 0..3, and grouping relies on complete groups of four. These are caller-contract risks unless all call sites enforce them.
9. **RustChunk relevance:** Potential mobile memory/bandwidth optimization after the base mesh format is stable; not required for correct 1.20.1 terrain rendering.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Renderer-optimization, Version-specific, Reference; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Encoding and vertex ABI are Starling-specific; rederive after the 1.20.1 vertex format is fixed.
12. **Follow-up checks:** Validate slice lengths, quad counts, spill indexing, corner ranges and byte-exact reconstruction under the new layout.
13. **RustChunk implementation mapping:** Optional `PackedTerrainQuad` fast path with checked slice lengths and unpacked fallback.
14. **Evidence required before adoption:** Property/boundary tests for every pack predicate, exact packed/unpacked vertex parity, malformed input handling and Galaxy A22 profiling.
15. **Completion state:** COMPLETE_STATIC

## 0703 — `crates/horizon-client-render/src/mesher/particle_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `353c05a806e6bed283356f28d01d9d388bcb08c3`
3. **Size:** 4,142 bytes
4. **Coverage:** 1–110 EOF (110 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Tests particle vertex construction and block-tint behavior for the terrain particle path.
6. **Dependencies / cross-references:** Particle renderer, block color/tint resolver, terrain vertex data and prepared resource bundle.
7. **Implementation / logic:** Creates deterministic block/particle examples and asserts particle vertex/tint output, including color source expectations.
8. **Findings:** Both tests can return early when the prepared resource bundle is missing; a test run may report success without exercising assertions unless fixture presence is independently required.
9. **RustChunk relevance:** Reference for particle tint and vertex contracts; no production dependency.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Version-specific, Fixture-dependent; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Recreate particle/tint fixtures using the exact 1.20.1 registry and world data.
12. **Follow-up checks:** Make missing required fixtures fail or explicitly skip, not pass; port the semantic particle/tint assertions.
13. **RustChunk implementation mapping:** Test-plan reference for `ParticleRenderer` and terrain tint sampling.
14. **Evidence required before adoption:** Executed 1.20.1 fixture tests with fixture-presence assertions and parity values.
15. **Completion state:** COMPLETE_STATIC

## 0704 — `crates/horizon-client-render/src/mesher/reuse_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b118bd6554df98796f7acf4370b7a4bb425c73c8`
3. **Size:** 23,592 bytes
4. **Coverage:** 1–400, 401–579 EOF (579 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Tests padded neighborhood buffers and reuse of block/light data across chunk sections, including reference-vs-reused output comparisons.
6. **Dependencies / cross-references:** Mesher scratch buffers, padded section indexing, block/light storage, chunk neighbor/halo data and optional shader-pack fixtures.
7. **Implementation / logic:** Exercises every cell/halo offset, resets absent neighbors, compares random block/light patterns with a reference path, and includes ignored shader-pack lighting and microbench cases.
8. **Findings:** Tests only; no tests were executed. Opt-in cases require prepared resources or benchmark settings. Core invariants are padding correctness, edge reset and no stale neighbor state.
9. **RustChunk relevance:** Reference for allocation reuse and section-neighborhood correctness; not a production feature.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Version-specific, Performance-fixture; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Recreate the same invariants over a 1.20.1 section and light-storage representation.
12. **Follow-up checks:** Port randomized reference parity, missing-neighbor reset and buffer reuse tests; benchmark separately.
13. **RustChunk implementation mapping:** Test coverage for reusable mesher scratch and padded block/light buffers.
14. **Evidence required before adoption:** Executed deterministic randomized tests, edge tests and profiling on the target branch/device.
15. **Completion state:** COMPLETE_STATIC

## 0705 — `crates/horizon-client-render/src/mesher/sides.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `42e0954715625405fcb201252fd9b0f1c1a3a147`
3. **Size:** 29,915 bytes
4. **Coverage:** 1–790 EOF (790 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Defines face bucketing, visibility decisions and deterministic sorting for opaque/cutout/translucent terrain parts.
6. **Dependencies / cross-references:** Terrain quads, face direction/winding, opacity/render layers, camera ordering inputs, thread-local sort scratch and mesh part indices.
7. **Implementation / logic:** Computes directional buckets and visibility thresholds, maps quads to face/orientation groups, and sorts translucent or opaque parts using total float ordering and stable in-bucket indices.
8. **Findings:** The packed sort/index representation has a 24-bit per-bucket index invariant (debug-asserted); a release build must preserve the bound or avoid truncating indices. Ordering semantics and thresholds must be re-derived for 1.20.1.
9. **RustChunk relevance:** Relevant to terrain face culling and ordering, especially translucent block rendering, but version parity is unproven.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Terrain-core, Version-specific, Sorting-invariant; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Starling bucket order and vertex winding are not assumed to match 1.20.1.
12. **Follow-up checks:** Verify direction ordering, winding, bucket boundaries, tie stability, index capacity and translucent ordering against 1.20.1.
13. **RustChunk implementation mapping:** Candidate terrain face classifier and translucent-sort subsystem with explicit capacity checks.
14. **Evidence required before adoption:** Golden geometry fixtures, randomized comparator tests, translucent overlap scenes and checked index-capacity policy.
15. **Completion state:** COMPLETE_STATIC

## 0706 — `crates/horizon-client-render/src/mesher/source_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a5db3e9e128d41e587c3ddc034501c0554958626`
3. **Size:** 10,375 bytes
4. **Coverage:** 1–314 EOF (314 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Tests `TerrainSource` construction and propagation of source metadata through the mesher.
6. **Dependencies / cross-references:** Temporary resource fixtures, block registry/state definitions, fluid/biome source properties and mesh-source preparation.
7. **Implementation / logic:** Builds controlled source fixtures and asserts source selection, material/tint ownership and edge metadata across terrain cases.
8. **Findings:** Tests only; no test execution. Fixture cleanup and failure-before-cleanup behavior should be checked when adopting the harness.
9. **RustChunk relevance:** Reference for how biome, fluid and block metadata reach meshing.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Version-specific; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Port source propagation cases using RustChunk's 1.20.1 registry, chunk and fluid model.
12. **Follow-up checks:** Recreate tests for normal blocks, fluids, biome data and source transitions.
13. **RustChunk implementation mapping:** Regression tests for `TerrainSource` and mesher input construction.
14. **Evidence required before adoption:** Executed 1.20.1 fixture tests for block, fluid, biome and source transitions.
15. **Completion state:** COMPLETE_STATIC

## 0707 — `crates/horizon-client-render/src/mesher/tint_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `1a732fa7be14f373701e3784a71d68a16f7b26a9`
3. **Size:** 14,978 bytes
4. **Coverage:** 1–393 EOF (393 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Tests block tint sampling, colormap lookup, blend behavior and tint source selection for terrain vertices.
6. **Dependencies / cross-references:** Biome tint resolver, colormap images, source ownership, optional pack expressions and mesh tint output.
7. **Implementation / logic:** Uses synthetic maps and block/biome data to test transparent fallback, cross-edge blending, biome colors and cache/share behavior; a costly square shortcut test is ignored.
8. **Findings:** Tests only and not executed. The ignored case requires prepared resources; a fixture helper without Drop-based cleanup can leave temporary files if it panics.
9. **RustChunk relevance:** Reference for grass/foliage/water tint and biome colormap requirements.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Version-specific, Optional-feature; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Exact color sources, blend modes and biome data must be checked against 1.20.1.
12. **Follow-up checks:** Port semantic tint cases and keep shader-pack expressions optional.
13. **RustChunk implementation mapping:** Regression tests for a target-version BlockTintSource and colormap blending.
14. **Evidence required before adoption:** Executed golden colormap tests, edge blending and fallback tests with pinned 1.20.1 biome data.
15. **Completion state:** COMPLETE_STATIC

## 0708 — `crates/horizon-client-render/src/mesher/visibility_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `101406666db2f06558d85a8209b7f5f85d8b1e02`
3. **Size:** 11,915 bytes
4. **Coverage:** 1–354 EOF (354 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Tests mesher visibility flood-fill and optimized row-fill traversal against a reference connectivity implementation.
6. **Dependencies / cross-references:** Chunk-section visibility bitsets, six-axis neighbor connectivity, row/plane filling, random mazes and benchmark harness.
7. **Implementation / logic:** Compares fast visibility expansion with a simple reference over synthetic sections, random occupancy and octant patterns; contains an ignored benchmark.
8. **Findings:** Test-only evidence; the corpus is useful but does not establish runtime performance or behavior on 1.20.1 without execution.
9. **RustChunk relevance:** Reference for chunk-section visibility and occlusion regression tests.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Version-specific; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Visibility partitioning and face connectivity must be compared with the 1.20.1 renderer model.
12. **Follow-up checks:** Rebuild the reference algorithm and run randomized connectivity parity tests after porting.
13. **RustChunk implementation mapping:** Test suite for section visibility and flood-fill/row-fill behavior.
14. **Evidence required before adoption:** Executed deterministic/randomized connectivity tests and scene-level occlusion tests.
15. **Completion state:** COMPLETE_STATIC

## 0709 — `crates/horizon-client-render/src/minimap.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b76b11ecc7e28d61c2c86e077bd79b638b401ea4`
3. **Size:** 22,986 bytes
4. **Coverage:** 1–400, 401–686 EOF (686 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Implements an optional 128×128 minimap from 16×16 chunk tiles, including surface/underground layer selection, map colors, wall markers, height and water-depth shading.
6. **Dependencies / cross-references:** BlockFacts palette, chunk section data, world revisions, chunk load set, map-color table, player view/yaw and time-budgeted tile cache.
7. **Implementation / logic:** Scans nearby chunks nearest-first, caches per-column color/height/depth, rescans changed tiles after cooldown and recomposes only after view/tile changes.
8. **Findings:** `scan_column` loops while `y > bottom`, omitting the chunk's bottommost block from surface scan and water-depth traversal. Public `View.blocks_per_pixel` is consumed without validating finite-positive values. Exact impact depends on dimension bottom semantics, but the boundary omission is visible in the loop.
9. **RustChunk relevance:** Optional HUD/map feature, not needed to boot or play Vanilla 1.20.1.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional-future, Version-specific, Boundary-risk; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** MapColor IDs, min build height and map shading must be validated against exact 1.20.1 rules.
12. **Follow-up checks:** Test blocks/fluids at min_y, negative-height dimensions, zero/negative/non-finite zoom, revision changes and chunk-unload boundaries.
13. **RustChunk implementation mapping:** Future optional minimap module after first playable client is stable.
14. **Evidence required before adoption:** 1.20.1 MapColor parity tests, lower-bound chunk tests, finite-positive view validation, pixel-oracle and Android CPU/memory profiling.
15. **Completion state:** COMPLETE_STATIC

## 0710 — `crates/horizon-client-render/src/mipmap.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e1220d8ce8221bc4ad372a37b1f75a1d23ecef5e`
3. **Size:** 16,341 bytes
4. **Coverage:** 1–400, 401–475 EOF (475 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Generates sprite mip levels with linear-light RGB averaging, cutout alpha-coverage scaling and optional Bayer dithering for high-resolution cutout textures.
6. **Dependencies / cross-references:** RGBA image buffers, texture metadata (`.mcmeta` strategy/native size/alpha bias), alpha-test threshold semantics and color-space lookup tables.
7. **Implementation / logic:** Supports mean, cutout, strict-cutout and dark-cutout modes; uses 4×4 alpha coverage sampling, BFS color solidification, five-step alpha-scale search, resizing and ordered dithering.
8. **Findings:** Public Image fields permit inconsistent width/height/pixel count; generator paths index the pixel vector based on dimensions. Width/height below 2 can invalidate coverage loops/denominator, and requested mip levels are not clamped to available nonzero dimensions. Treat these as input-contract risks until caller guarantees are verified.
9. **RustChunk relevance:** Mip generation is relevant to texture quality, but this metadata and algorithm must be checked against 1.20.1 resource rules.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Texture-pipeline, Input-validation, Version-specific; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Re-derive accepted .mcmeta strategy names, alpha test behavior and mip-chain semantics for 1.20.1.
12. **Follow-up checks:** Validate nonzero dimensions, checked width×height, exact pixel count, max dimensions and mip level clamp before processing.
13. **RustChunk implementation mapping:** Candidate CPU texture mip generator with validated image buffer and target-version settings.
14. **Evidence required before adoption:** Dimension/overflow tests, small/rectangular image cases, alpha coverage golden tests, color-space parity, allocation limits and Android profiling.
15. **Completion state:** COMPLETE_STATIC

## 0711 — `crates/horizon-client-render/src/mod_animations.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e7786a22f1560bd7142656d40d9b124e7358cbc0`
3. **Size:** 21,601 bytes
4. **Coverage:** 1–300, 301–513 EOF (513 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Loads and parses NeoForge-style mod keyframe animations from resource packs, mapping built-in position/rotation/scale targets and registered mod targets/interpolations into animation holders.
6. **Dependencies / cross-references:** ResourceSource, serde_json values, mod API registration tables, animation channels/keyframes, ModelPart pose application and resource reload lifecycle.
7. **Implementation / logic:** Registers target/interpolation IDs once; parses length/loop/animations, validates finite f32-compatible values, converts built-in units, groups channels by bone and indexes registered types in a u16 table.
8. **Findings:** Parser accepts any finite timestamp regardless of animation length or keyframe ordering; it does not explicitly reject negative or out-of-range keyframes. This may be intentional sampling behavior but needs contract validation. Registrations are global once-per-process state and are not cleared on pack reload.
9. **RustChunk relevance:** Optional mod animation integration; vanilla exported animations use a separate reader.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Mod-API, Version-specific, Resource-pack-specific; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Starling's NeoForge 26.3 mod animation schema and target IDs are not assumed to match 1.20.1.
12. **Follow-up checks:** Check exact 1.20.1 animation schema, timestamp ordering/range semantics, reload ownership and mod registration lifecycle.
13. **RustChunk implementation mapping:** Optional future mod-animation adapter; keep built-in 1.20.1 animation path separate.
14. **Evidence required before adoption:** 1.20.1 parity fixtures, malformed JSON, timestamps below/above length or out-of-order, reload lifecycle and pose golden values.
15. **Completion state:** COMPLETE_STATIC

## 0712 — `crates/horizon-client-render/src/mod_block_state_models.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d0ba8897ff23d778e739a52abc671cf56db82674`
3. **Size:** 4,883 bytes
4. **Coverage:** 1–123 EOF (123 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Provides a mod API for registered typed block-state definition types and asks the owning native mod to choose a model for each state.
6. **Dependencies / cross-references:** Mod API hooks and registration context, block property schemas, JSON-to-NBT conversion, Variant model definitions and resource-loading phase ownership.
7. **Implementation / logic:** Validates a registered namespace ID, converts config JSON into NBT, dispatches the mod hook and checks returned picks for out-of-range states, duplicate picks, malformed variants and empty answers.
8. **Findings:** Custom native-mod blockstate definitions are optional; registration is process-global and has no reset in this module. Pick checks protect state indices but depend on mod hook dispatch/ownership checks elsewhere.
9. **RustChunk relevance:** Not needed in the Vanilla first milestone; exact mod extension compatibility is version-bound.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Mod-API, Version-specific, Optional-future; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** NeoForge typed definition events and ownership semantics need separate 1.20.1 compatibility review.
12. **Follow-up checks:** Revisit only after base 1.20.1 blockstate variants/multipart are correct; verify hook owner isolation and reload lifecycle.
13. **RustChunk implementation mapping:** Optional native-mod typed blockstate adapter, isolated from vanilla state binding.
14. **Evidence required before adoption:** Hook ownership, invalid/duplicate state indices, schema mismatch and reload tests.
15. **Completion state:** COMPLETE_STATIC

## 0713 — `crates/horizon-client-render/src/mod_block_state_models_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `14feda6ac5d809e9f03dcccf50bc96115093ec34`
3. **Size:** 10,609 bytes
4. **Coverage:** 1–291 EOF (291 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Tests custom native-mod blockstate model selection, state-slot validation, reload behavior, typed overlays over vanilla definitions and refusal behavior.
6. **Dependencies / cross-references:** picked helper, BlockRegistry ordering, ResourceSource fixtures, StateModels model bake and native hook dispatch.
7. **Implementation / logic:** Creates a two-state lamp fixture and asserts exact state-to-model mapping, repeated pack reload, typed layer replacement and malformed/unregistered type refusal.
8. **Findings:** Test-only coverage; not executed. Fixtures exercise optional NeoForge-style hooks and Starling-specific state/registry behavior, not 1.20.1 vanilla semantics.
9. **RustChunk relevance:** Useful test design for per-state blockstate mapping; not production logic.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Mod-API, Version-specific; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Per-state and partial-layer principles may transfer, but mod event API does not transfer to Vanilla.
12. **Follow-up checks:** Retain per-state/partial-layer invariants when writing 1.20.1 blockstate tests; omit mod hooks from base path.
13. **RustChunk implementation mapping:** Regression suite for state-model binding and overlay precedence.
14. **Evidence required before adoption:** Executed tests for registered/unregistered/invalid state responses and pack-layer precedence on target branch.
15. **Completion state:** COMPLETE_STATIC

## 0714 — `crates/horizon-client-render/src/mod_browser.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `6ff82d6eb76f7c64f08d8a88c56cbcf767dee734`
3. **Size:** 6,191 bytes
4. **Coverage:** 1–190 EOF (190 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Defines data and filtering logic for an optional online mod-browser UI, including listing fields, search, installed version and description-to-plain-text conversion.
6. **Dependencies / cross-references:** Registry listing fields, mod IDs/tags/categories/authors, UI browser state and markdown display helper.
7. **Implementation / logic:** Search lowercases and scans name/id/summary/authors/categories/tags; plain_lines strips headings/emphasis/fences and turns links into visible text; has_update compares installed and offered versions.
8. **Findings:** `has_update` returns true for any unequal version, including an installed version newer than the registry's offered version; it is not a semantic newer-version check. `plain_lines` is a lightweight Markdown flattener and does not parse nested URL parentheses or full CommonMark.
9. **RustChunk relevance:** Online mod discovery and registry UI are not needed for a first Vanilla 1.20.1 launch.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional-feature, Network/UI, Version-specific; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Registry/version semantics and network trust require independent target/product decisions.
12. **Follow-up checks:** Define semantic version ordering/downgrade policy, registry trust, URL safety and supported Markdown subset if this optional feature is retained.
13. **RustChunk implementation mapping:** Optional mod registry browser, separate from base launcher/game loading.
14. **Evidence required before adoption:** Tests for newer/equal/older installed versions, malformed versions, URL handling, Markdown edge cases and registry trust.
15. **Completion state:** COMPLETE_STATIC

## 0715 — `crates/horizon-client-render/src/mod_chunk_tickets.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `140946d6e7a22b969f11cf2b7237bd91ef40417e`
3. **Size:** 9,520 bytes
4. **Coverage:** 1–242 EOF (242 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Tracks chunk tickets held by native mods, including per-controller/per-owner chunk claims and tickets that force natural spawning.
6. **Dependencies / cross-references:** ModTicket/TicketOwner, ControllerTickets validation API, chunk streaming forced set, save/load validation and per-chunk counters.
7. **Implementation / logic:** Stores held tickets in an ordered set, counts total and natural-spawn tickets per chunk, separates unvalidated saved tickets, exposes per-controller views and ticket removals.
8. **Findings:** Per-chunk counts use unchecked u32 increments/decrements and assume set/counters remain consistent. Overflow is remote but should be guarded if untrusted mods can generate very large ticket counts; validation of deserialized tickets is delegated to the controller validation path.
9. **RustChunk relevance:** Optional mod chunk-forcing/spawning feature, not required for Vanilla first playability.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Mod-API, Version-specific, Optional-future; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Ticket controller persistence and validation semantics are extension-specific and must not be assumed to match Vanilla chunk tickets.
12. **Follow-up checks:** Verify save migration and ownership validation, deduplicate/limit mod tickets, and use checked counter updates if implemented.
13. **RustChunk implementation mapping:** Optional future ModChunkTicketStore, isolated from normal chunk loading.
14. **Evidence required before adoption:** Persistence round-trip, invalid owner/controller rejection, duplicate tickets, checked overflow and per-chunk aggregate invariants.
15. **Completion state:** COMPLETE_STATIC

## 0716 — `crates/horizon-client-render/src/mod_list.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `6dae27b91e9c48f634a8177f002d2bd3f36f9a07`
3. **Size:** 100 bytes
4. **Coverage:** 1–3 EOF (3 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Re-exports installed mod-list types from the shared mod-package crate for client use.
6. **Dependencies / cross-references:** `horizon_mod_package::mod_list` and the renderer/client module namespace.
7. **Implementation / logic:** Contains no implementation; exposes the upstream shared module unchanged.
8. **Findings:** Pure re-export. Its public API is tied to upstream mod-package structures and provides no Vanilla behavior.
9. **RustChunk relevance:** No direct relevance to the base Vanilla renderer.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Mod-API, Re-export-only; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** The module's package structures belong to the optional upstream mod ecosystem, not Minecraft 1.20.1 vanilla state.
12. **Follow-up checks:** Keep any required project-owned package metadata separate; do not import the upstream mod-package layer into Vanilla baseline.
13. **RustChunk implementation mapping:** No direct RustChunk implementation mapping.
14. **Evidence required before adoption:** Dependency/API review only if optional mod package/browser subsystem is approved.
15. **Completion state:** COMPLETE_STATIC

## 0717 — `crates/horizon-client-render/src/mod_model_loaders.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `35a4820ac6b258cecb8ce1ab4ba0ba1d04b1e40a`
3. **Size:** 8,603 bytes
4. **Coverage:** 1–232 EOF (232 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Bridges registered native-mod custom model loaders into model baking and validates each loader's quad response.
6. **Dependencies / cross-references:** Mod API loader registration/hooks, JSON-to-NBT conversion, ModelLibrary, LoaderGeometry/LoaderQuad and renderer model baking.
7. **Implementation / logic:** Dispatches only when hook listened, runs in registration phase, caps responses at 65,536 quads, rejects non-finite position/UV values and maps direction/texture metadata.
8. **Findings:** Checks are useful but do not validate tint_index against any consumer tint table or define a stricter texture identifier policy beyond trimming leading #; downstream callers must remain bounds-safe. API is optional mod functionality.
9. **RustChunk relevance:** No requirement for Vanilla 1.20.1 initial model loading.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Mod-API, Resource-validation, Version-specific; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** NeoForge model-loader hooks and the ModelLoaderQuad contract are not vanilla 1.20.1 assumptions.
12. **Follow-up checks:** If later supported, validate tint index/material identifiers at the hook boundary and keep a hard memory budget alongside quad-count limit.
13. **RustChunk implementation mapping:** Optional custom ModelLoaderRegistry separate from vanilla JSON model loading.
14. **Evidence required before adoption:** Malformed NBT, huge responses, invalid tint/material IDs, owner isolation, allocation ceilings and resource-reload tests.
15. **Completion state:** COMPLETE_STATIC

## 0718 — `crates/horizon-client-render/src/mod_pipelines.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8d211d600ed8c96f8250c483366b4faf6ea59b64`
3. **Size:** 22,201 bytes
4. **Coverage:** 1–300, 301–562 EOF (562 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Registers optional mod-provided WGSL render pipelines, composes a restricted shader ABI with generated vertex/fragment entry points, and validates it using Naga.
6. **Dependencies / cross-references:** Native mod pipeline registration, ResourceSource shader files, WGSL/Naga parser and validator, color-space helper functions, render pipeline handles and resource generation IDs.
7. **Implementation / logic:** Keeps one startup registration list; loads fragment WGSL per resource generation, validates function signature, forbids custom entry points/overrides/extra bindings/fragment access to vertex-only uniform, and tracks invalid/stale pipeline handles.
8. **Findings:** Validation and ABI are strong for this optional extension. Registration uniqueness/ownership is assumed to be enforced by upstream mod API dispatcher; slot-to-u32 conversion assumes registration list fits u32. Rendering color contract is Starling-specific.
9. **RustChunk relevance:** Shader-pack/mod render pipelines are not needed for Vanilla first playable build.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Mod-API, WGSL, Version-specific, Optional-future; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Starling custom render pipeline ABI and color encoding cannot be assumed compatible with a 1.20.1 renderer.
12. **Follow-up checks:** Revisit only after core terrain/render stages are stable; define a versioned shader ABI and validate registration/slot bounds.
13. **RustChunk implementation mapping:** Optional future ModRenderPipeline subsystem, never a base renderer dependency.
14. **Evidence required before adoption:** Naga ABI/property tests, malicious/large registrations, generation-stale handles, GPU refusal/revalidation behavior and color parity tests.
15. **Completion state:** COMPLETE_STATIC

## 0719 — `crates/horizon-client-render/src/mod_sprite_sources.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `777a56929b0bd6f028511ead0e180079efa42366`
3. **Size:** 9,106 bytes
4. **Coverage:** 1–256 EOF (256 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Registers optional native-mod atlas sprite source types and dispatches each source definition during atlas construction.
6. **Dependencies / cross-references:** Atlas source decoder/listing, mod API hook registry, ResourceSource identifiers, sprite output pixel buffers and later atlas generation.
7. **Implementation / logic:** Keeps unique mod namespace IDs; dispatches each registered source with atlas/config/previously-listed sprites and returns ordered outputs for replacement/add/remove processing.
8. **Findings:** Pixel dimensions and RGBA byte-count validation occur downstream by atlas source listing/generation rather than in this hook bridge; maintain one clear validation boundary and reject oversized allocations before copying.
9. **RustChunk relevance:** Custom sprite-source behavior is not a Vanilla first-milestone requirement.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Mod-API, Atlas-extension, Version-specific; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** NeoForge sprite-source types and registration hooks need a separate 1.20.1 extension compatibility decision.
12. **Follow-up checks:** Audit downstream atlas source dimension/byte checks and set maximum image dimensions/bytes before adopting any equivalent mod path.
13. **RustChunk implementation mapping:** Optional mod sprite-source extension, outside initial vanilla texture path.
14. **Evidence required before adoption:** Short/long/overflow RGBA payloads, zero dimensions, max dimensions, source ordering and duplicate sprite replacement tests.
15. **Completion state:** COMPLETE_STATIC

## 0720 — `crates/horizon-client-render/src/model_library.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `918573a47e27703f29fcded0ea66075e4527365b`
3. **Size:** 13,778 bytes
4. **Coverage:** 1–331 EOF (331 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Loads parsed cuboid resource models, resolves parent dependencies, shares model data between block/item libraries and supports auxiliary OBJ/MTL text reads under a content root.
6. **Dependencies / cross-references:** ResourceSource directory/archive readers, CuboidModel parser, ModelLibrary resolver, Sprite/model loaders and RootAssets sandboxing.
7. **Implementation / logic:** Pre-parses JSON models in parallel, resolves dependencies iteratively, can fail closed or substitute missing models, shares parsed models for block/item views and restricts auxiliary paths to lowercase resource identifiers without dot/dot-dot traversal.
8. **Findings:** Malformed model JSON is silently omitted by the initial ParsedModels::load map, so diagnostics may be lost until a later reference fails. RootAssets uses a strict safe path grammar; maintain it for archive/directory resource readers.
9. **RustChunk relevance:** Model parent resolution and shared resource caching are relevant to 1.20.1, but schema/loader behavior is version-sensitive.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Asset-resolution, Path-safety, Version-specific; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Rebuild CuboidModel/model-parent parsing against 1.20.1, including its exact missing-model and archive rules.
12. **Follow-up checks:** Add parse-error diagnostics, explicit resource identifier validation, cycle/parent depth limits and archive memory bounds.
13. **RustChunk implementation mapping:** Candidate project-owned ModelRepository for block/item model resolution.
14. **Evidence required before adoption:** Valid/invalid parent graph tests, cycle/depth limits, archive path traversal tests, error-reporting tests, reload behavior and heap measurements.
15. **Completion state:** COMPLETE_STATIC

## 0721 — `crates/horizon-client-render/src/models.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c2749b5cd5f2706d8c254ff3347d52709d593b35`
3. **Size:** 11,865 bytes
4. **Coverage:** 1–340 EOF (340 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Prepares a blockstate-driven inspection gallery, registers standalone model forms, and loads face visibility tables from prepared render data.
6. **Dependencies / cross-references:** StateModels catalog, parsed model library, block registry, Sprite atlas, prepared resource-root files, native-mod standalone registrations and render-definition/occlusion tables.
7. **Implementation / logic:** Bakes registry-selected models and optional standalone forms, reuses geometry, records gallery state placements, and constructs face visibility from prepared NBT collision/JSON render definitions.
8. **Findings:** Standalone name filter only checks non-empty namespace/path around a colon; full identifier/path validity is deferred. This module also contains an inspection gallery that is not gameplay simulation and must not be mistaken for core world rendering.
9. **RustChunk relevance:** Model-state preparation and visibility data inform block rendering; gallery and mod standalone registrations are optional tools/extensions.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Model-preparation, Version-specific, Optional-gallery; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Prepared model-state schemas and visibility tables must be regenerated/validated against the exact 1.20.1 registry and collision data.
12. **Follow-up checks:** Separate the gallery from actual asset preparation; validate identifiers, prepared-data schema/version and registry consistency before bake.
13. **RustChunk implementation mapping:** Candidate block-model preparation and face-visibility loader; exclude gallery output from first gameplay path.
14. **Evidence required before adoption:** 1.20.1 registry/model-state parity, schema validation, malformed names, standalone owner validation and occlusion fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0722 — `crates/horizon-client-render/src/models/catalog.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5f8698ffa1636e7347a726040ed17f40a66a3eca`
3. **Size:** 43,165 bytes
4. **Coverage:** 1–250, 251–500, 501–750, 751–1052 EOF (1,052 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Binds blockstate definitions to registry states, deduplicates transformed variants, bakes model geometry once, and provides seeded model choice, particle and render-bound queries.
6. **Dependencies / cross-references:** BlockRegistry state order/properties, blockstate variants/multipart/typed definitions, CompiledChoices, LegacyRandom position seeds, ParsedModels, Sprites and baked quad geometry.
7. **Implementation / logic:** Reads prepared model-state schemas, binds stacked pack definitions bottom-up, validates registry/schema ordering, resolves and bakes variants once, deduplicates transforms, supports partial/standalone models, exposes deterministic choices and caches geometry bounds.
8. **Findings:** Prepared schemas are assumed structurally valid; integer ranges are indexed as [0]/[1] and rely on earlier schema validation. `partial_models` silently defaults malformed kinetic/block-model metadata to empty sets, which may hide input problems. Baked slot indices are cast to u32 without an explicit upper-bound guard.
9. **RustChunk relevance:** Central reference for 1.20.1 blockstate binding and model bake, but the imported 26.3 registry/schema and blockstate semantics cannot be adopted directly.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Renderer-core, Registry-parity, Version-specific; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Core algorithms may inform design, but all registry, state ordering, blockstate layering, random choice and bake contracts must be reconstructed for 1.20.1.
12. **Follow-up checks:** Validate schema range lengths/order, identifier grammar, baked-model count before u32 conversion, malformed optional metadata diagnostics and weighted/multipart parity.
13. **RustChunk implementation mapping:** Candidate core BlockStateModelCatalog rebuilt against 1.20.1 registries, blockstate parser, pack stacking and random choice contract.
14. **Evidence required before adoption:** Registry state-order fixtures, variants/multipart/weighted parity, malformed schema fuzzing, transformed geometry bounds, reload lifecycle, large-catalog limits and 1.20.1 render captures.
15. **Completion state:** COMPLETE_STATIC

## 0723 — `crates/horizon-client-render/src/models/catalog/bounds_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d44fd182adff2cdd747daffd3dc3bc4c15d1f061`
3. **Size:** 4,233 bytes
4. **Coverage:** 1–115 EOF (115 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Tests cached render-bound envelopes across weighted and multipart alternatives and verifies cache invalidation after baked model mutation.
6. **Dependencies / cross-references:** StateModels render_bounds OnceLock cache, variant/multipart choices, baked face geometry, position-seeded choices and models_mut invalidation.
7. **Implementation / logic:** Constructs synthetic models outside the unit cube, samples seeded choices, checks envelope coverage, mutates geometry and confirms cache rebuild; rejects non-finite/empty geometry.
8. **Findings:** Tests only and not executed. They verify the bounds-cache contract but do not validate culling integration or frustum correctness at renderer call sites.
9. **RustChunk relevance:** Useful test design for model bounds/culling optimization; no production implementation.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Renderer-reference, Version-specific; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** If 1.20.1 renderer uses model bounds for culling, reproduce the invariant on its model representation.
12. **Follow-up checks:** Retain weighted/multipart and invalidation cases; validate every consumer and fallback path.
13. **RustChunk implementation mapping:** Test suite for lazy model-bound cache and invalidation.
14. **Evidence required before adoption:** Executed seeded weighted/multipart and non-finite mutation tests, plus scene tests proving visible geometry is not culled.
15. **Completion state:** COMPLETE_STATIC

## 0724 — `crates/horizon-client-render/src/models/catalog/standalone_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0400fce8133b48fec1be2f20404f5f7a328bbe71`
3. **Size:** 9,361 bytes
4. **Coverage:** 1–260 EOF (260 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Tests standalone rotated/combined model forms, exact transformed positions/UV locking, dependency atomicity and rebuilding after source changes.
6. **Dependencies / cross-references:** StateModels standalone form baker, CuboidModel parent/dependency resolution, sprites, UV transforms and mod ownership logging.
7. **Implementation / logic:** Builds temporary model fixtures, checks literal face geometry and UVs across rotations, ensures combined dependencies bake atomically, and verifies a missing dependency publishes no partial model.
8. **Findings:** Test-only coverage and not executed. Fixtures use TempDir cleanup, but the geometry conventions and model forms are upstream mod API constructs.
9. **RustChunk relevance:** Reference for standalone model transformation and atomic dependency publication only.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Mod-API, Version-specific; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Reuse geometry/UV parity ideas only after 1.20.1 block-model transform semantics are implemented; omit mod standalone API in base path.
12. **Follow-up checks:** Port tests for UV lock and atomic dependency bake if standalone models are required by the target renderer.
13. **RustChunk implementation mapping:** Regression tests for model rotation, UV lock and atomic dependency bake.
14. **Evidence required before adoption:** Executed geometry/UV golden tests, missing-parent and reload tests on 1.20.1 model pipeline.
15. **Completion state:** COMPLETE_STATIC

## 0725 — `crates/horizon-client-render/src/models/cube.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4d0e18c6d51ca5e8ebc2afcaca0f15e63cb1f3cf`
3. **Size:** 5,881 bytes
4. **Coverage:** 1–159 EOF (159 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Detects six-face opaque unit cubes whose UVs can be represented as signed axis-aligned derivatives, enabling greedy repeated-texture rectangles.
6. **Dependencies / cross-references:** BakedFace data, face directions/cull faces, UV coordinates, opacity/translucency flags, tint/light/AO/material metadata and greedy terrain meshing.
7. **Implementation / logic:** Requires exactly six eligible faces, maps each face's corner UVs to a compact affine style, and rejects unsupported alpha/tint/light/AO/render-type/geometry cases; includes quarter-turn/UV-lock tests.
8. **Findings:** The fast-path predicate is deliberately narrow; direction-to-array indexing assumes enum discriminants match Down/Up/North/South/West/East order. Use explicit mapping rather than relying on implicit casts in a new implementation.
9. **RustChunk relevance:** Optional full-cube greedy meshing optimization; correct generic quad rendering must work without it.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional-optimization, Version-specific, Enum-order-sensitive; **Reason:** this item is assessed against the approved 1.20.1 Vanilla first-playable scope, not as evidence of Starling 26.3 compatibility.
11. **Target-version implications:** Face enum ordering, UV winding and cull plane assumptions must be checked against 1.20.1 model geometry.
12. **Follow-up checks:** Rebuild eligibility around explicit face enums and validate six unique orientations, UV winding, exact unit planes and material flags.
13. **RustChunk implementation mapping:** Optional CubeStyle classifier in a future greedy mesher, with generic fallback.
14. **Evidence required before adoption:** Property-based orientation/UV tests, enum-order independence, transformed full cubes, transparent/tinted cubes and renderer parity captures.
15. **Completion state:** COMPLETE_STATIC

## 0726 — `crates/horizon-client-render/src/mods_screen.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `56745d863f8a724b023593865c59e59e357bc9f1`
3. **Size:** 58,723 bytes
4. **Coverage:** 1–1598 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Installed-mod list and detail screen with search/sort, status and load-warning display, icon previews, license/homepage/issue links, configuration navigation and folder access.
6. **Dependencies / cross-references:** ModList, installed mod metadata, native mod settings, pack icon loading, translations, scroll/list widgets and external URL opening.
7. **Implementation / logic:** Builds entries for Minecraft, Horizon and installed mods; retains selected row through search refresh; draws a scrollable metadata/detail panel and routes actions to mod settings, folders or external references.
8. **Findings:** Optional mod-management UI layered over Starling's mod package/native hook API. Metadata and links are displayed as supplied by registry/package data; future use needs trust and URL sanitization policy. Not part of vanilla resource/model loading.
9. **RustChunk relevance:** No requirement for the first playable Minecraft 1.20.1 Vanilla client; mod discovery/management can remain out of scope.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Mod-API, Optional-UI, Version-specific, Network-metadata; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Starling 26.3 mod metadata and Horizon extension API are not the vanilla 1.20.1 Mods screen or a loader compatibility guarantee.
12. **Follow-up checks:** If mod support is later approved, define package provenance, URL confirmation/allowlist, permission model, signature/hash policy and exact 1.20.1 loader contract.
13. **RustChunk implementation mapping:** Optional mod-management UI isolated from vanilla launcher/game startup.
14. **Evidence required before adoption:** Threat model for untrusted metadata, URL-opening tests, mod identity/provenance checks, loader compatibility tests and Android UI tests.
15. **Completion state:** COMPLETE_STATIC

## 0727 — `crates/horizon-client-render/src/monitor.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b5ef2f9392b81a58ac7b1743b0134cc2a1a63a6d`
3. **Size:** 511 bytes
4. **Coverage:** 1–14 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Selects the monitor associated with a winit window, falling back to primary and then to the only available monitor when Wayland has not yet reported a current monitor.
6. **Dependencies / cross-references:** winit Window and MonitorHandle APIs; available/current/primary monitor enumeration.
7. **Implementation / logic:** Calls current_monitor first, then primary_monitor, then returns a monitor only if exactly one is available.
8. **Findings:** Defensive desktop-window fallback; it does not provide meaningful display selection for a single-screen Android surface.
9. **RustChunk relevance:** Low relevance to Galaxy A22's single-display target; only the ordered-fallback pattern is reusable.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Desktop-platform, Window-system-specific; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Android display metrics, density and surface ownership must use the Android/window integration, not desktop monitor enumeration.
12. **Follow-up checks:** Use Android display/surface APIs and test rotation, density, cutouts and lifecycle if display selection becomes necessary.
13. **RustChunk implementation mapping:** No direct first-milestone mapping; retain as a desktop-only reference.
14. **Evidence required before adoption:** Android window/surface lifecycle tests and display metric validation if a related feature is introduced.
15. **Completion state:** COMPLETE_STATIC

## 0728 — `crates/horizon-client-render/src/multiline_edit.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2905795057aaeeaac5eda6999fa8fd2ef3dabe5f`
3. **Size:** 28,214 bytes
4. **Coverage:** 1–785 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Multiline text-area widget with wrapped display lines, cursor/selection, character and line limits, keyboard navigation, clipboard shortcuts, mouse selection, scrollbar and IME caret reporting.
6. **Dependencies / cross-references:** Font metrics/fitting, clipboard abstraction/text filtering, Scroll, HudBatch/HudAtlas, UI clipping and preedit/IME reporting.
7. **Implementation / logic:** Stores text as Unicode scalar chars, computes visual line ranges by font width, reflows after edits, adjusts selection/cursor and scroll, and renders text/caret/selection under clipping.
8. **Findings:** Insertion subtracts the full current text length before removing selected text, so replacing a selection near the character limit can accept fewer characters than available after replacement. Character indices are Unicode scalar indices; parity with Minecraft/Java UTF-16 cursor semantics needs explicit tests.
9. **RustChunk relevance:** A general multiline editor may help future Android configuration/debug tools, but is not required for initial vanilla gameplay.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** UI-widget, Text-input, Unicode-parity-required; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Input behavior must be compared with Minecraft 1.20.1 EditBox/TextArea conventions and Android IME semantics; Starling's scalar-index model is not presumed identical.
12. **Follow-up checks:** Test selection replacement at limits, surrogate pairs, combining marks, newline boundaries, word deletion, IME preedit, scrolling and touch selection.
13. **RustChunk implementation mapping:** Candidate project-owned MultiLineEdit widget for optional settings/editor screens.
14. **Evidence required before adoption:** Property tests for cursor/selection invariants, Unicode parity fixtures, character/line limit tests, clipboard/IME integration and Android touch tests.
15. **Completion state:** COMPLETE_STATIC

## 0729 — `crates/horizon-client-render/src/native_emissive.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `839bc6b5a5b23b5408c78258d986148543f10211`
3. **Size:** 12,138 bytes
4. **Coverage:** 1–298 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Loads and pairs native-mod and OptiFine-style emissive texture overlays with already-loaded terrain sprites and builds a bounded GPU lookup table for full-bright overlay rendering.
6. **Dependencies / cross-references:** ResourceSource, Sprites atlas/layer maps, atlas texture listing, OptiFine suffix settings, terrain shader overlay-layer table and native mod resource conventions.
7. **Implementation / logic:** Reserves up to 32 native entries and 96 pack entries from a 128-pair cap; pairs base/overlay sprite layers, sorts pairs by base layer and flags OptiFine overlays for cutout handling.
8. **Findings:** Optional shader/texture extension rather than vanilla startup. Native names are taken from the first bounded results before sorting; deterministic behavior depends on list_textures ordering. Overlay semantics, layer sharing and cutout alpha threshold are Starling/OptiFine-specific.
9. **RustChunk relevance:** No dependency for the first Vanilla renderer; useful only if optional emissive pack/mod behavior is later considered.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Mod-API, OptiFine-extension, Texture-pipeline, Version-specific; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Suffix convention and emissive pipeline are not assumed to be Minecraft 1.20.1 vanilla behavior.
12. **Follow-up checks:** Verify source-list ordering, layer-sharing, image size limits, duplicate base pairs, cutout thresholds and target shader compatibility.
13. **RustChunk implementation mapping:** Optional future emissive texture-pair stage, disabled from the base vanilla renderer.
14. **Evidence required before adoption:** Pinned resource-pack fixtures, layer-pair tests, malformed/oversized PNG tests, deterministic selection tests and GPU render parity.
15. **Completion state:** COMPLETE_STATIC

## 0730 — `crates/horizon-client-render/src/offline_name.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `762185a442a424dbefe0f581fe6715dd842d8146`
3. **Size:** 9,347 bytes
4. **Coverage:** 1–262 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Persists a locally chosen or generated offline player name in horizon-player.txt alongside skin/model preferences, and chooses the name used when opening a local world.
6. **Dependencies / cross-references:** Filesystem Path/text I/O, current account identity, auth::current, offline profile naming, LAN connection name validation and own_skin settings.
7. **Implementation / logic:** Separates a broad login-name check from a stricter 3–16 ASCII alphanumeric/underscore chosen-name check; preserves unrelated key:value lines, generates a persisted Player##### fallback and uses chosen name over signed-in account name for world selection.
8. **Findings:** Generated identity uses time/process-derived seed modulo 100,000, so collisions remain possible. Persisting a chosen name changes offline profile identity/UUID used by local worlds; it must not be conflated with authenticated account identity or vanilla launcher's username policy.
9. **RustChunk relevance:** Offline identity may be relevant for Android local-world mode, but this exact policy changes player identity and is not required when a signed-in profile supplies the name.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Offline-identity, Account-boundary, Filesystem-state, Version-specific; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Rebuild 1.20.1 offline UUID/name rules and LAN duplicate-name handling before adopting any generated-name policy.
12. **Follow-up checks:** Test deterministic persistence, restart, collision policy, invalid/corrupt files, chosen-name changes, UUID stability and separation from authenticated profile identity.
13. **RustChunk implementation mapping:** Candidate offline-profile settings store, separate from account authentication.
14. **Evidence required before adoption:** 1.20.1 username/UUID parity tests, persistence migration, LAN duplicate-name tests and account-isolation review.
15. **Completion state:** COMPLETE_STATIC

## 0731 — `crates/horizon-client-render/src/oit.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f59cf052d16ac8852253827fd7b56af97b4a48d7`
3. **Size:** 7,688 bytes
4. **Coverage:** 1–167 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Defines shared WGSL math and bindings for Starling's multi-stage order-independent transparency, including depth normalization, absorbance/transmittance, wavelet coefficients and weighted fragment accumulation.
6. **Dependencies / cross-references:** Terrain/entity/lighting shader stages, projection matrix terms, bounds/coeff/accumulation textures, RGBA16F targets, additive blending and fullscreen composite.
7. **Implementation / logic:** Uses per-pixel nearest/furthest depth bounds and eight coefficients over depth bins to estimate transmittance in front of a fragment, then weights premultiplied color for a final composite.
8. **Findings:** Assumes particular projection coefficients, depth conventions, texture formats, blend operations, stage ordering and precision behavior; coefficient storage and intermediate targets carry bandwidth/memory cost.
9. **RustChunk relevance:** Optional advanced transparency algorithm, not needed for a correct first 1.20.1 renderer.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** OIT, WGSL, Renderer-architecture, Version-specific, Memory-bandwidth; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** 1.20.1 renderer depth/projection, translucency sorting and blending must be implemented independently; this is not a drop-in vanilla stage.
12. **Follow-up checks:** Only reconsider after baseline translucency parity; validate projection mapping, precision, blending, target formats, depth culling, mobile bandwidth and fallback.
13. **RustChunk implementation mapping:** Optional future OIT experiment behind renderer capability/configuration gates.
14. **Evidence required before adoption:** 1.20.1 translucent-scene golden captures, numeric reference tests, GPU precision tests, bandwidth/memory profiling and sorting fallback comparison.
15. **Completion state:** COMPLETE_STATIC

## 0732 — `crates/horizon-client-render/src/oit_border.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `cc1769e09a474861e3d3e1f3101fdcaa6ee27379`
3. **Size:** 578 bytes
4. **Coverage:** 1–14 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Provides OIT stage entry points for the world-border shader, using depth bounds and additive accumulation while deliberately contributing no transmittance.
6. **Dependencies / cross-references:** Shared oit.wgsl functions, border color shader, clip position and additive OIT world-border variant.
7. **Implementation / logic:** Bounds stage delegates to shared alpha/depth logic; transmittance stage discards; accumulation delegates to additive fragment weighting.
8. **Findings:** Small adapter for Starling's optional OIT world-border route; depends on the exact shared shader ABI and additive pass configuration.
9. **RustChunk relevance:** World-border OIT is not a first-playable 1.20.1 Vanilla requirement.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** OIT, WGSL, World-border, Version-specific; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** World-border behavior and shader stages must be checked against exact 1.20.1 pipeline if such an effect is retained.
12. **Follow-up checks:** Do not port independently of shared OIT; verify additive blend and depth behavior against target-version border rendering.
13. **RustChunk implementation mapping:** No first-milestone mapping; optional OIT border adapter only.
14. **Evidence required before adoption:** Shader validation, border depth/color captures and comparison with target standard translucent border path.
15. **Completion state:** COMPLETE_STATIC

## 0733 — `crates/horizon-client-render/src/oit_clouds.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a6ebc1bcc3a39d4a3192cf3e0744e94315f54782`
3. **Size:** 1,830 bytes
4. **Coverage:** 1–33 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Supplies OIT bounds, transmittance and accumulation fragment stages for clouds while preserving the classic cloud vertex/draw path.
6. **Dependencies / cross-references:** Cloud atlas/sampler, front/back color, linear fog, projection depth, shared OIT coefficients and optional HDR written-light functions.
7. **Implementation / logic:** Uses unfaded alpha for depth bounds, fog-faded alpha for transmittance/accumulation, and applies HDR light conversion conditionally during accumulation.
8. **Findings:** The three cloud stages intentionally use different alpha treatment; moving fog/alpha work between stages changes visibility. Coupled to Starling cloud draw and HDR shader contract.
9. **RustChunk relevance:** Cloud-specific OIT is optional and not required for initial vanilla playability.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** OIT, WGSL, Clouds, HDR-coupled, Version-specific; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Cloud geometry, fog and transparency semantics must come from 1.20.1; no HDR/OIT ABI transfer is established.
12. **Follow-up checks:** If considered later, preserve stage-specific alpha semantics and compare cloud depth/fog against vanilla 1.20.1.
13. **RustChunk implementation mapping:** Optional cloud OIT adapter, not part of baseline renderer.
14. **Evidence required before adoption:** Cloud/fog overlap scenes, alpha/depth fixtures, target shader validation and HDR-off/on parity captures.
15. **Completion state:** COMPLETE_STATIC

## 0734 — `crates/horizon-client-render/src/oit_features.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `80a3cd4e2ae6f28fbf2de583351f35a2ec2baea2`
3. **Size:** 3,521 bytes
4. **Coverage:** 1–69 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Adds OIT fragment entry points for entity/text, shadow, weather, energy-swirl and additive lightning/dragon-ray effects.
6. **Dependencies / cross-references:** Shared OIT functions, entity/shadow/weather/celestial shader color routines, HDR mark conversion, blend mode flags and fragment clip positions.
7. **Implementation / logic:** Routes conventional alpha features through bounds/transmittance/accumulate stages, while additive effects discard transmittance and use additive accumulation with capped alpha.
8. **Findings:** Different feature classes require different transparency treatment; treating additive light effects like ordinary alpha surfaces changes coverage/brightness. Entrypoints are bound to Starling entity WGSL symbols and pipeline naming.
9. **RustChunk relevance:** Optional custom renderer feature set, not needed for first Vanilla client.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** OIT, WGSL, Entity-effects, Additive-blend, HDR-coupled, Version-specific; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** 1.20.1 entity/weather/text/effect shaders need their own render-stage contracts; no direct ABI transfer is established.
12. **Follow-up checks:** Keep these effects on a standard fallback unless target-version feature explicitly requires OIT; test additive coverage separately.
13. **RustChunk implementation mapping:** No initial mapping; optional per-feature transparency adapter.
14. **Evidence required before adoption:** Per-effect alpha/additive golden captures, shader symbol/ABI validation, depth-bound and HDR parity tests.
15. **Completion state:** COMPLETE_STATIC

## 0735 — `crates/horizon-client-render/src/oit_world.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `64e4d765fcff5146a1513dc708706959d2b7cffc`
3. **Size:** 4,194 bytes
4. **Coverage:** 1–76 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Implements terrain OIT stages plus opaque-depth culling and fullscreen composition for the translucent world layer.
6. **Dependencies / cross-references:** TerrainWire/terrain shader, sprite atlas, visibility/fog/HDR lighting, OIT bounds and coefficient textures, opaque depth buffer and composite target.
7. **Implementation / logic:** Builds weighted terrain fragment color through three OIT stages; culls fragments behind fully opaque depth with a small ULP bias; composites accumulated color using estimated transmittance coverage.
8. **Findings:** Assumes hardware float bit behavior, depth comparison direction, blend equations and precise target formats; the four-ULP bias is a platform workaround, not a general depth rule. Multi-pass storage/reads are expensive on mobile GPUs.
9. **RustChunk relevance:** Transparency correctness is important, but this is an optional alternative to baseline sorted-translucency rendering.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** OIT, WGSL, Terrain-rendering, Depth-precision, Memory-bandwidth, Version-specific; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Reconstruct 1.20.1 translucent render order/depth behavior independently; do not transplant Starling's cull bias or pipeline blindly.
12. **Follow-up checks:** Use baseline translucent sorting first; prototype OIT only after verified 1.20.1 parity and target-device cost analysis.
13. **RustChunk implementation mapping:** Optional experimental OIT terrain path isolated from baseline renderer.
14. **Evidence required before adoption:** Depth/opaque-edge tests, blending fixtures, target GPU/driver shader validation, 1.20.1 golden scenes and Galaxy A22 profiling.
15. **Completion state:** COMPLETE_STATIC

## 0736 — `crates/horizon-client-render/src/options_file.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `fa63694c7a942e69e10c20d5c4747189659533c4`
3. **Size:** 34,301 bytes
4. **Coverage:** 1–920 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Models and persists client options.txt values, parses/serializes option lines, maintains typed/default values and exposes describe/set interface for control clients.
6. **Dependencies / cross-references:** Option descriptor table, key-name normalization, Java-compatible numeric parsing, serde_json lists, filesystem options path and version-specific options-fix pipeline.
7. **Implementation / logic:** Maps names to typed values and constraints; parses key/value lines, preserves selected non-table settings, serializes deterministic text, describes accepted ranges/enums/types and validates set_text candidates before mutation.
8. **Findings:** Option table and data version are bound to Starling 26.3; values/constraints cannot be copied wholesale to 1.20.1. Parsing/migration must preserve unknown extension keys and malformed lines per target contract. Control API is extra surface beyond vanilla options persistence.
9. **RustChunk relevance:** A persisted settings model is necessary; this file offers typing/validation patterns, but schema must be rebuilt from 1.20.1.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Settings-persistence, Schema-versioned, Control-API, Version-specific; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Recreate exact 1.20.1 option names/defaults/ranges and serialization semantics; Starling's later version includes settings introduced after target.
12. **Follow-up checks:** Compare 1.20.1 Options/OptionInstance definitions, legacy key mappings, unknown-key retention, invalid values, atomic save behavior and migration boundaries.
13. **RustChunk implementation mapping:** Candidate project-owned OptionsStore/typed setting descriptors with a 1.20.1 schema.
14. **Evidence required before adoption:** 1.20.1 options fixtures, round-trip/property tests, malformed input, keybinding parity, unknown-key preservation and filesystem atomicity tests.
15. **Completion state:** COMPLETE_STATIC

## 0737 — `crates/horizon-client-render/src/options_fixes.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `6999a37a20bc54526334d6f3c11ba8ebc565b2ce`
3. **Size:** 9,323 bytes
4. **Coverage:** 1–324 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Applies historical Minecraft OPTIONS data fixers to raw options.txt key/value strings, including legacy key-code conversion, setting renames and format changes through data version 4892.
6. **Dependencies / cross-references:** HashMap raw key/value state, Java-compatible numeric parsing and the option data-fix chain's version thresholds.
7. **Implementation / logic:** Runs ordered conditional transformations based on source data version, converting old LWJGL key codes, normalizing language/opacity/graphics options and renaming/defaulting settings as their data version advances.
8. **Findings:** Final thresholds and transformations target Starling 26.3 data version 4892, later than 1.20.1. Applying the full chain to target options would introduce post-target settings/defaults. Java numeric parser emulation also needs parity checks for special/malformed numbers.
9. **RustChunk relevance:** Migration principles matter if RustChunk preserves existing options.txt across versions; exact chain does not.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** DataFixer, Version-specific, Persistence-migration; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Create a separate migration chain ending at exact 1.20.1 options data version and include only transitions present in that release.
12. **Follow-up checks:** Obtain official 1.20.1 data-fix source/fixtures; test every supported historical threshold, malformed integer/float, duplicate key and unknown setting behavior.
13. **RustChunk implementation mapping:** Project-owned 1.20.1 OptionsMigration pipeline; do not reuse newer 26.3 thresholds.
14. **Evidence required before adoption:** Golden older/newer options fixtures from supported versions, JVM parity, idempotency tests and unknown-key preservation.
15. **Completion state:** COMPLETE_STATIC

## 0738 — `crates/horizon-client-render/src/options_ui.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0b794a435284bf5098ca7c02908e77d21e358cb3`
3. **Size:** 489,621 bytes
4. **Coverage:** 1–12067 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Implements main Options UI orchestration, page state, hosted Horizon settings screens, graphics integration, search/focus/input routing, widget generation, drawing handoff and a substantial in-file regression suite.
6. **Dependencies / cross-references:** OptionsFile/Settings, graphics UI, Horizon shell pages, controller/radial/shader/mod/wardrobe systems, UI widgets/layout, translation/font/HUD rendering and keyboard/mouse/touch/gamepad inputs.
7. **Implementation / logic:** Coordinates page transitions, creates page rows/actions, invalidates/caches screen layout, routes keyboard/mouse/wheel events, manages staged drawing and delegates extension screens to hosted settings components; includes tests for page/input/render-state behavior.
8. **Findings:** Combines core option navigation with extensive Horizon/NeoForge pages, cloud wardrobe, mods, shader packs, custom buttons, split-screen and other non-vanilla features. Direct port imports a large version-specific feature surface and couples first playable client to optional subsystems. Source tests read, not executed.
9. **RustChunk relevance:** UI state/navigation patterns are references, but 1.20.1 vanilla pages and touch-first UX should be a smaller project-owned subsystem.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** UI-framework, Version-specific, Android-adaptation, Mod-integration, Optional-feature-surface; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Page set, setting models, labels and graphics options are Starling 26.3/Horizon-specific; vanilla 1.20.1 pages/settings need exact reconstruction.
12. **Follow-up checks:** Define first-playable settings subset, separate vanilla pages from extensions, map 1.20.1 options and provide Android-friendly layout/input/focus/navigation.
13. **RustChunk implementation mapping:** Architectural reference for a RustChunk OptionsController; rewrite baseline and isolate optional pages.
14. **Evidence required before adoption:** 1.20.1 page/option parity, keyboard/gamepad/touch accessibility, resize/orientation, render captures and on-device interaction tests.
15. **Completion state:** COMPLETE_STATIC

## 0739 — `crates/horizon-client-render/src/options_ui/draw.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0cfbda6a405367ba4fdfc77a064f98b2715a61ed`
3. **Size:** 26,718 bytes
4. **Coverage:** 1–649 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Draws options screen background, content widgets, overlays, narration/hover targets, search fields, scroll bars, tooltips and custom-page controls.
6. **Dependencies / cross-references:** OptionsUi widget model, HudBatch/HudAtlas, font/translation, widget narration/focus metadata, clipping/scissor, hosted page render calls and custom skin/button views.
7. **Implementation / logic:** Splits rendering into frame/background/content/overlay phases; maps each widget kind to draw calls, records narration/hit targets, clips scrollable content and positions search/skin fields.
8. **Findings:** Staged frame contract separates background, page contents and overlays, but is coupled to Starling widget kinds, atlas and narration lifecycle. Clipping bounds and target ordering must stay synchronized with hit testing; custom skin/button drawing is optional.
9. **RustChunk relevance:** Useful rendering-phase separation pattern, not a drop-in UI implementation for initial vanilla client.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** UI-rendering, Focus/narration, Version-specific; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Rebuild with RustChunk 1.20.1 widget/atlas contract and Android surface scaling; compare input hit regions with rendered bounds.
12. **Follow-up checks:** Test scissor bounds, offscreen list clipping, narration ordering, tooltip collision and draw/hit-target synchronization at multiple GUI scales.
13. **RustChunk implementation mapping:** Candidate separate OptionsDraw phase over a project-owned widget tree.
14. **Evidence required before adoption:** Frame UI captures, hit-test geometry parity, narration/focus tests, rotation/resolution and Android clipping tests.
15. **Completion state:** COMPLETE_STATIC

## 0740 — `crates/horizon-client-render/src/options_ui/layout.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d1adb0ca524dcd2e13e8534bb1c8ae15cb33949f`
3. **Size:** 44,683 bytes
4. **Coverage:** 1–1017 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Builds options widget layout for vanilla-like pages and Horizon extensions, including list rows, search, keybind conflicts, sliders, graphics shell, wardrobe and mod pages.
6. **Dependencies / cross-references:** OptionsUi/Settings, option descriptors/values, page row models, key mapping/conflict registry, scroll/clamp helpers, custom skin/canvas tools, graphics and Horizon shell widgets.
7. **Implementation / logic:** Computes per-page row geometry and content bounds, places paired/single widgets, clamps scroll after layout changes, adjusts widget positions after scroll corrections and caches row bands for rendering/interaction.
8. **Findings:** Useful responsive/list/clamp patterns but deeply coupled to 26.3 options model and extension pages. Width assumptions, fixed control widths and desktop-oriented keybind/wardrobe affordances require rework for narrow mobile viewport; layout must match hit testing.
9. **RustChunk relevance:** General page layout and same-frame scroll correction are useful patterns; complete module should not be imported into vanilla first milestone.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** UI-layout, Fixed-control-geometry, Version-specific, Android-adaptation; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Specific option rows/page contracts are not 1.20.1; reproduce shared layout principles after target widget schema is defined.
12. **Follow-up checks:** Test narrow portrait/landscape, small heights, text expansion/localization, slider width, scroll clamping, focus/hover geometry and touch target size.
13. **RustChunk implementation mapping:** Candidate reusable layout engine for smaller RustChunk options UI.
14. **Evidence required before adoption:** Geometry/property tests, multi-resolution screenshots, input-hit parity, accessibility sizing and on-device orientation tests.
15. **Completion state:** COMPLETE_STATIC

## 0741 — `crates/horizon-client-render/src/options_ui/pack_drop.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c7e356b014dcdc25437df6321fdf981551027b1a`
3. **Size:** 2,654 bytes
4. **Coverage:** 1–74 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Handles drag-and-drop of resource-pack files onto the options UI, importing accepted packs and refreshing the resource-pack selection view.
6. **Dependencies / cross-references:** OptionsUi events, pack screen importer, drag/drop file paths, resource-pack list and pack catalog refresh.
7. **Implementation / logic:** Recognizes dropped files, sends them to pack importer and refreshes the UI while retaining selection where possible.
8. **Findings:** Desktop drag/drop convenience path. Android file import should use platform document picker/share intent with explicit URI permission and copy/validation rules rather than assuming a desktop file-drop path.
9. **RustChunk relevance:** Resource-pack import may be useful later, but this input path is not a first Vanilla launch dependency.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Desktop-input, Resource-pack, Optional-UI; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Android SAF/content URI handling differs from desktop filesystem drop events.
12. **Follow-up checks:** If import added, define Android document picker, persistable URI access, zip/path validation, size limits and atomic import.
13. **RustChunk implementation mapping:** Optional ResourcePackImport UI action using Android Storage Access Framework, not this drop handler.
14. **Evidence required before adoption:** Android document provider tests, malicious archive tests, permission persistence and failed-import recovery.
15. **Completion state:** COMPLETE_STATIC

## 0742 — `crates/horizon-client-render/src/options_ui/shell_pages.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ebed1d79e46fed64e4e36b6f958d09525aa8a517`
3. **Size:** 12,560 bytes
4. **Coverage:** 1–297 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Adapts hosted Horizon settings pages into options UI, routing state, keyboard input, draw and back actions for Extras, Graphics, Controller, Radial, Shader Packs and Pack Options.
6. **Dependencies / cross-references:** Horizon shell Hosted widget/page abstractions, OptionsUi, graphics UI, controller/radial settings, shader/resource-pack screens, key focus and rendering callbacks.
7. **Implementation / logic:** Matches active page to a hosted component, forwards input/draw/back actions and synchronizes results/events with outer options navigation state.
8. **Findings:** Extension integration glue for Horizon-only and optional shader/pack features. It couples main settings to optional subsystems and assumes a single hosted-page lifecycle.
9. **RustChunk relevance:** Not required to open settings or play the Vanilla first milestone.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Horizon-extension, Mod/pack-integration, Version-specific; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Shell component/page protocol is Starling-specific, not a vanilla 1.20.1 UI contract.
12. **Follow-up checks:** Keep optional screens behind a separate adapter boundary if approved; do not make vanilla settings depend on them.
13. **RustChunk implementation mapping:** No base mapping; possible future OptionalSettingsHost adapter.
14. **Evidence required before adoption:** Hosted lifecycle, back-stack, focus, draw, event and unload tests if extensions are later supported.
15. **Completion state:** COMPLETE_STATIC

## 0743 — `crates/horizon-client-render/src/options_ui_graphics_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `cf9eb351908b0d7fc95e8ce9799dbc8cddf243f3`
3. **Size:** 8,998 bytes
4. **Coverage:** 1–242 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Tests options/graphics integration: HDR offer/report changes, shader-pack navigation, scroll behavior and option-slider mappings.
6. **Dependencies / cross-references:** OptionsUi tests, graphics/HDR output snapshots, slider mapping, synthetic window/output capability fixtures.
7. **Implementation / logic:** Constructs synthetic graphics capability/output snapshots and asserts UI retains renderer state across page changes and maps setting sliders to expected values.
8. **Findings:** Test source only; none executed. HDR and shader-pack fixtures are renderer/version-specific and do not establish 1.20.1 behavior.
9. **RustChunk relevance:** Useful design reference for testing option-page/renderer state handoff, but contains no production implementation.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Graphics, HDR, Version-specific; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Recreate relevant tests against the 1.20.1 graphics setting and output contracts.
12. **Follow-up checks:** Port page navigation, retained output state and slider boundary tests after RustChunk settings model is defined.
13. **RustChunk implementation mapping:** Test-plan reference for graphics/options integration.
14. **Evidence required before adoption:** Executed target-version UI tests, HDR capability tests where supported and input/navigation regression suite.
15. **Completion state:** COMPLETE_STATIC

## 0744 — `crates/horizon-client-render/src/options_ui_pages.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ca28aeae3be9d838a99cf984c8457fa0ab80d500`
3. **Size:** 20,003 bytes
4. **Coverage:** 1–510 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Adapts registered engine/Horizon extension pages and their rows into options screen, including headings, buttons, toggles, cycles, sliders, key bindings and tooltips.
6. **Dependencies / cross-references:** horizon_hooks::pages registry, added::Page/Row/Act types, OptionsUi, keybind handling, slider/value helpers and registered page lifecycle.
7. **Implementation / logic:** Reads page metadata/rows from registered callbacks, maps each extension row into UI widgets and dispatches row actions/key binding changes back to registered page.
8. **Findings:** Dynamic extension-page bridge, not vanilla settings. Registered rows are requested repeatedly during layout/draw, so callbacks must be deterministic, side-effect-safe and bounded. Unknown row kinds degrade to an empty note.
9. **RustChunk relevance:** No direct need for Vanilla first milestone; plugin settings only if a loader scope is separately approved.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Extension-registry, Mod-API, Dynamic-callbacks, Version-specific; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Horizon hook/page registries do not exist in approved Vanilla-only baseline.
12. **Follow-up checks:** If extension settings introduced later, define callback purity, row limits, ownership, schema versioning and lifecycle.
13. **RustChunk implementation mapping:** Optional plugin settings adapter, isolated from vanilla options.
14. **Evidence required before adoption:** Callback determinism, malicious/large page limits, registration lifetime, action ownership, key collision and unload tests.
15. **Completion state:** COMPLETE_STATIC

## 0745 — `crates/horizon-client-render/src/options_ui_values.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b02498f21bf90b24c14c2ba9336d5703175f87dd`
3. **Size:** 2,034 bytes
4. **Coverage:** 1–54 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Formats common option values as translated text and implements tenth-of-a-second slider mapping/label for chat delay.
6. **Dependencies / cross-references:** Text translation/formatting, Settings/options file, slider Kind and option descriptor Opt::ChatDelay.
7. **Implementation / logic:** Formats on/off, pixel and percent labels; maps stored chat delay seconds through integer range 0..60 and converts slider values back to tenths of a second.
8. **Findings:** Helpers are general, but exact keys, ranges, rounding and chat-delay slider contract belong to Starling options schema. Percent/pixel helpers cast numeric values to integer display strings, so caller ranges/finite values matter.
9. **RustChunk relevance:** Small settings helper; a target-version options layer needs equivalent formatting and slider semantics.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Settings-formatting, Slider-mapping, Version-specific; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Validate 1.20.1 chat-delay range and translation keys before reuse; do not adopt 26.3 option table.
12. **Follow-up checks:** Compare option defaults/ranges and rounding with 1.20.1; test NaN/infinite/out-of-range formatter inputs.
13. **RustChunk implementation mapping:** Candidate RustChunk value-label/slider conversion helpers.
14. **Evidence required before adoption:** Golden formatted labels, exact slider round-trip/boundary tests and malformed numeric input tests.
15. **Completion state:** COMPLETE_STATIC

## 0746 — `crates/horizon-client-render/src/options_ui_wheel.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `90b3d4bee1da98bfd76162847b6a69be0b1e11ab`
3. **Size:** 2,937 bytes
4. **Coverage:** 1–71 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Maps mouse-wheel sensitivity logarithmically between stored values 0.01–10.0 and slider positions, and defines delayed-apply behavior for selected sliders.
6. **Dependencies / cross-references:** Settings/Opt descriptors, Kind::Slider, Instant and slider update/reset behavior.
7. **Implementation / logic:** Maps sensitivity through base-10 logarithmic hundredth steps from -200 to 100 and keeps selected expensive sliders unsnapped for 600 ms after movement before applying.
8. **Findings:** Mapping is tied to Starling 26.3 option range and integer-step conversion. Delayed apply is a UI policy; using it on a different setting or changing the delay alters responsiveness and expected persistence.
9. **RustChunk relevance:** Logarithmic mapping may help mouse/touch sensitivity control, but not all Android devices expose physical mouse wheels.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Input-setting, Logarithmic-slider, Version-specific; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Confirm 1.20.1 sensitivity range and Android input model before carrying exact endpoints or delayed-apply list.
12. **Follow-up checks:** Test min/max round trips, step boundaries, negative/non-finite values and delayed application/cancel behavior.
13. **RustChunk implementation mapping:** Candidate logarithmic input-sensitivity slider helper; distinguish touch and mouse settings as needed.
14. **Evidence required before adoption:** 1.20.1 option parity tests, floating-point boundary fixtures and UI timing/input tests on Android.
15. **Completion state:** COMPLETE_STATIC

## 0747 — `crates/horizon-client-render/src/options_ui_widgets.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c75e1c3edd0bcf30338207e7dfda1784f9bba00d`
3. **Size:** 583 bytes
4. **Coverage:** 1–26 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Provides constructors for a standard 20-pixel options button and a helper to mark a widget inactive.
6. **Dependencies / cross-references:** OptionsUi Widget, WKind::Button and Act types.
7. **Implementation / logic:** Constructs a button widget with fixed 20-pixel height and toggles active flag for disabled presentation/interaction.
8. **Findings:** Tiny convenience wrapper tied to local widget representation; fixed dimensions are not an Android accessibility standard.
9. **RustChunk relevance:** Constructor pattern reusable, but its fixed dimensions are not appropriate by assumption for mobile touch targets.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** UI-widget, Fixed-dimension, Android-touch-target; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Use dp-scaled dimensions and explicit minimum touch targets rather than copying 20-pixel height.
12. **Follow-up checks:** Test disabled buttons cannot dispatch actions, scaling and touch-target size across densities/orientations.
13. **RustChunk implementation mapping:** Candidate generic ButtonWidget constructor in RustChunk UI layer.
14. **Evidence required before adoption:** Widget action/disabled-state tests, density/scaling screenshots and touch accessibility tests.
15. **Completion state:** COMPLETE_STATIC

## 0748 — `crates/horizon-client-render/src/overlay.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2d27629a594f7513a738b51aeebe4050afcf6385`
3. **Size:** 3,382 bytes
4. **Coverage:** 1–102 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Computes hurt-red and white flash overlay codes/alpha values used by entity rendering and emits matching WGSL constants.
6. **Dependencies / cross-references:** Entity overlay progress, vanilla overlay texture coordinates/alpha rows, entity WGSL and shader preprocessing.
7. **Implementation / logic:** Maps white overlay progress to a texture column, prioritizes hurt-red overlay, computes creeper flashing from swelling and serializes constants for WGSL.
8. **Findings:** Formulas are documented from Minecraft 26.3 behavior and included tests use 26.3 JVM observations. Though vanilla-derived, exact 1.20.1 alpha/flash constants and shader application need target-version comparison.
9. **RustChunk relevance:** Entity hurt/white overlays are core visual behavior and logic is a useful parity reference.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Vanilla-rendering, Shader-constants, Version-parity-required; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Confirm OverlayTexture and CreeperRenderer values from exact Minecraft 1.20.1 sources; do not rely solely on newer 26.3 comments/tests.
12. **Follow-up checks:** Compare every alpha column, progress boundary, hurt precedence and shader output behavior against 1.20.1.
13. **RustChunk implementation mapping:** Candidate small EntityOverlay utility and generated shader constants.
14. **Evidence required before adoption:** 1.20.1 source/JVM parity fixtures, alpha table tests, creeper flash boundaries and scene captures.
15. **Completion state:** COMPLETE_STATIC

## 0749 — `crates/horizon-client-render/src/own_buttons.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `45c6cadb1643d8ddf571d555adbe8030deeb3a97`
3. **Size:** 4,349 bytes
4. **Coverage:** 1–128 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Stores and loads player-provided PNG images for custom touch buttons, fits images into 24×24 RGBA slots and exposes normal/pressed atlas sprite names.
6. **Dependencies / cross-references:** Filesystem custom-buttons folder, PNG encoder/HUD decoder, texture atlas naming and custom button painter/upload logic.
7. **Implementation / logic:** Reads numbered files, crops centered square, averages source pixels into fixed button texture using alpha-weighted RGB, writes PNGs and removes normal/pressed variants.
8. **Findings:** Optional customization, not a vanilla control requirement. save assumes RGBA slice is exactly 24×24×4 and delegates length failure to PNG writer; current-directory storage requires Android app-private storage handling.
9. **RustChunk relevance:** No need for initial Vanilla control path; could inform future customizable touch-control feature.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Optional-touch-controls, User-assets, Filesystem, Version-specific; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Android storage location, button hit areas and target vanilla HUD/control conventions differ.
12. **Follow-up checks:** If later retained, validate RGBA length, file quotas, PNG dimensions, safe path ownership, app-private storage and touch-target accessibility.
13. **RustChunk implementation mapping:** Optional future custom-touch-button asset subsystem.
14. **Evidence required before adoption:** Malformed/oversized PNG tests, exact buffer-length tests, storage isolation, atlas upload tests and on-device touch UI tests.
15. **Completion state:** COMPLETE_STATIC

## 0750 — `crates/horizon-client-render/src/own_skin.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e9c65b9b6544a305701cf32081b96290e37ec71a`
3. **Size:** 22,226 bytes
4. **Coverage:** 1–563 EOF; exact source blob SHA and size matched to the frozen manifest and pinned tree.
5. **Purpose:** Manages local skin files, profile-specific skin/model and cape choices, thumbnails and validated PNG processing, with optional Microsoft profile upload and Ely.by account behavior.
6. **Dependencies / cross-references:** Offline-name persistence, account profile keys/auth state, filesystem skin directory, PNG decoder/encoder, Mojang legacy-skin processing and cloud account services.
7. **Implementation / logic:** Validates 64×64/64×32 PNGs with a 1 MiB upload cap, persists per-profile choices in JSON and local settings, generates thumbnails and re-encodes upload PNGs to strip unrelated chunks before sending.
8. **Findings:** Skin appearance is relevant, but this module is a custom skin/wardrobe and cloud-account feature beyond vanilla rendering. It handles profile identifiers and upload state, so credential scope, account ownership, metadata removal and service-specific policy need separate security/privacy review. Local file-name/path checks are explicit; profile JSON is capped at 256 KiB.
9. **RustChunk relevance:** The 1.20.1 client must display server/account-provided skins; this local chooser, wardrobe, cape overrides and cloud uploads are optional and not required for first playable game.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Account-integration, Cloud-upload, User-data, Optional-wardrobe, Version-specific; **Reason:** this judgment is against the approved Minecraft Java 1.20.1 Vanilla first-playable scope.
11. **Target-version implications:** Rebuild only vanilla skin decode/render contract for 1.20.1; do not import Microsoft/Ely.by upload or wardrobe flows without a separate product/security decision.
12. **Follow-up checks:** Separate skin rendering from local selection/upload; review profile-key isolation, PNG decode limits, account scopes, service terms, local storage permissions and deletion behavior.
13. **RustChunk implementation mapping:** Optional future local skin library isolated from base player-skin rendering.
14. **Evidence required before adoption:** 1.20.1 skin format/parity tests, malformed PNG/size tests, account isolation, upload authorization/security review and Android private-storage tests.
15. **Completion state:** COMPLETE_STATIC

## 0751 — `crates/horizon-client-render/src/pack_browser.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `78ee00d32e884a29a22ef5dabbfec559ed63a0a1`
3. **Size:** 23,709 bytes
4. **Coverage:** 1–639 EOF (639 logical lines; consecutive ranges); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Implements an in-game Modrinth resource-pack browser with search, category/resolution filters, game-version lookup, icons and asynchronous downloads.
6. **Dependencies / cross-references:** Modrinth v2 API, worker-thread channels, JSON search/version responses, HTTP download client, resource-pack directory and PNG icon decoding.
7. **Implementation / logic:** Builds encoded search/version URLs, parses project hits and primary version files, sanitizes filenames, avoids overwriting existing packs, downloads in worker threads and reports results to the UI through a channel.
8. **Findings:** External metadata and download URLs originate from a remote registry. A future client must define redirect/host policy, network timeouts, archive verification and provenance; a returned SHA-1 is optional and is not a substitute for a stronger local integrity policy. The browser is not part of Vanilla resource loading.
9. **RustChunk relevance:** Optional online convenience; not needed to launch or play Minecraft 1.20.1 Vanilla.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Online-service, Modrinth, Optional-UI, Network; **Reason:** Search/filter convenience is useful only after local resource-pack loading is stable; it is not a first-playable Vanilla dependency.
11. **Target-version implications:** The service schema and resource-pack compatibility queries must match 1.20.1; Modrinth project listings do not prove pack correctness or safety.
12. **Follow-up checks:** Before reuse, validate HTTPS/redirect destinations, content length, timeouts, SHA-1 presence/policy, archive contents, pack format and download cancellation.
13. **RustChunk implementation mapping:** Optional resource-pack discovery UI, separate from the core pack loader and launcher.
14. **Evidence required before adoption:** Host/redirect tests, malformed JSON, URL encoding, filename sanitization, collision/no-overwrite, large download, invalid archive, checksum and Android network lifecycle tests.
15. **Completion state:** COMPLETE_STATIC

## 0752 — `crates/horizon-client-render/src/pack_formats/colors.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9d1be4581e6f28c9bb29ec199629dfdcc54b8656`
3. **Size:** 4,395 bytes
4. **Coverage:** Complete read through EOF; exact pinned blob verified; exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Reads Polytone custom color definitions for block/biome and other pack-controlled palette overrides.
6. **Dependencies / cross-references:** Polytone resource-pack JSON, pack_palette tables, identifier matching and resource-source overlays.
7. **Implementation / logic:** Parses pack color declarations and produces lookup tables consumed by the optional pack palette layer.
8. **Findings:** This is a non-vanilla resource-pack extension. Its schema and resolution rules are Polytone-specific; any malformed/unknown identifiers must remain isolated from core resource loading.
9. **RustChunk relevance:** No requirement for first Vanilla 1.20.1 startup or rendering.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Polytone, Resource-pack-extension, Version-specific; **Reason:** The file implements an optional pack format rather than the standard Vanilla color resource path.
11. **Target-version implications:** The Polytone schema is not the 1.20.1 vanilla colormap contract.
12. **Follow-up checks:** If optional pack extensions are later approved, define strict JSON/schema limits, identifier validation, pack priority and fallback behavior.
13. **RustChunk implementation mapping:** Optional Polytone color adapter only.
14. **Evidence required before adoption:** Schema fixtures, malformed/unknown identifier tests, overlay priority tests and exact 1.20.1 colormap parity before adoption.
15. **Completion state:** COMPLETE_STATIC

## 0753 — `crates/horizon-client-render/src/pack_formats/custom_sky.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a691db268ef009fdce209cbed0d11121e4789a04`
3. **Size:** 9,232 bytes
4. **Coverage:** Complete read through EOF; exact pinned blob verified; exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Loads OptiFine-style custom sky layer definitions and associated texture/environment conditions.
6. **Dependencies / cross-references:** Resource-pack JSON/properties, sky-layer renderer, texture resources, dimension/time/weather conditions and pack stack.
7. **Implementation / logic:** Parses custom sky configuration, resolves referenced textures and prepares conditions/layers for the renderer's optional custom-sky path.
8. **Findings:** Custom sky is an OptiFine-compatible extension with format-specific conditions, texture rules and draw ordering; it can add memory and renderer-stage dependencies.
9. **RustChunk relevance:** Not needed for a first Vanilla 1.20.1 playable renderer.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** OptiFine, Custom-sky, Resource-pack-extension, Version-specific; **Reason:** Custom sky layers are an optional compatibility extension, not a Vanilla baseline requirement.
11. **Target-version implications:** Do not assume the Starling 26.3/OptiFine compatibility parser matches the 1.20.1 optifine-format subset or vanilla sky behavior.
12. **Follow-up checks:** Only revisit after vanilla sky parity; specify the exact supported format subset, dimensions, resource bounds, ordering and Android GPU budget.
13. **RustChunk implementation mapping:** Optional custom-sky adapter behind a separate renderer feature gate.
14. **Evidence required before adoption:** Versioned format fixtures, invalid texture/condition handling, dimension/time/weather transitions, render captures and target-GPU performance tests.
15. **Completion state:** COMPLETE_STATIC

## 0754 — `crates/horizon-client-render/src/pack_formats/item_bars.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a5aa213e6707c0078840f5950c4b20719aad5e07`
3. **Size:** 5,301 bytes
4. **Coverage:** 1–137 EOF (137 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Reads Polytone item-modifier durability-bar color definitions and maps an item's damage ratio to a color from a PNG row.
6. **Dependencies / cross-references:** Polytone item modifier JSON, target matching, PNG decoder, item-bar palette interface and resource-source overlay.
7. **Implementation / logic:** Finds `<item>_bar.png` or JSON-defined bar images, builds a row of RGB colors and chooses a pixel by clamped damage ratio; later matching definitions override earlier ones.
8. **Findings:** The decoder path slices the decoded RGBA buffer using width-derived length; correctness relies on the image decoder returning a buffer consistent with dimensions. The schema and target matcher are Polytone-specific and should not affect vanilla item durability bars.
9. **RustChunk relevance:** A standard durability bar may be needed in Vanilla, but this custom color override is not required.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Polytone, Item-bar-colors, Resource-pack-extension; **Reason:** The custom bar-color system is an optional Polytone extension.
11. **Target-version implications:** The optional JSON format and overlay priority do not establish the vanilla 1.20.1 durability-bar contract.
12. **Follow-up checks:** If reintroduced, validate decoded dimensions/pixel count, PNG size, empty rows, damage NaN handling, item target precedence and pack priority.
13. **RustChunk implementation mapping:** Optional durability-bar color extension, separate from vanilla item UI.
14. **Evidence required before adoption:** Malformed/oversized PNG tests, dimension/pixel consistency, damage boundary/non-finite values, target matching and overlay precedence tests.
15. **Completion state:** COMPLETE_STATIC

## 0755 — `crates/horizon-client-render/src/pack_formats/mod.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ca34383465c861e4e4bfd1c72802cffce53d6b97`
3. **Size:** 1,419 bytes
4. **Coverage:** Complete read through EOF; exact pinned blob verified; exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Defines the module boundary and exports for extra resource-pack formats supported alongside Vanilla.
6. **Dependencies / cross-references:** Polytone and OptiFine-style parser modules, pack hook interface and pack loading integration.
7. **Implementation / logic:** Organizes the optional format adapters and their public registration surface.
8. **Findings:** The module groups several non-vanilla formats; importing the module wholesale would couple the baseline resource loader to features outside the approved scope.
9. **RustChunk relevance:** No direct requirement for the initial Vanilla client.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Pack-format-registry, Extension-only, Version-specific; **Reason:** It exposes optional pack formats rather than core pack semantics.
11. **Target-version implications:** Format availability and semantics must be selected independently for 1.20.1; Starling's later version may support additions that did not exist in target.
12. **Follow-up checks:** Keep vanilla resource loading independent and register optional format implementations only through an explicitly approved extension boundary.
13. **RustChunk implementation mapping:** No direct base mapping; optional pack-format module boundary.
14. **Evidence required before adoption:** Dependency graph review and per-format version/security tests if optional compatibility is later authorized.
15. **Completion state:** COMPLETE_STATIC

## 0756 — `crates/horizon-client-render/src/pack_hooks.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f1751988c090d2b7b70592e02f69161b0314079e`
3. **Size:** 2,107 bytes
4. **Coverage:** 1–54 EOF (54 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Provides a platform-installed extension point for resource-pack formats beyond Vanilla, returning engine-owned palette/sky/emissive/item-bar types.
6. **Dependencies / cross-references:** ResourceSource, PackFormats trait, static OnceLock, custom color/sky/emissive/item-bar interfaces.
7. **Implementation / logic:** Installs a single static PackFormats implementation before first pack load; otherwise returns a Vanilla-only no-op implementation.
8. **Findings:** The first registration wins permanently; there is no replacement/reset mechanism. This is simple but constrains tests, resource reloads and plugin lifecycle, and makes initialization order part of the API contract.
9. **RustChunk relevance:** A Vanilla-only pack loader needs no extension hook at first playability.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Extension-API, Process-global-OnceLock, Optional-future; **Reason:** The project target is Vanilla; the hook exists only for extra pack formats.
11. **Target-version implications:** This is Starling's extension API and not a Minecraft vanilla 1.20.1 interface.
12. **Follow-up checks:** If an extension architecture is approved, define registration phase, duplicate-registration behavior, ownership, reset/test isolation, thread safety and failure policy.
13. **RustChunk implementation mapping:** Possible future ResourcePackFormatRegistry behind an optional boundary; not required for vanilla startup.
14. **Evidence required before adoption:** Registration-order tests, duplicate install, concurrency, pack reload, test isolation and extension-failure tests.
15. **Completion state:** COMPLETE_STATIC

## 0757 — `crates/horizon-client-render/src/pack_options_ui.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f806ef59d79d9b37ffd0ffcc8950550820f1fd56`
3. **Size:** 16,498 bytes
4. **Coverage:** 1–414 EOF (414 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Builds the options UI for Polytone/resource-pack-specific settings, including typed values and pack-scoped configuration controls.
6. **Dependencies / cross-references:** Pack options JSON, Polytone option descriptors, settings widgets, translation keys and resource-pack selection state.
7. **Implementation / logic:** Converts pack-defined option values into UI controls, handles user edits and writes updated values to the owning pack settings.
8. **Findings:** This is optional extension UI. It assumes the Polytone option model, key names and settings lifecycle; it should not be mixed into vanilla video/game options.
9. **RustChunk relevance:** No requirement for a first playable Vanilla 1.20.1 client.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Polytone, Configuration-UI, Resource-pack-extension; **Reason:** Pack-defined settings are optional and outside vanilla first-milestone scope.
11. **Target-version implications:** The settings schema is Polytone/26.3-specific and requires independent 1.20.1 validation if ever adopted.
12. **Follow-up checks:** Define option ownership, schema versioning, value bounds, reload behavior, persistence and failure handling before offering pack-defined options.
13. **RustChunk implementation mapping:** Optional PackOptions page adapter only.
14. **Evidence required before adoption:** Malformed option schema, bounds/enum/boolean types, pack reload, persistence, localization and Android touch-layout tests.
15. **Completion state:** COMPLETE_STATIC

## 0758 — `crates/horizon-client-render/src/pack_options_ui/tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f44affc304d0e6797f64b8ad2121c997e5b31a9f`
3. **Size:** 11,003 bytes
4. **Coverage:** 1–281 EOF (281 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Tests the Polytone pack-options UI mapping and interaction behavior.
6. **Dependencies / cross-references:** Pack options value descriptors, settings widgets, resource-pack fixture and UI event helpers.
7. **Implementation / logic:** Constructs synthetic pack settings and asserts mapping between declared values and generated controls/actions.
8. **Findings:** This file contains tests only; none were executed in this static audit. The assertions validate Starling's optional Polytone widget contract, not the 1.20.1 vanilla settings UI.
9. **RustChunk relevance:** Useful only as a testing-pattern reference for optional pack-defined settings.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Polytone, Version-specific; **Reason:** It contains no production behavior and tests an optional extension.
11. **Target-version implications:** The test fixtures and expected control types are format/version-specific.
12. **Follow-up checks:** If the extension is ever approved, rebuild tests against a documented target schema and execute them on the target branch.
13. **RustChunk implementation mapping:** Test-plan reference for optional pack settings; no production mapping.
14. **Evidence required before adoption:** Run malformed schema, setting persistence, reload and touch/UI interaction tests after implementation.
15. **Completion state:** COMPLETE_STATIC

## 0759 — `crates/horizon-client-render/src/pack_palette.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8ed56f265fb3237dce3a2834c4bcd2653e0d8eb6`
3. **Size:** 6,881 bytes
4. **Coverage:** 1–184 EOF (184 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Stores the resolved palette/overrides contributed by non-vanilla resource-pack formats, including custom colors and item-bar providers.
6. **Dependencies / cross-references:** PackFormats color tables, item-bar color provider, block/biome palette consumers and resource-pack stack precedence.
7. **Implementation / logic:** Builds a compact data bundle for palette lookups and delegates optional item-bar coloring to the installed extension provider.
8. **Findings:** The API is a bridge for extra format behavior; its lookups and precedence need to stay separate from the baseline vanilla colormap data to prevent extensions from changing core semantics unexpectedly.
9. **RustChunk relevance:** Vanilla block/biome colors are core, but these additional override tables are optional.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Polytone, Palette-extension, Version-specific; **Reason:** This file packages optional color overrides, not the baseline palette source.
11. **Target-version implications:** The optional palette extension cannot replace the exact 1.20.1 block/biome color tables.
12. **Follow-up checks:** Rebuild vanilla palette tables independently; only add extension overrides behind explicit pack-format capability and priority rules.
13. **RustChunk implementation mapping:** Optional extension palette adapter.
14. **Evidence required before adoption:** Target-version color fixtures, overlay priority, unknown IDs, missing palettes and isolation tests.
15. **Completion state:** COMPLETE_STATIC

## 0760 — `crates/horizon-client-render/src/pack_screen.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `3e46ac212232fa39ed9686fa5a4fea1469b02a2b`
3. **Size:** 109,657 bytes
4. **Coverage:** 1–2852 EOF (2852 logical lines; consecutive ranges <=400 lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Implements the resource-pack selection screen, including installed pack rows, enable/disable and ordering, compatibility/warning display, icon loading, drag/drop integration and UI interaction.
6. **Dependencies / cross-references:** Pack catalog/state, ResourceSource stack, pack metadata/icon textures, screen UI widgets, file import/browser helpers and rendering atlas slots.
7. **Implementation / logic:** Builds the displayed pack list from available resources, preserves selection/reordering, handles row and action input, updates pack-stack state and manages bounded icon slots/re-uploads when pixels or atlas revision changes.
8. **Findings:** This is a large Starling UI component and tightly coupled to desktop-style input and its widget/atlas pipeline. The core concepts—pack selection, priority ordering and clear status—are useful, but the complete screen is not suitable for direct Android/1.20.1 reuse.
9. **RustChunk relevance:** Resource-pack selection is eventually relevant to a useful client, but this 26.3 screen is not required to boot the first playable baseline.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Resource-pack-UI, Version-specific, Android-adaptation; **Reason:** Resource-pack selection is useful, but the current 26.3 UI and input architecture need a target-specific rewrite.
11. **Target-version implications:** Pack metadata, pack-format warnings and supported actions must be reconstructed from Minecraft 1.20.1; drag/drop is not the Android file-import path.
12. **Follow-up checks:** Define the minimal 1.20.1 pack manager, stack precedence, supported-format feedback, Android document-picker flow, touch interactions and bounded icon memory.
13. **RustChunk implementation mapping:** Rewrite as a smaller project-owned ResourcePackScreen after core resource loading works.
14. **Evidence required before adoption:** UI state/priority tests, malformed pack metadata, icon-cache invalidation, Android SAF import, orientation/scale/touch tests and visual parity.
15. **Completion state:** COMPLETE_STATIC

## 0761 — `crates/horizon-client-render/src/pack_tags.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `149eb77e1d55c8affc183d21d61a9b6eec81cff8`
3. **Size:** 4,636 bytes
4. **Coverage:** 1–125 EOF (125 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Merges resource-pack tag definitions for blocks/items/fluids and applies pack overlay precedence to tag JSON data.
6. **Dependencies / cross-references:** ResourceSource, tag JSON parsing, namespace/tag identifiers, pack stack order and game registry consumers.
7. **Implementation / logic:** Loads tag definitions across pack layers, merges or replaces values according to the supported overlay shape, and exposes resolved tag data.
8. **Findings:** Tag merge and replace semantics are target-version-sensitive; identifiers and registry sets must match the 1.20.1 registries, and invalid references need a clear rejection/diagnostic policy.
9. **RustChunk relevance:** Tags are part of vanilla resource/data loading and can matter to recipes, block behavior and client data.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Resource-pack-tags, Version-specific, Data-loading; **Reason:** The merge structure is useful but semantics and registries must be target-version exact.
11. **Target-version implications:** Do not copy the 26.3 tag file conventions or registry names wholesale into 1.20.1.
12. **Follow-up checks:** Compare exact 1.20.1 tag merge rules, replace flag, optional references, missing registry entries and deterministic pack priority.
13. **RustChunk implementation mapping:** Candidate project-owned TagLoader rebuilt for 1.20.1.
14. **Evidence required before adoption:** Versioned tag fixtures, overlay-order tests, missing/optional reference handling, duplicate values and deterministic output tests.
15. **Completion state:** COMPLETE_STATIC

## 0762 — `crates/horizon-client-render/src/packs.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `fd808ab98bc7015e27f44b60dea6467fc971e288`
3. **Size:** 121,158 bytes
4. **Coverage:** 1–3200 EOF (3200 logical lines; consecutive ranges <=400 lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Implements resource-pack discovery, stacked overlays and unified reads from directory/archive sources, with path filtering, resource listing and decompressed-size defenses.
6. **Dependencies / cross-references:** ResourceSource directory/ZIP readers, pack metadata, pack priority/overlays, resource IDs, archive entry validation and file-size limits.
7. **Implementation / logic:** Builds a layered pack source, resolves reads/listings according to stack precedence, filters invalid paths and restricts archive extraction/read sizes to avoid traversal and oversized content.
8. **Findings:** This is the most reusable resource-loading architecture in the tranche, but the resource-pack format version, metadata rules, file filters and overlay semantics are tied to Starling 26.3. Archive safeguards should be retained only after independent tests of all entry-name and size paths.
9. **RustChunk relevance:** Resource-pack stacking and unified directory/ZIP access are important for a complete Vanilla client.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Resource-pack-stack, Archive-security, Version-specific, Core-data-loading; **Reason:** The layered source abstraction is valuable, but pack protocol and metadata must be rewritten for 1.20.1.
11. **Target-version implications:** Rebuild pack metadata, pack_format acceptance, overlay directories, namespace/resource path rules and tag/asset behavior from exact 1.20.1 sources.
12. **Follow-up checks:** Validate traversal, absolute paths, duplicate names, symlinks, zip bombs, decompressed-size arithmetic, precedence, replace behavior, invalid UTF-8 and Android storage semantics.
13. **RustChunk implementation mapping:** Candidate core ResourcePackStack and ResourceSource layer rewritten against 1.20.1.
14. **Evidence required before adoption:** Adversarial ZIP/property tests, overlay priority fixtures, 1.20.1 pack-format parity, read/list consistency, large asset quotas and Android filesystem tests.
15. **Completion state:** COMPLETE_STATIC

## 0763 — `crates/horizon-client-render/src/packs/cache.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `92553a80d7abe6dbe259803d117863c70b27c61d`
3. **Size:** 53,872 bytes
4. **Coverage:** 1–1302 EOF (1302 logical lines; consecutive ranges <=400 lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Caches processed/decompressed pack data and validates cache hits using source/dependency markers and generated output signatures.
6. **Dependencies / cross-references:** ResourcePackStack, filesystem cache root, lock-file support, marker metadata, dependency hashes and materialized output tree.
7. **Implementation / logic:** Checks cache markers/dependencies, acquires a file lock when supported, uses an Android-compatible no-lock fallback when the filesystem does not support locking, materializes data and validates output signatures.
8. **Findings:** The no-lock fallback is necessary for some Android filesystems but requires explicit concurrent-writer behavior; cache publication and invalidation must remain atomic so two processes do not expose partial or mixed generations. Static source review does not prove that race occurs.
9. **RustChunk relevance:** A bounded cache can improve resource loading and startup, but the exact cache schema and data-version keys must be rebuilt for 1.20.1.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Resource-cache, Android-filesystem-locking, Atomic-publication; **Reason:** The cache pattern is useful if its Android fallback and atomicity are proven for RustChunk.
11. **Target-version implications:** Check target-version cache identity, atomic staging/rename, inter-process races on no-lock filesystems, corruption recovery and memory/disk quotas.
12. **Follow-up checks:** Use unique staging directories or an atomic generation marker; test two concurrent writers/readers, interrupted writes, stale dependencies and corrupt output.
13. **RustChunk implementation mapping:** Candidate project-owned PackCache with Android-safe publication and explicit quotas.
14. **Evidence required before adoption:** Concurrency stress tests, process-kill recovery, corrupt marker/output, dependency change, disk exhaustion and Android filesystem matrix.
15. **Completion state:** COMPLETE_STATIC

## 0764 — `crates/horizon-client-render/src/packs/import.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a0515580633e1dff7082bc2ca4369b915b3b9cda`
3. **Size:** 6,550 bytes
4. **Coverage:** 1–182 EOF (182 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Imports resource-pack archives into the managed pack directory while validating candidate paths and avoiding unsafe filesystem targets.
6. **Dependencies / cross-references:** ResourcePackStack, archive file path, directory creation/copy, symlink/path checks and pack list refresh.
7. **Implementation / logic:** Copies an accepted pack to the managed directory after checking source and destination conditions; uses safe path handling and rejects some unsafe archive/source cases.
8. **Findings:** The current import path assumes filesystem paths and desktop-style access. Android requires document/content URIs, persistable permissions, app-managed copies, cancellation and clear quota/error behavior.
9. **RustChunk relevance:** Pack import is useful later, but not a first-startup requirement.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Pack-import, Android-SAF, Archive-validation; **Reason:** The validation/copy sequence can inform a mobile importer, but the I/O boundary must be rewritten.
11. **Target-version implications:** Android Storage Access Framework/content-provider semantics differ from ordinary path-based import.
12. **Follow-up checks:** Implement Android document picker/share-intent import, safe copy to app-private storage, archive preflight, size/quota limits and atomic finalization.
13. **RustChunk implementation mapping:** Candidate Android ResourcePackImporter; not a direct code port.
14. **Evidence required before adoption:** SAF provider tests, URI permission expiry, symlink/path traversal, archive bombs, disk-full, cancellation and failed-import recovery.
15. **Completion state:** COMPLETE_STATIC

## 0765 — `crates/horizon-client-render/src/paged_maps.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `567619fdcc1107a43167aba53966dc925ab1d497`
3. **Size:** 9,420 bytes
4. **Coverage:** 1–237 EOF (237 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Manages GPU paging and texture lookup for custom/PBR resource-pack maps beyond the basic texture atlas.
6. **Dependencies / cross-references:** GPU buffers/textures, map pages, shader binding tables, pack map metadata and render pipeline capability.
7. **Implementation / logic:** Builds paged map data and GPU lookup structures for optional material/texture extensions.
8. **Findings:** This subsystem serves extended pack rendering rather than the vanilla base texture/atlas path; its extra GPU resources and binding contract add memory and shader complexity.
9. **RustChunk relevance:** Not required for the first Vanilla 1.20.1 renderer.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** PBR, Custom-map, GPU-allocation, Optional-future; **Reason:** The feature is an optional extension and adds complexity without enabling the vanilla first playable client.
11. **Target-version implications:** Custom PBR map schema and shader stages are not assumed to be vanilla 1.20.1 behavior.
12. **Follow-up checks:** Keep outside the base renderer; if later enabled, define a per-device memory budget, page/table bounds and fallback when GPU limits are insufficient.
13. **RustChunk implementation mapping:** Optional future PBR/custom-map subsystem only.
14. **Evidence required before adoption:** GPU limit tests, page-count/byte overflow, memory budget, fallback and render parity on low-memory Android devices.
15. **Completion state:** COMPLETE_STATIC

## 0766 — `crates/horizon-client-render/src/par.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5c7d280c5faf5d5c487d1cff200205e5f9458f6a`
3. **Size:** 1,841 bytes
4. **Coverage:** 1–52 EOF (52 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Provides a small scoped parallel-map helper for running independent per-item work across a bounded worker set and collecting results.
6. **Dependencies / cross-references:** Rust scoped threads, iterator/slice inputs and task closure/result handling.
7. **Implementation / logic:** Partitions work among worker threads and collects results for the caller while keeping borrowed inputs scoped to the operation.
8. **Findings:** Parallelism policy can oversubscribe small Android devices if worker count follows host CPU count without a cap; result ordering and panic propagation need to be explicit at each call site.
9. **RustChunk relevance:** The general helper can support CPU-heavy asset preparation, meshing or decoding, but it is not inherently needed for first boot.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Parallel-work-utility, Android-scheduling, Concurrency; **Reason:** The scoped worker pattern is reusable only after a bounded mobile concurrency policy is defined.
11. **Target-version implications:** Android big.LITTLE scheduling and a 6 GB device require a measured worker/memory policy; do not assume desktop CPU parallelism is optimal.
12. **Follow-up checks:** Define bounded worker count, cancellation, panic/error propagation, stable result order and backpressure before reuse.
13. **RustChunk implementation mapping:** Candidate small parallel_map utility with Android-aware concurrency policy.
14. **Evidence required before adoption:** Deterministic ordering tests, panic/error tests, cancellation, small-job overhead and Galaxy A22 CPU/memory profiling.
15. **Completion state:** COMPLETE_STATIC

## 0767 — `crates/horizon-client-render/src/particles.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `dbded910c14205b6b7b523e138b964364f82f015`
3. **Size:** 248,619 bytes
4. **Coverage:** 1–6248 EOF (6248 logical lines; consecutive ranges <=400 lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Implements the client particle engine, particle state/lifecycle, spawning/ticking, sprite selection, collision integration, rendering and many built-in particle behaviors, plus explosion and mod/Polytone integration.
6. **Dependencies / cross-references:** ParticleType registry, RandomSource/LegacyRandom, World/BlockFacts/Fluid, collision registry, resource-pack particle JSON/sprites, renderer vertices, mod providers, groups and Polytone models.
7. **Implementation / logic:** Constructs particles from typed options/providers, applies per-type lifetime/size/light/behavior, ticks and culls by distance/limits, resolves sprite frames, handles collision and emits render vertices; tracks explosion debris under a per-tick cap.
8. **Findings:** The enum/behavior roster contains particle types and compatibility paths from later Minecraft/Starling versions (the source explicitly documents TrailParticle behavior from 1.21.3 and later additions). It bundles vanilla, mod, Polytone and custom behavior into a large engine, so copying it would import unsupported types and extension dependencies into a 1.20.1 client.
9. **RustChunk relevance:** Particles are visible core gameplay behavior, so the lifecycle/render pattern is useful, but the implementation must be rebuilt against the exact 1.20.1 particle registry, packet options, random sequence and provider semantics.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Core-particles, Version-specific, Registry/protocol-parity, Render-pipeline; **Reason:** Particles are core behavior, but the 26.3/later-version roster and combined extension engine cannot be adopted directly.
11. **Target-version implications:** Reconstruct only 1.20.1 built-in particle types, spawn packet/option codecs, lifetime/motion/random rules, sprites and render layers; keep mod/Polytone providers out of the base path.
12. **Follow-up checks:** Build a source-to-source matrix of all 1.20.1 particle classes/options; verify RNG call order, counts, culling, collision, age/expiry, UV frames, light and network packet parity.
13. **RustChunk implementation mapping:** Rewrite as a smaller RustChunk ParticleEngine using 1.20.1 source contracts; isolate extension particles behind a separate future API.
14. **Evidence required before adoption:** Per-type JVM/reference fixtures, deterministic random-sequence tests, packet round trips, collision scenes, limits/culling, render captures and Android performance/memory profiling.
15. **Completion state:** COMPLETE_STATIC

## 0768 — `crates/horizon-client-render/src/particles/collide.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `356bd105f13df13fb91c2e34308c6c4d49b5c3d2`
3. **Size:** 921 bytes
4. **Coverage:** 1–25 EOF (25 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Applies block collision resolution to a particle's movement using shared scene-collision machinery.
6. **Dependencies / cross-references:** Particle AABB, SceneCollisions, world, cached block-collision registry and axis-aligned movement.
7. **Implementation / logic:** Skips the resolver when swept bounds contain no collidable cells; otherwise resolves movement and returns the input delta on resolver error.
8. **Findings:** The shared collision abstraction is a useful reuse point, but particle box/movement conventions and block collision data must match 1.20.1. Returning the original delta on errors is a fail-open fallback that should be consciously retained or changed.
9. **RustChunk relevance:** Particle collision is relevant to visible effects, but exact shapes and movement rules require target-version parity.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Particle-collision, Collision-shape-parity, Error-fallback; **Reason:** The shared collision path is useful only after its shapes and failure behavior are checked against 1.20.1.
11. **Target-version implications:** Use the 1.20.1 block shapes, fluid behavior and particle-specific collision semantics.
12. **Follow-up checks:** Test thin/partial shapes, fluids, unloaded chunks, resolver errors, swept bounds and axis ordering.
13. **RustChunk implementation mapping:** Candidate particle collision adapter over RustChunk's 1.20.1 SceneCollisions.
14. **Evidence required before adoption:** Golden movement fixtures against 1.20.1, edge cases for partial blocks/fluids and error/fallback behavior.
15. **Completion state:** COMPLETE_STATIC

## 0769 — `crates/horizon-client-render/src/particles/explosions.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `00d0b7844dc6afd3c9762baa55ee50064c0bebde`
3. **Size:** 7,540 bytes
4. **Coverage:** 1–202 EOF (202 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Models weighted explosion block-particle choices and produces center/debris particles during client explosion handling.
6. **Dependencies / cross-references:** ParticleEngine/ParticleOptions, random source, explosion radius/block count, block-air lookup and default Poof/Smoke entries.
7. **Implementation / logic:** Tracks explosions for the next client tick, distributes up to 512 debris particles across queued explosions, samples positions in a radius and selects particle options by weight.
8. **Findings:** Weighted random and the 512-particle cap are version-specific behavior; the module tests large weight totals against integer bounds, but exact cap/distribution and random call order must be compared with 1.20.1.
9. **RustChunk relevance:** Explosion particles are visible gameplay behavior and the tracking/deferred-emission pattern may be reusable.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Explosion-particles, Version-specific, Weighted-random; **Reason:** The tracker design is useful but exact selection and cap behavior require 1.20.1 parity.
11. **Target-version implications:** Rebuild from the 1.20.1 client explosion tracker and exact random/weight selection semantics.
12. **Follow-up checks:** Test one/multiple explosions, no-block and no-air cases, total weight overflow, cap boundary, seeded RNG order and radius distribution.
13. **RustChunk implementation mapping:** Candidate ClientExplosionParticleTracker implemented against 1.20.1.
14. **Evidence required before adoption:** Deterministic seeded reference tests, weighted-selection boundaries, cap behavior and explosion scene captures.
15. **Completion state:** COMPLETE_STATIC

## 0770 — `crates/horizon-client-render/src/particles/groups.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c19b83915fcf1ed371078c44e9972a00368a6540`
3. **Size:** 11,780 bytes
4. **Coverage:** 1–313 EOF (313 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Registers optional native-mod particle groups and their per-group limits/visibility settings.
6. **Dependencies / cross-references:** Mod API particle group declarations, ParticleEngine group storage, particle counts and resource reload.
7. **Implementation / logic:** Resolves group registrations into the engine and associates mod particle sets/instances with group-level caps and rendering visibility.
8. **Findings:** The behavior is driven by native mod registration and grouping semantics, not the Vanilla 1.20.1 built-in particle status/setting model.
9. **RustChunk relevance:** Not required for Vanilla first playability.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Mod-API, Particle-groups, Optional-future; **Reason:** This file only supports mod-defined particle groups beyond the Vanilla baseline.
11. **Target-version implications:** The registry and group ownership APIs are Starling mod extensions, not target's vanilla particle type contract.
12. **Follow-up checks:** Keep mod-defined groups isolated if a future mod loader is approved; define ownership, group limits and reload/unregister lifecycle.
13. **RustChunk implementation mapping:** Optional mod-particle-group API, not the base particle engine.
14. **Evidence required before adoption:** Duplicate registrations, group caps, removal/reload, visibility toggles and malicious limit tests.
15. **Completion state:** COMPLETE_STATIC

## 0771 — `crates/horizon-client-render/src/particles/mod_behaviour.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8e58fe02236dc1ad478a10a9bd163c311353d7af`
3. **Size:** 4,952 bytes
4. **Coverage:** 1–120 EOF (120 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Parses native mod particle behavior JSON, including velocity/jitter, animation mode, gravity, friction, lifetime, size and alpha ranges.
6. **Dependencies / cross-references:** Serde JSON, particle sprite sets, engine Particle state and mod resource-pack particles/<name>.json.
7. **Implementation / logic:** Rejects unknown fields and enforces finite/bounded numeric values before applying declared motion, sprite animation, lifetime and color/size curves.
8. **Findings:** The strict bounds are valuable defense-in-depth, but this is a native mod behavior schema and its loader lifecycle is optional; the schema cannot be treated as vanilla 1.20.1 particle data.
9. **RustChunk relevance:** No requirement for the initial Vanilla client; base particle providers should come from 1.20.1 built-in definitions.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Mod-API, Particle-behaviour-JSON, Optional-future; **Reason:** This is an optional extension schema, not Vanilla particle behavior.
11. **Target-version implications:** Do not enable native mod particle JSON without an explicit loader/product decision and target-version schema.
12. **Follow-up checks:** If added later, cap definition count/bytes, define reload/removal, unknown keys, ownership and per-particle allocation quotas.
13. **RustChunk implementation mapping:** Optional future mod particle JSON adapter.
14. **Evidence required before adoption:** Malformed JSON, unknown field, NaN/infinity, range limits, large sets, resource reload and ownership tests.
15. **Completion state:** COMPLETE_STATIC

## 0772 — `crates/horizon-client-render/src/particles/native.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8f66b3aaa01068842cf18b15a1b70b52423ce96f`
3. **Size:** 18,280 bytes
4. **Coverage:** 1–492 EOF (492 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Provides native mod particle controllers/providers and registration, letting mod code update a particle's position, velocity, color, size, lifetime, frame and spawn requests.
6. **Dependencies / cross-references:** ParticleController/ParticleProvider traits, mod API registration, particle engine state, world/level view and sprite sets.
7. **Implementation / logic:** Registers providers once, calls the provider on tick, validates positions/velocity against world bounds and rejects non-finite size/color before applying updates and spawn requests.
8. **Findings:** The provider callback is external mod code; there is no explicit panic containment visible at this adapter boundary. A panic policy must be defined before exposing callbacks in a new engine. OnceLock registration is permanent for the process.
9. **RustChunk relevance:** Not required for a Vanilla-only first client; could inform a future sandboxed extension API.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Mod-API, Native-provider, Callback-safety, Optional-future; **Reason:** External native particle callbacks are outside the approved Vanilla scope.
11. **Target-version implications:** This is Starling's native mod callback contract and is not part of Minecraft 1.20.1 vanilla particles.
12. **Follow-up checks:** If future mod support is authorized, define panic isolation, time/budget limits, callback ownership, registration reset/unload and allocation limits for spawned particles.
13. **RustChunk implementation mapping:** Optional future extension-provider interface isolated from base particle tick/draw.
14. **Evidence required before adoption:** Panic tests, callback time budget, malicious spawn count, invalid numeric output, registration/reload lifecycle and thread-safety tests.
15. **Completion state:** COMPLETE_STATIC

## 0773 — `crates/horizon-client-render/src/particles/options.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c05c469cde6e3ea1735358120623ba00621382ba`
3. **Size:** 6,820 bytes
4. **Coverage:** 1–170 EOF (170 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Defines typed particle spawn options for built-in, mod and resource-pack particles, including block tint, dust colors, item layers, geyser, vibration, trail, source and Polytone seed data.
6. **Dependencies / cross-references:** ParticleType registry, protocol option classes, item stack resolution, block sprites/tint, mod API PositionSource and Polytone seed.
7. **Implementation / logic:** Provides constructors for common option families and stores local/provider metadata separately within one options structure.
8. **Findings:** The structure explicitly includes compatibility behavior for pre-1.20.5 entity effects and pre-1.21.4 trail lifetimes, plus later-version Geyser/Trail/Vibration and Polytone fields. This is evidence it is not an exact 1.20.1 protocol model.
9. **RustChunk relevance:** Particle spawn option codecs are required for client/server compatibility, but this later-version combined struct must be rewritten.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Particle-protocol, Version-specific, Server-compatibility, Wire/local-separation; **Reason:** Protocol-facing option model must match 1.20.1 exactly; later-version compatibility fields should not leak into wire schema.
11. **Target-version implications:** Derive exact 1.20.1 particle option classes and packet codecs; separate wire data from client-local extension metadata.
12. **Follow-up checks:** Compare every 1.20.1 particle option codec, registry ID, defaults, random/constructor semantics and older server behavior; reject unknown/local-only fields from wire data.
13. **RustChunk implementation mapping:** Rewrite as ParticleSpawnOptions matching 1.20.1 protocol exactly; keep optional local metadata in another type.
14. **Evidence required before adoption:** Protocol round-trip fixtures, per-type decode/encode parity, malformed payload tests and client/server compatibility tests for 1.20.1.
15. **Completion state:** COMPLETE_STATIC

## 0774 — `crates/horizon-client-render/src/particles/polytone.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2f4db6c01252aefd11c4f331cfdc89e39b7a3575`
3. **Size:** 109,889 bytes
4. **Coverage:** 1–2783 EOF (2783 logical lines; consecutive ranges <=400 lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Implements Polytone custom particle resource-pack definitions and modifiers, including custom types, conditions, visual parameters, item/block filters and model behavior.
6. **Dependencies / cross-references:** Polytone JSON schemas, resource pack overlays, particle registry/engine, biome/block/item data, modifier/seed tables and optional GPU models.
7. **Implementation / logic:** Loads custom particle definitions and modifiers, resolves conditions and targets, creates per-type state/seed data and applies visual/lifetime/size/alpha/behavior changes to matching particles.
8. **Findings:** This module is a large third-party format extension with global registries/caches and additional data schemas; it significantly expands parser surface, memory use and reload lifecycle beyond Vanilla. None of its test modules were executed.
9. **RustChunk relevance:** Not required for the Vanilla 1.20.1 first playable client.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Polytone, Custom-particle-JSON, Resource-pack-extension, Version-specific; **Reason:** The subsystem implements an optional third-party resource-pack format.
11. **Target-version implications:** Polytone schema and later particle types are not a 1.20.1 vanilla contract.
12. **Follow-up checks:** Keep out of the baseline; if later enabled, audit definition count/bytes, cache invalidation, identifier/condition grammar, memory bounds and reload/unload semantics.
13. **RustChunk implementation mapping:** Optional future Polytone particle adapter behind a strict feature boundary.
14. **Evidence required before adoption:** Malformed/oversized JSON, condition complexity, cache/reload, item/block filter parity, memory caps and GPU fallback tests.
15. **Completion state:** COMPLETE_STATIC

## 0775 — `crates/horizon-client-render/src/particles/polytone_gpu.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f597af7b135c8c1067aeb2377c6d79c487020c45`
3. **Size:** 16,087 bytes
4. **Coverage:** 1–439 EOF (439 logical lines); exact source blob SHA and size matched to the frozen manifest and pinned source tree.
5. **Purpose:** Builds GPU render data for Polytone custom model particles, including billboard orientation modes and custom geometry/texturing.
6. **Dependencies / cross-references:** Polytone particle model data, WGSL/GPU buffers, renderer texture atlas and particle orientation transforms.
7. **Implementation / logic:** Converts optional particle model definitions into GPU-facing geometry and computes camera/velocity-based orientation for the model particle path.
8. **Findings:** This is an extension-only render path; it adds GPU bindings, model geometry and shader requirements not needed by vanilla particles.
9. **RustChunk relevance:** No requirement for first-playable Vanilla rendering.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Polytone, GPU-particles, Version-specific, Optional-future; **Reason:** The custom GPU model particle route is an optional extension.
11. **Target-version implications:** The model-particle format and shader ABI are Polytone/Starling-specific.
12. **Follow-up checks:** Keep it separate from baseline quad particles; if later adopted, validate geometry bounds, orientation degeneracies, GPU limits and graceful fallback.
13. **RustChunk implementation mapping:** Optional future GPU custom-particle model adapter.
14. **Evidence required before adoption:** Shader/layout validation, degenerate orientation tests, bounds/memory limits, device fallback and capture parity.
15. **Completion state:** COMPLETE_STATIC


## 0776 — `crates/horizon-client-render/src/particles/polytone_model.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8f0ce0d9ecff3c72c25b62092f00cdc06e52300e`
3. **Size:** 12,496 bytes
4. **Coverage:** 1–340 EOF (340 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Polytone model particles: resolves parent model textures and elements, face UVs and element rotations into model-space quads.
6. **Dependencies / cross-references:** ResourceSource pack overlay, serde_json model definitions, glam transforms, particle model registry and atlas.
7. **Implementation / logic:** Walks model parents to depth 8, merges child textures/elements, resolves #texture references and emits textured face quads.
8. **Findings:** Optional custom-particle model path; not needed by vanilla sprite particles. Parent/texture resolution and incomplete model JSON support need compatibility checks if adopted.
9. **RustChunk relevance:** No first-playable vanilla requirement; isolate from standard particle pipeline.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Polytone, custom-model-particles, Optional-future, Version-specific; **Reason:** Custom model particles are an optional Polytone extension and not part of the 1.20.1 vanilla baseline.
11. **Target-version implications:** Model inheritance, face UV defaults, rotations and supported model JSON must be checked against the exact target assets before any future adoption.
12. **Follow-up checks:** Keep outside baseline; if adopted, add bounded parent traversal, malformed model tests and atlas fallback.
13. **RustChunk implementation mapping:** Optional future model-particle loader, isolated from vanilla particle registration.
14. **Evidence required before adoption:** Model fixture tests for all six faces, parent chains, UV rotation/mirroring, malformed JSON, recursion and atlas fallback.
15. **Completion state:** COMPLETE_STATIC

## 0777 — `crates/horizon-client-render/src/particles/simple.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c5ec86decaf978f421efdff833ffc6869fce43b9`
3. **Size:** 7,036 bytes
4. **Coverage:** 1–162 EOF (162 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Ticks independent particle behaviours in parallel and returns deferred spark-trail work to the engine thread.
6. **Dependencies / cross-references:** ParticleEngine, Particle/ParticleLevel, sprite sets, horizon_threads worker policy and pending particle queue.
7. **Implementation / logic:** Runs simple per-particle behaviours in scoped worker chunks above a threshold; non-simple behaviours and child creation are finalized serially in original order.
8. **Findings:** The split preserves ordering for engine RNG and spawned particles, but worker count and thread-view/cache assumptions are Starling-specific; mobile scheduling needs a conservative cap.
9. **RustChunk relevance:** Useful optimization only after a correct serial particle tick exists.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Parallel-particles, Worker-pool, Version-specific; **Reason:** The serial/parallel separation is reusable, but particle behaviour coverage and worker policy must be rebuilt for 1.20.1 and Android.
11. **Target-version implications:** Target particle classes and tick semantics differ; device worker count, thermal throttling and shared-world safety require explicit mobile policy.
12. **Follow-up checks:** Implement serial tick first; add deterministic parallel fast-path only after parity and mobile profiling.
13. **RustChunk implementation mapping:** Particle tick scheduler optimization behind a feature/threshold gate.
14. **Evidence required before adoption:** Serial-versus-parallel state/RNG/spawn equivalence, panic handling, Android worker caps and stress tests.
15. **Completion state:** COMPLETE_STATIC

## 0778 — `crates/horizon-client-render/src/particles/spawn.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8e2fffe3acc3607b75e641867d85cf2f318741dc`
3. **Size:** 3,185 bytes
4. **Coverage:** 1–82 EOF (82 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Admits server particle events and creates particles, including Gaussian offsets/velocities and the spore-blossom limit.
6. **Dependencies / cross-references:** ParticleOptions, ParticleEngine RNG/seed stream, particle registry, server packet handler and pending queue.
7. **Implementation / logic:** For count zero it uses the supplied spread-scaled velocity; otherwise draws Gaussian position and velocity per particle, then routes through create/make and optional Polytone modifiers.
8. **Findings:** This is a core spawn boundary, but packet/options mapping, random draw order, particle registry and post-spawn modifiers are not a 1.20.1 contract.
9. **RustChunk relevance:** Needed in principle for vanilla server particle packets; implement only against the pinned 1.20.1 protocol and registry.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Particles, Network-packet, RNG-order, Version-specific; **Reason:** Reuse the spawn boundary and admission pattern, not the current options/registry/modifier ABI.
11. **Target-version implications:** Particle packet fields and types plus RNG semantics must be checked against 1.20.1; the Polytone modifier branch is excluded.
12. **Follow-up checks:** Rebuild packet-to-ParticleOptions conversion and test exact Gaussian RNG order and count/limit semantics.
13. **RustChunk implementation mapping:** Vanilla particle packet admission and bounded spawn queue.
14. **Evidence required before adoption:** Protocol fixture parity, seeded RNG sequence, zero/nonzero count cases, count caps and spore-limit tests.
15. **Completion state:** COMPLETE_STATIC

## 0779 — `crates/horizon-client-render/src/particles/tick_bench.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `cb80b4f986cc7b427f96c909cbe501b7589dc830`
3. **Size:** 8,750 bytes
4. **Coverage:** 1–245 EOF (245 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Stress benchmark and serial-versus-parallel parity test for particle engine workloads.
6. **Dependencies / cross-references:** ParticleEngine, BlockFacts/Chunk/World test fixtures, prepared 26.3 assets and timing harness.
7. **Implementation / logic:** Builds a synthetic particle scene, compares serial/threaded states and records per-tick spawn/tick cost; measurement test is ignored.
8. **Findings:** Test/benchmark-only source; prepared resources and scene assumptions do not belong in runtime.
9. **RustChunk relevance:** No runtime requirement; an equivalent target-specific benchmark may be written later.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Benchmark-only, Test-only, Version-specific; **Reason:** The file is not part of runtime and uses current-version stress fixtures.
11. **Target-version implications:** Benchmark baselines and particle mix must match the target build if later used.
12. **Follow-up checks:** Do not port into runtime; replace with a small 1.20.1 benchmark after baseline exists.
13. **RustChunk implementation mapping:** Optional performance benchmark and deterministic concurrency test.
14. **Evidence required before adoption:** Reproducible target assets, serial/threaded state equality, benchmark variance and Android device profiling.
15. **Completion state:** COMPLETE_STATIC

## 0780 — `crates/horizon-client-render/src/particles/view_cull.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `84a1712062c13da5c70dc2959f34733055217a7b`
3. **Size:** 4,807 bytes
4. **Coverage:** 1–139 EOF (139 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Particle frustum point test plus a small cached section-frustum result for optional particle culling.
6. **Dependencies / cross-references:** ParticleEngine render path, camera/frustum geometry, JoinedFrusta and particle bounds/radius.
7. **Implementation / logic:** Maps positions to 16-block sections, caches Outside/Intersects/Inside by section/radius, and uses conservative fallback for non-finite/out-of-range values.
8. **Findings:** This is a performance optimization; cache invalidation/collision and camera-relative coordinate semantics must be checked against the target renderer.
9. **RustChunk relevance:** Not required for the first playable baseline; a conservative vanilla per-particle visibility test can come first.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Rendering-optimization, Frustum-cache, Optional-future; **Reason:** Optional culling cache; preserve conservative fallback if a future renderer uses it.
11. **Target-version implications:** 1.20.1 frustum and particle bounds may differ; Android GPU/CPU trade-off must be measured.
12. **Follow-up checks:** Start with correctness-first vanilla visibility; evaluate this cache only after profiling.
13. **RustChunk implementation mapping:** Optional particle-culling cache.
14. **Evidence required before adoption:** Boundary/negative coordinate tests, radius rounding, cache collisions, camera-relative parity and visual false-negative tests.
15. **Completion state:** COMPLETE_STATIC

## 0781 — `crates/horizon-client-render/src/perf_capture.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `38d55af23d8dd100cbcbe70cc66cd4a8bd716f7d`
3. **Size:** 13,811 bytes
4. **Coverage:** 1–407 EOF (407 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Converts a stopped CPU/heap sampler session into a serialized performance-capture sample profile.
6. **Dependencies / cross-references:** horizon_threads profiler/heap sampler, symbolizer, horizon_perf_format tables and interner.
7. **Implementation / logic:** Builds shared function/node/context tables, maps CPU/wall/allocation/live weights and thread/block units into capture format.
8. **Findings:** Diagnostic performance tooling, not game runtime; platform assumptions include profiler and heap-sampling support.
9. **RustChunk relevance:** No first-playable requirement.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Performance-diagnostics, Profiling, Non-runtime; **Reason:** Performance capture is a separate diagnostics subsystem and does not advance vanilla game compatibility.
11. **Target-version implications:** The profiler, symbols and wire schema are Starling-specific and not necessary for Android game startup.
12. **Follow-up checks:** Keep out of the port baseline; consider separate developer diagnostics after launch.
13. **RustChunk implementation mapping:** Optional profiler export adapter.
14. **Evidence required before adoption:** Schema round-trip, symbolization safety, heap allocator frame filtering, overhead accuracy and Android platform availability.
15. **Completion state:** COMPLETE_STATIC

## 0782 — `crates/horizon-client-render/src/perf_capture/tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2d563574e1172ef6a1fb82779153b0972a8d1e71`
3. **Size:** 21,152 bytes
4. **Coverage:** 1–686 EOF (686 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Tests conversion of CPU/heap sampler profiles and validates serialized captures and query results.
6. **Dependencies / cross-references:** perf_capture converter, horizon_threads sampler/profile internals, horizon_perf_format writer, horizon_perf query CLI and test harness.
7. **Implementation / logic:** Constructs synthetic/live sampled stacks, verifies call-tree/context/weights and optional daily/ignored performance tests.
8. **Findings:** Test-only diagnostics coverage; several tests are intentionally ignored and depend on host profiling behavior.
9. **RustChunk relevance:** No runtime requirement.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Profiling, Host-dependent; **Reason:** The test module only validates optional performance tooling.
11. **Target-version implications:** Linux/host sampler timing and profiler format are not a 1.20.1 game dependency.
12. **Follow-up checks:** Do not port as runtime code; recreate tests only if a diagnostics module is later selected.
13. **RustChunk implementation mapping:** Optional tests for a future profiling feature.
14. **Evidence required before adoption:** Host sampler availability, noisy timing thresholds, heap capture and query round-trip.
15. **Completion state:** COMPLETE_STATIC

## 0783 — `crates/horizon-client-render/src/perf_gpu.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `3dfd1ca9d19f85bd0151d881d2d5fc0ade033246`
3. **Size:** 16,062 bytes
4. **Coverage:** 1–485 EOF (485 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Aggregates GPU pass timings and counters into performance-capture messages, including medians over a capture.
6. **Dependencies / cross-references:** wgpu adapter/readouts, horizon_perf_format GPU schema, renderer pack timing and string interner.
7. **Implementation / logic:** Collects per-frame Horizon/shader-pack pass and part times, GPU counters, adapter metadata and capture medians.
8. **Findings:** Developer telemetry only; device/backend-specific GPU counters are optional and not required for rendering.
9. **RustChunk relevance:** No first-playable requirement.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** GPU-profiling, Diagnostics, Optional-future; **Reason:** GPU pass capture is instrumentation rather than a game feature.
11. **Target-version implications:** wgpu backend/counter support varies widely on Android; no baseline dependency should be introduced.
12. **Follow-up checks:** Leave out; later diagnostics must gracefully omit unsupported counters.
13. **RustChunk implementation mapping:** Optional GPU timing export.
14. **Evidence required before adoption:** Backend capability matrix, absent counters, median semantics and low-overhead capture.
15. **Completion state:** COMPLETE_STATIC

## 0784 — `crates/horizon-client-render/src/poi_sections.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `460742792eb6af5a71e8974372793454ff95c24b`
3. **Size:** 9,787 bytes
4. **Coverage:** 1–268 EOF (268 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Caches points of interest by resident chunk section using weak section references and rebuilds after immutable section replacement.
6. **Dependencies / cross-references:** Chunk/Section Arc storage, block-state classifier, FxHashMap/Mutex and POI search callers.
7. **Implementation / logic:** Indexes POI block offsets per section, reuses cached lists while the same Section allocation remains, and prunes dead weak references.
8. **Findings:** Useful cache pattern for villager/POI searches, but depends on Starling chunk representation and registry-free block classifier.
9. **RustChunk relevance:** Potentially relevant once target POI/villager logic exists; do not copy the Arc/cache ABI directly.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** World-data, POI-cache, Concurrency; **Reason:** The weak-reference invalidation pattern can be adapted to a 1.20.1 world/POI index.
11. **Target-version implications:** Section storage, Y range and POI categories must match 1.20.1; locking and pruning costs need mobile evaluation.
12. **Follow-up checks:** Implement target POI semantics first; then add a bounded section cache with explicit invalidation.
13. **RustChunk implementation mapping:** Optional acceleration for vanilla POI searches.
14. **Evidence required before adoption:** Section replacement/edit invalidation, negative chunk coords, Y bounds, pruning, concurrency and POI result parity.
15. **Completion state:** COMPLETE_STATIC

## 0785 — `crates/horizon-client-render/src/polytone_post.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `7655822fab7ede2cc2969e45d51ec4e8dace8c0c`
3. **Size:** 9,319 bytes
4. **Coverage:** 1–255 EOF (255 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Reads Polytone post-chain JSON, compiles activation/uniform expressions and supplies extra targets/blocks to post effects.
6. **Dependencies / cross-references:** horizon_polytone expression/config parser, ResourceSource, post_chain Extras, frame/environment evaluation.
7. **Implementation / logic:** Loads post_chains and post_targets, compiles expression uniforms, emits active effects and std140 PolyGlobals blocks.
8. **Findings:** Entirely optional resource-pack extension; depends on Polytone wiki/config and the current post-chain ABI.
9. **RustChunk relevance:** No vanilla 1.20.1 baseline requirement.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Polytone, Resource-pack-extension, Optional-future; **Reason:** Polytone post chains are not required for vanilla resource-pack rendering.
11. **Target-version implications:** The extension schema and uniform block contract are versioned and coupled to the newer post renderer.
12. **Follow-up checks:** Keep separate from vanilla post effects; revisit only after target vanilla chains work.
13. **RustChunk implementation mapping:** Optional Polytone post-chain adapter.
14. **Evidence required before adoption:** Expression limits, JSON validation, target size bounds, std140 ABI and pack reload tests.
15. **Completion state:** COMPLETE_STATIC

## 0786 — `crates/horizon-client-render/src/post_chain.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4bdbc8af8d32117c74072cba9ef1ca462e6f421d`
3. **Size:** 102,322 bytes
4. **Coverage:** 1–2620 EOF (2,620 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Loads and executes vanilla/resource-pack post-effect chains, targets, GLSL passes, textures, depth inputs, uniform blocks and asynchronous preload.
6. **Dependencies / cross-references:** ResourceSource, serde_json, wgpu pipelines/textures, post_glsl translator, shader assets, renderer depth and timing APIs.
7. **Implementation / logic:** Parses target/pass/input/uniform config, creates internal targets and pipelines, flips frame rows for GL semantics, loads textures and executes passes with optional depth and async preload.
8. **Findings:** Large renderer subsystem with current 26.3 shader names/ABI, reverse-Z assumptions, custom extras and wgpu API; contains version-specific fallback behavior.
9. **RustChunk relevance:** Vanilla post effects are part of the visual pipeline, but this implementation cannot be copied as-is.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Post-processing, WGPU-renderer, Shader-ABI, Version-specific; **Reason:** Rebuild a minimal 1.20.1 post chain only after the target render graph is established; separate optional shader-pack features.
11. **Target-version implications:** The target version's post_effect JSON, shader resources, uniforms, render targets, depth conventions and supported effects must be enumerated from 1.20.1 assets.
12. **Follow-up checks:** Start with target vanilla chains and known built-ins; add depth/custom GLSL/async preloading only when validated.
13. **RustChunk implementation mapping:** New 1.20.1 post-effect graph and renderer adapter.
14. **Evidence required before adoption:** Per-chain asset parity, target dimensions/clears, std140 packing, depth orientation, GL row orientation, shader compilation, resize/reload and GPU validation.
15. **Completion state:** COMPLETE_STATIC

## 0787 — `crates/horizon-client-render/src/post_chain.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `69d54ec6820530e90dc4c5de12b2bda2169c2ea8`
3. **Size:** 4,911 bytes
4. **Coverage:** 1–135 EOF (135 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** WGSL stand-in shaders for built-in vanilla post passes such as invert, blit, bits, color convolution, blur and spiderclip.
6. **Dependencies / cross-references:** post_chain.rs pipeline bindings, WGSL/naga, wgpu render pipeline and post effect uniform ABI.
7. **Implementation / logic:** Implements fullscreen triangles, GL-row orientation, sampling, uniform-controlled color effects and blur/spiderclip fragments.
8. **Findings:** The equations are useful references, but the shader set and uniform meanings are tied to the current post-effect version.
9. **RustChunk relevance:** Only reuse after the 1.20.1 post-effect pipeline and shader constants are confirmed.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** WGSL, Post-processing, Shader-ABI; **Reason:** Individual shader math may be adapted; bindings, vertex conventions and uniform layouts must be rebuilt.
11. **Target-version implications:** 1.20.1 shader assets and uniform block layout may differ; Android shader precision/performance needs validation.
12. **Follow-up checks:** Port only the vanilla passes present in 1.20.1 and validate each against reference output.
13. **RustChunk implementation mapping:** Target-version built-in post shader library.
14. **Evidence required before adoption:** Naga validation, std140 offsets, orientation, filter edge behavior, pixel parity and mobile GPU compilation.
15. **Completion state:** COMPLETE_STATIC

## 0788 — `crates/horizon-client-render/src/post_glsl.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `1efa0c8c7252c3d1b1779611be299d4f73d059f8`
3. **Size:** 12,921 bytes
4. **Coverage:** 1–323 EOF (323 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Translates vanilla/resource-pack GLSL 330 post shaders and includes into naga modules with rewritten uniform/sampler bindings.
6. **Dependencies / cross-references:** ResourceSource, naga GLSL frontend/validator, post_chain Program layout and GLSL include resources.
7. **Implementation / logic:** Reads .vsh/.fsh and bounded recursive includes, blanks comments, rewrites uniform blocks/samplers and wraps vertex main to invert clip Y.
8. **Findings:** This is primarily a compatibility bridge for arbitrary pack GLSL; built-in vanilla passes have WGSL stand-ins.
9. **RustChunk relevance:** Not needed for a first playable vanilla build if the target uses its own validated built-in shader set.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** GLSL-translator, Shader-pack-compatibility, Optional-future; **Reason:** Custom shader-pack translation is optional and should not block core game rendering.
11. **Target-version implications:** The supported GLSL dialect and shader resources need exact 1.20.1 compatibility; translator edge cases remain.
12. **Follow-up checks:** Defer arbitrary GLSL; support the small target vanilla shader set first.
13. **RustChunk implementation mapping:** Optional custom post shader-pack translator.
14. **Evidence required before adoption:** Include recursion/path safety, comment/parser edge cases, sampler bindings, GLSL/Naga validation and pack failure fallback.
15. **Completion state:** COMPLETE_STATIC

## 0789 — `crates/horizon-client-render/src/potent_sulfur.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `218d7f112814e6993de3f94977dd4e7d08396a3a`
3. **Size:** 5,213 bytes
4. **Coverage:** 1–125 EOF (125 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Implements Potent Sulfur geyser and noxious-gas reach/line-of-sight queries against world collision shapes.
6. **Dependencies / cross-references:** ParticleLevel/world block facts, fluid source queries, collision binding/context and block traversal.
7. **Implementation / logic:** Finds a gas source above water, counts unobstructed geyser height, checks reach radius and collider line-of-sight.
8. **Findings:** Feature is not in the 1.20.1 vanilla baseline; also shares a newer ParticleLevel/collision API.
9. **RustChunk relevance:** No target-version requirement.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Post-1.20.1-feature, Collision, Version-specific; **Reason:** This is a newer block feature outside 1.20.1 vanilla.
11. **Target-version implications:** Do not add this feature to the 1.20.1 registry or packet model.
12. **Follow-up checks:** Exclude from baseline; do not let it leak into target block/entity tables.
13. **RustChunk implementation mapping:** No baseline mapping; keep as a version-excluded reference.
14. **Evidence required before adoption:** Confirm target registry has no Potent Sulfur; if future versioned support is considered, add collision/fluid parity tests.
15. **Completion state:** COMPLETE_STATIC

## 0790 — `crates/horizon-client-render/src/preedit.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e938ae9c92708ae0dea6405c78f7f6b9acbb51ab`
3. **Size:** 14,851 bytes
4. **Coverage:** 1–421 EOF (421 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Tracks IME composition, caret/selection styling, overlay drawing and candidate-window cursor area for text fields.
6. **Dependencies / cross-references:** SDL/winit IME events, text/font/HUD renderer, UI fields and platform window text-input-area API.
7. **Implementation / logic:** Converts byte/code-point ranges, tracks preedit/commit, suppresses one trailing physical key for 50ms and draws composition under the caret.
8. **Findings:** Core input UX is relevant to Android text entry, but SDL/winit event contracts and global state must be replaced or integrated with Android IME.
9. **RustChunk relevance:** Important for chat/search/text input on Android; retain composition and cursor behavior, not desktop window APIs.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Android-IME, Text-input, Platform-bridge; **Reason:** Reuse the composition model and tests; wire to Android InputConnection/IME and the selected window/input backend.
11. **Target-version implications:** UTF-16/code-point/UTF-8 offsets differ; Android composing spans, selection updates, commit/cancel and focus lifecycle need explicit conversion.
12. **Follow-up checks:** Design the Android IME bridge before text widgets; test emoji, CJK composition, selection and Enter/Escape handling.
13. **RustChunk implementation mapping:** Android text composition state and platform cursor-area bridge.
14. **Evidence required before adoption:** InputConnection integration, UTF-16 offsets, composing spans, commit/cancel, focus reset, duplicate key suppression and device tests.
15. **Completion state:** COMPLETE_STATIC

## 0791 — `crates/horizon-client-render/src/prepared_model.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `7b74f2d4072ce9190286cb1fdac5b46600aded0b`
3. **Size:** 1,281 bytes
4. **Coverage:** 1–31 EOF (31 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** WGSL vertex shader for generation-owned prepared entity-model geometry and normals.
6. **Dependencies / cross-references:** Entity vertex shader interface, prepared-model vertex buffers, camera-relative transforms and WGSL renderer.
7. **Implementation / logic:** Reconstructs model/normal matrices from packed attributes, transforms position/normals, tint and light into entity_vertex.
8. **Findings:** GPU prepared-model path is an optimization and is not required for baseline model rendering.
9. **RustChunk relevance:** No first-playable requirement.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** GPU-optimization, Prepared-geometry, Optional-future; **Reason:** Optional geometry preparation shader; standard entity mesh rendering can be implemented first.
11. **Target-version implications:** Attribute ABI and normal encoding are renderer-specific and not a 1.20.1 contract.
12. **Follow-up checks:** Keep out of baseline; revisit only if profiling shows model transform cost matters.
13. **RustChunk implementation mapping:** Optional prepared-model rendering path.
14. **Evidence required before adoption:** Vertex-layout parity, normal matrix correctness, zero normals, lighting/tint, large-world precision and GPU validation.
15. **Completion state:** COMPLETE_STATIC

## 0792 — `crates/horizon-client-render/src/providers.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9e2c0b7b37c184c6161bf0752c7b29a094a7b77b`
3. **Size:** 6,337 bytes
4. **Coverage:** 1–178 EOF (178 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Loads and evaluates context_int_provider/context_float_provider JSON values for fuel/brewing and compost layer chance.
6. **Dependencies / cross-references:** Data-pack JSON, item registry/fuel metadata, serde_json and context condition lookup.
7. **Implementation / logic:** Recursively evaluates arithmetic/reference/conditional provider nodes with a depth cap and resolves fuel time/speed and compost probability.
8. **Findings:** Provider schema and fast-cooking condition are newer data-driven content; not a 1.20.1 data-pack contract.
9. **RustChunk relevance:** No direct baseline requirement unless the target data schema actually contains these providers.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Data-pack-provider, Version-specific, Optional-future; **Reason:** Do not port a later provider schema into 1.20.1; implement only target version's vanilla providers.
11. **Target-version implications:** Target data definitions, condition set, integer overflow and division semantics require target source parity.
12. **Follow-up checks:** Use the 1.20.1 data-pack codecs; exclude context provider loader unless target resources prove it exists.
13. **RustChunk implementation mapping:** No baseline mapping; optional later data-driven provider adapter.
14. **Evidence required before adoption:** Schema inventory against target assets, recursion/cycle handling, arithmetic overflow and reference resolution.
15. **Completion state:** COMPLETE_STATIC

## 0793 — `crates/horizon-client-render/src/pvp.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `7cdbc533e33bededc0efdd83d86b006fa6128a9d`
3. **Size:** 74,728 bytes
4. **Coverage:** 1–1836 EOF (1,836 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Adds non-vanilla PvP/custom HUD options: crosshair, outlines, hit tint, combat tweaks, view time/weather and legacy combat presentation.
6. **Dependencies / cross-references:** Horizon extras settings, Pvp HUD widgets, particles/render hooks, localization, mod list and combat integration.
7. **Implementation / logic:** Serializes settings, cycles options, draws custom masks/colors and toggles optional HUD/combat behaviors; defaults mostly preserve vanilla appearance.
8. **Findings:** This is a product-specific enhancement suite, not vanilla gameplay; combat rules can affect hosted LAN behavior and must not enter the approved baseline.
9. **RustChunk relevance:** Explicitly outside Vanilla-only scope.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Horizon-extras, PvP-UI, Non-vanilla, Optional-future; **Reason:** Do not import Horizon's extras into the vanilla port.
11. **Target-version implications:** Target 1.20.1 combat, HUD and rendering contracts differ; any future options need clear separation from server-authoritative gameplay.
12. **Follow-up checks:** Exclude from initial port; implement only after vanilla baseline and with explicit user approval.
13. **RustChunk implementation mapping:** No baseline mapping; optional cosmetic extras only.
14. **Evidence required before adoption:** Verify no settings/packet/combat modifications enter baseline; future feature parity and server-authoritative behavior.
15. **Completion state:** COMPLETE_STATIC

## 0794 — `crates/horizon-client-render/src/pvp_hud.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d1290ba5473ca3acc13da63919a05b9712f6fdd1`
3. **Size:** 26,907 bytes
4. **Coverage:** 1–793 EOF (793 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Builds and positions Horizon's extra HUD widgets, including durability, combo, CPS, speed, reach, clock, keystrokes and draggable layout.
6. **Dependencies / cross-references:** Pvp settings, item/effect icons, GUI font, widget renderer and extras_hud corner placement.
7. **Implementation / logic:** Caches widget lines, computes dimensions/positions and stores draggable layout fractions with snapping.
8. **Findings:** Entire file implements optional custom HUD widgets rather than vanilla HUD.
9. **RustChunk relevance:** Outside approved Vanilla-only baseline.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Horizon-extras, Custom-HUD, Non-vanilla; **Reason:** Do not port the additional widgets into the initial vanilla HUD.
11. **Target-version implications:** Item durability, HUD and input APIs are version-specific; optional display-only metrics still need privacy/performance choices.
12. **Follow-up checks:** Keep vanilla HUD only; revisit custom widgets separately after baseline approval.
13. **RustChunk implementation mapping:** No baseline mapping; optional overlay extension.
14. **Evidence required before adoption:** Check no custom metrics or HUD editor become default; future UI scaling, touch dragging and layout persistence tests.
15. **Completion state:** COMPLETE_STATIC

## 0795 — `crates/horizon-client-render/src/random_source.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5438a62bbb8a9b75c3f94a28554e4ee8d7eeb452`
3. **Size:** 12,428 bytes
4. **Coverage:** 1–328 EOF (328 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Creates unseeded Java-style random sources and provides deterministic seed record/replay and ordered allocation scopes for parity tests.
6. **Dependencies / cross-references:** horizon_core LegacyRandom, atomic/thread-local seed uniquifier, ordered parallel draws and diagnostic replay.
7. **Implementation / logic:** Allocates unique seeds using the uniquifier and clock, offers repeat-per-thread dev mode and records/replays exact seed allocation tapes.
8. **Findings:** Random behavior is foundational, but newer seed ordering/replay helpers are coupled to Starling's parallel world/particle architecture.
9. **RustChunk relevance:** The target needs exact 1.20.1 RandomSource semantics and reproducible test seeding.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** RNG, Determinism, Threading; **Reason:** Rebuild the 1.20.1 random-source abstraction; use this as a reference for unique seed lifecycle and deterministic tests only.
11. **Target-version implications:** Java 1.20.1 random implementations/seed uniquifier and stream consumption must be verified; LegacyRandom may not cover all target RNG algorithms.
12. **Follow-up checks:** Inventory every 1.20.1 RandomSource implementation and implement exact seeded/unseeded behavior before gameplay parity.
13. **RustChunk implementation mapping:** Target-version random source and test seed harness.
14. **Evidence required before adoption:** Known vectors against Java 1.20.1, cross-thread allocation ordering, replay under panic, overflow and stream isolation.
15. **Completion state:** COMPLETE_STATIC

## 0796 — `crates/horizon-client-render/src/rt_unpack.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `58214f120d7406934aa9949f2d5a798874aa81db`
3. **Size:** 1,262 bytes
4. **Coverage:** 1–33 EOF (33 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** WGSL compute pass unpacks section solid quads into ray-tracing vertex records for acceleration-structure building.
6. **Dependencies / cross-references:** Terrain section vertex storage, GPU compute dispatch, ray-tracing/BLAS path and storage buffers.
7. **Implementation / logic:** Dispatches one invocation per section vertex, extracts packed corner attributes and writes six-word vertex records.
8. **Findings:** Requires optional ray tracing acceleration structure support and a specialized rendering path.
9. **RustChunk relevance:** No first-playable requirement.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Ray-tracing, GPU-compute, Optional-future; **Reason:** Ray tracing is not needed for the baseline renderer.
11. **Target-version implications:** Device capability and memory constraints are highly variable on Android.
12. **Follow-up checks:** Exclude from baseline; prefer conventional GPU rendering.
13. **RustChunk implementation mapping:** No baseline mapping; optional ray-tracing adapter.
14. **Evidence required before adoption:** Capability gating, bounds/dispatch validation, buffer limits and device fallback.
15. **Completion state:** COMPLETE_STATIC

## 0797 — `crates/horizon-client-render/src/screen.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c17074011cfd0d4077a396690b26c5e4ada1a247`
3. **Size:** 3,075 bytes
4. **Coverage:** 1–71 EOF (71 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** WGSL screen shader for camera/fullscreen overlays, atlas sampling, blur/clamp/repeat and vignette blending.
6. **Dependencies / cross-references:** ScreenEffects quad layout, HUD atlas, wgpu samplers and render pipelines.
7. **Implementation / logic:** Samples atlas sprite rectangles with nearest/linear samplers, supports clamp/repeat and applies alpha/vignette fragment behavior.
8. **Findings:** The overlay concepts are vanilla, but shader ABI and atlas sampler layout are Starling-specific.
9. **RustChunk relevance:** Relevant to vanilla visual overlays once the 1.20.1 render path is defined.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Screen-overlays, WGSL, Shader-ABI; **Reason:** Port the vanilla overlay shader behavior and rebuild the target GPU bindings.
11. **Target-version implications:** Texture metadata, atlas packing, sampler state and overlay blend conventions must match 1.20.1.
12. **Follow-up checks:** Use the target's vanilla overlay list first; port only required passes and validate blending/filtering.
13. **RustChunk implementation mapping:** Target-version fullscreen HUD/camera overlay shader.
14. **Evidence required before adoption:** Texture-coordinate orientation, atlas edges, alpha discard, vignette blend and mobile GPU shader validation.
15. **Completion state:** COMPLETE_STATIC

## 0798 — `crates/horizon-client-render/src/screen_draw.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `21d9b257e8ff4fe7a686d2452c4cd39a73cf4ebe`
3. **Size:** 55,663 bytes
4. **Coverage:** 1–1575 EOF (1,575 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Records GUI draw calls and paints vanilla-style widgets, labels, buttons, text fields, tooltips and nested scissors.
6. **Dependencies / cross-references:** Font/Text model, HUD atlas/batch, UI widgets, screen extraction and input/preedit integration.
7. **Implementation / logic:** Builds Draw commands, measures/wraps styled text, implements buttons/edit fields and paints sprites/text/blits with nested scissor clipping.
8. **Findings:** Strongly reusable GUI architecture, but desktop input and current screen layout semantics need 1.20.1 parity and Android touch support.
9. **RustChunk relevance:** Core UI is necessary for menus/settings/chat; port incrementally with target vanilla layouts.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** GUI, Text-layout, Android-touch, Version-specific; **Reason:** Retain draw-list separation and widget contracts; rebuild input dispatch, layouts and rendering for Android/1.20.1.
11. **Target-version implications:** Font metrics, UTF-16 limits, text wrapping, screen dimensions, mouse assumptions and clip stack need target validation.
12. **Follow-up checks:** Start with title/settings/chat and text fields; add buttons, tooltips, pack screen only as target screens are implemented.
13. **RustChunk implementation mapping:** Target-version screen draw list and Android widget/input layer.
14. **Evidence required before adoption:** Text parity incl. Unicode/format codes, scissor nesting, touch focus/keyboard, cursor/IME, resize and screenshot comparisons.
15. **Completion state:** COMPLETE_STATIC

## 0799 — `crates/horizon-client-render/src/screen_effects.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `047ca6a0a99045f2a01f09244e1529f960202c9e`
3. **Size:** 21,871 bytes
4. **Coverage:** 1–574 EOF (574 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Builds vanilla camera overlays and custom mod camera-space quads for block, water, fire, vignette, portal and nausea effects.
6. **Dependencies / cross-references:** Screen WGSL, HUD atlas, texture metadata, effect instances, camera projection and optional mod API hooks.
7. **Implementation / logic:** Advances portal/nausea/vignette state and creates clip-space quads with appropriate blend/filter/tint behavior.
8. **Findings:** Vanilla overlay behavior is relevant, but the mod-provided camera quads and exact renderer projection are optional Starling extensions.
9. **RustChunk relevance:** Adapt vanilla effects; keep mod hooks out of the first playable baseline.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Vanilla-overlays, Camera-space, Mod-hooks, Version-specific; **Reason:** Port only vanilla overlays first, with mod camera quads as a separate optional extension.
11. **Target-version implications:** 1.20.1 effect timing, portal/nausea transitions, texture metadata and camera projection must match the target.
12. **Follow-up checks:** Reimplement vanilla block/water/fire/vignette/portal overlays against target assets and isolate replaceable mod hooks.
13. **RustChunk implementation mapping:** Target-version screen-effect state and overlay renderer.
14. **Evidence required before adoption:** Tick timing, alpha/world tint, texture sampling, camera projection, effect transition and Android GPU visual parity.
15. **Completion state:** COMPLETE_STATIC

## 0800 — `crates/horizon-client-render/src/sculk.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `fb32102c44192808582557c5cc5c7b6cb61e2c3c`
3. **Size:** 37,406 bytes
4. **Coverage:** 1–1021 EOF (1,021 logical lines); exact source blob SHA and byte size matched the frozen Master Register and pinned source tree.
5. **Purpose:** Implements GameEvent frequencies, vibration selector/travel/save data, sculk block entities, sculk spreader cursor persistence and Warden warning tracker.
6. **Dependencies / cross-references:** Chunk block entities, NBT Tag codec, Who/event-source identity, block traversal/collision and SculkSpreader world logic.
7. **Implementation / logic:** Maps event frequencies/listener filters, chooses nearest/loudest same-tick vibration, advances travel, serializes vibration UUIDs and sculk cursors, and updates warning levels.
8. **Findings:** Sculk is in 1.20.1, but this implementation uses a later event table and current block-entity/world APIs; must be checked field-by-field against 1.20.1.
9. **RustChunk relevance:** Core vanilla gameplay system, but current implementation is not safe to copy directly.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Sculk, Game-events, NBT, Version-specific; **Reason:** Reimplement the 1.20.1 sculk/vibration contract using target registries, block entities, event tags and NBT codecs.
11. **Target-version implications:** Event frequency/radius/tag lists, listener validation, UUID persistence, cursor caps/delays and Warden tracker fields must be matched to 1.20.1.
12. **Follow-up checks:** Build target event/tag tables and NBT codecs first; then port listener selection/travel and sculk entity logic with target fixtures.
13. **RustChunk implementation mapping:** 1.20.1 GameEvent/VibrationSystem, sculk block entities and WardenSpawnTracker.
14. **Evidence required before adoption:** Vanilla 1.20.1 source/data parity, event/tag coverage, vibration travel/occlusion, malformed NBT, save-load and multiplayer event tests.
15. **Completion state:** COMPLETE_STATIC

