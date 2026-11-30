<!-- 200-ID audit window 0401–0600; exceptional grant currently authorizes 0401–0500 only. -->

# RustChunk — Starling Source Audit Ledger (0401–0600)

This is one 200-record window. The current exceptional grant authorizes only IDs 0401–0500; IDs 0501–0600 remain unauthorized. Static source review only.

## 0401 — `crates/horizon-client-render/src/gfx/adreno.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f533c275fdaff59dff18506f992edeb3486f6a73`
3. **Size:** 3,946 bytes
4. **Coverage:** lines 1–103; complete read through EOF
5. **Purpose:** selects a specialized Android/Vulkan/Adreno terrain pipeline and wraps fallible pipeline creation with a fallback
6. **Dependencies / cross-references:** wgpu AdapterInfo and RenderPipelineDescriptor; reuse::On; terrain shader entry points; source comments credit Vasysik/horizon-android
7. **Implementation / logic:** requires Android + Vulkan + adapter name containing `Adreno`; creates a reversed-depth triangle-list pipeline and returns None when creation fails
8. **Findings:** name substring is a coarse selector; cited performance measurements are for Adreno 710 only; license/provenance must be checked before reuse
9. **RustChunk relevance:** optional device-specific optimization after portable rendering works, not a base renderer dependency
10. **Decision:** Primary Adaptable; Qualifiers Reference, Version-specific, License-review-required; keep the fallback and isolate vendor heuristics
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; comments and shader entry points are Starling 26.3-era; no Galaxy A22 compatibility proven
12. **Follow-up checks:** review license notices; profile adapter/driver and compare image parity and failure fallback
13. **RustChunk implementation mapping:** future optional RendererBackend device-quirk policy
14. **Evidence required before adoption:** license review, A22 device/driver matrix, frame-time comparison and render/fallback tests
15. **Completion state:** COMPLETE_STATIC

## 0402 — `crates/horizon-client-render/src/gfx/animate.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2929a1a1e336c1afe658c5989eae8019dd33d56a`
3. **Size:** 42,550 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1067; complete read through EOF
5. **Purpose:** updates animated sprite frame/mipmap data with compute-shader or CPU fallback
6. **Dependencies / cross-references:** animate.wgsl; sprite animation metadata; mip settings; Uploads; wgpu; optional Polytone expressions and pack timing
7. **Implementation / logic:** groups sprites and animation chains, caps storage by device limits, updates changed active layers and uses GPU compute only when capability checks pass; otherwise mixes on CPU
8. **Findings:** CPU/GPU share integer blend semantics; active masks reduce work; extra expression/timing APIs are optional; allocation and image-dimension assumptions need explicit bounds
9. **RustChunk relevance:** animated textures matter to normal gameplay; its CPU-first/fallback and changed-only update patterns are useful
10. **Decision:** Primary Rewrite required; Qualifiers Reference, Version-specific, Optional-future; rebuild data model and semantics, keep CPU baseline
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; Polytone expressions do not imply Vanilla 1.20.1 support; sprite metadata/frame timing/mipmap rules must be reconstructed
12. **Follow-up checks:** derive 1.20.1 animation metadata, bound image/frame allocations and arithmetic, test adapter storage limits and compare CPU/GPU output
13. **RustChunk implementation mapping:** texture animation subsystem and renderer upload queue
14. **Evidence required before adoption:** 1.20.1 fixtures, deterministic CPU reference, texel parity, malformed-size tests, allocation limits and A22 profiling
15. **Completion state:** COMPLETE_STATIC

## 0403 — `crates/horizon-client-render/src/gfx/animate.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8998a1aa1c69ad4ad428969f9b330ce2e9d17676`
3. **Size:** 2,023 bytes
4. **Coverage:** lines 1–48; complete read through EOF
5. **Purpose:** compute kernel blends animation frames into an RGBA8 texture-array mip
6. **Dependencies / cross-references:** Job ABI in animate.rs; two storage buffers, storage texture and 8×8 workgroups
7. **Implementation / logic:** each invocation addresses one output texel, bounds-checks x/y, chooses source-chain addressing and blends byte channels using integer thousandths
8. **Findings:** z dispatch indexes CPU job entries; Rust/WGSL struct layout and texture offsets must match; dimensions and buffer lengths are assumed valid
9. **RustChunk relevance:** candidate optimization only after CPU texture animation works
10. **Decision:** Primary Rewrite required; Qualifiers Reference, Version-specific; retain only the compute/CPU parity design
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; shader and mip assumptions are tied to Starling's sprite representation
12. **Follow-up checks:** verify 1.20.1 frame layout, Job byte offsets, array-layer bounds, dispatch counts and storage-texture support
13. **RustChunk implementation mapping:** optional WGSL animation kernel behind CPU path
14. **Evidence required before adoption:** shader validation, 1.20.1 CPU/GPU texel parity, malformed-bound tests and device capability checks
15. **Completion state:** COMPLETE_STATIC

## 0404 — `crates/horizon-client-render/src/gfx/arena/source_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ca64dcf0f78bbcd7aa52542aef51f706ff088b5d`
3. **Size:** 4,917 bytes
4. **Coverage:** lines 1–146; complete read through EOF
5. **Purpose:** ignored offscreen GPU regression test for terrain arena sidecar lifetime, grow/move/recycle and refusal
6. **Dependencies / cross-references:** Arena, TerrainSource, TerrainVertex, Uploads, pack_post block ID helper, wgpu readback
7. **Implementation / logic:** allocates/copies/recycles geometry and sidecar metadata, reads back bytes, then limits storage binding to show metadata can be refused without losing vertices
8. **Findings:** test is explicitly ignored and needs an adapter; it tests an invariant rather than implementing production behavior
9. **RustChunk relevance:** useful future test pattern for arena sidecar ownership and optional metadata degradation
10. **Decision:** Primary Adaptable; Qualifiers Test-only, Reference; preserve the invariant, not Starling structs or limits
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; terrain vertex and sidecar schema for 1.20.1 is not yet defined
12. **Follow-up checks:** decide required metadata, in-flight GPU lifetime rules and reuse behavior under low limits
13. **RustChunk implementation mapping:** future GPU arena tests and metadata lifecycle checks
14. **Evidence required before adoption:** host tests, GPU readback tests on target backends and proof reuse waits for submitted commands
15. **Completion state:** COMPLETE_STATIC

## 0405 — `crates/horizon-client-render/src/gfx/block_entity_positions.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `411fd52218597aa9291b7ebc0dfe09738b2f1fd9`
3. **Size:** 3,324 bytes
4. **Coverage:** lines 1–78; complete read through EOF
5. **Purpose:** tracks block-entity membership and section revisions during mesh replacement and entity movement
6. **Dependencies / cross-references:** Renderer, SectionKey, block-entity/light maps, occlusion, LOD retirement, shrink/fade state
7. **Implementation / logic:** replaces mesh membership, advances membership revisions on list changes, retains tombstones for previously occupied sections and immediately invalidates moving entity positions before async remesh
8. **Findings:** separates membership from section/content revision so light-only changes can invalidate caches; section keys, revision wrap and async stale results need tests
9. **RustChunk relevance:** useful pattern to prevent stale entity payloads in asynchronously rebuilt section meshes
10. **Decision:** Primary Adaptable; Qualifiers Reference, Version-specific; preserve revision/tombstone concepts, rebuild coordinate model
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; 1.20.1 block-entity payloads and section-coordinate semantics need independent mapping
12. **Follow-up checks:** test negative coordinates, vertical boundaries, tombstone unload, stale remesh order and revision overflow
13. **RustChunk implementation mapping:** section mesh cache, block entity renderer and async invalidation
14. **Evidence required before adoption:** deterministic add/remove/move/light-only tests plus unload races and stale worker completion tests
15. **Completion state:** COMPLETE_STATIC

## 0406 — `crates/horizon-client-render/src/gfx/block_light.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `cac568d3c973725e37a65d5788d32843a3d842e8`
3. **Size:** 8,384 bytes
4. **Coverage:** lines 1–224; complete read through EOF
5. **Purpose:** creates a 64³ 3D colour-tint grid from pack-defined emissive sources on section meshes
6. **Dependencies / cross-references:** SectionKey, mesh light list, custom LightTable, wgpu 3D RGBA8 texture and uniform grid
7. **Implementation / logic:** camera-aligned grid rebuilds on origin/source revision; gathers sections with reach margin, caps at 2,048 nearest lights and computes distance-weighted RGB/alpha
8. **Findings:** this only tints existing block-light brightness and is not the Minecraft light engine; custom `[[lights]]` is an optional pack schema and source cap truncates
9. **RustChunk relevance:** not needed for vanilla illumination or initial gameplay
10. **Decision:** Primary Unnecessary; Qualifiers Optional-future, Version-specific; defer pack-specific coloured lighting
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; no 1.20.1 light-table contract is established
12. **Follow-up checks:** revisit after core light engine only; then test 3D texture limits, source truncation bias, memory, upload cost and extreme coordinates
13. **RustChunk implementation mapping:** optional coloured-light extension separate from block light engine
14. **Evidence required before adoption:** explicit feature approval, 1.20.1 pack spec, memory/performance budget and GPU image validation
15. **Completion state:** COMPLETE_STATIC

## 0407 — `crates/horizon-client-render/src/gfx/capture.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c857236bb11b4f39eafd0c433dd42dc1869c11bb`
3. **Size:** 20,985 bytes
4. **Coverage:** chunks 1–400, 401–586; complete read through EOF
5. **Purpose:** captures resident section/far-tile meshes and frame settings for offline render replay
6. **Dependencies / cross-references:** SectionMesh, Frame, Renderer, serde_json, binary vertex streams, celestial vertices and scene_replay
7. **Implementation / logic:** copies meshes while capture is enabled, writes JSON records plus binary streams, stores camera/environment inputs and reconstructs a deliberately reduced replay frame
8. **Findings:** replay omits entities, particles, weather, hand, outline and HUD; serialized counts/byte lengths need strict validation and bounded allocations before untrusted files are parsed
9. **RustChunk relevance:** valuable later debugging/reproducibility tool, not a gameplay dependency
10. **Decision:** Primary Adaptable; Qualifiers Optional-future, Test-only, Reference; defer until renderer stable
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; vertex layout, frame fields and resource paths reflect current Starling implementation
12. **Follow-up checks:** cap JSON counts and binary bytes, detect truncation/trailing bytes, version capture schema and constrain paths
13. **RustChunk implementation mapping:** future diagnostic capture/replay harness
14. **Evidence required before adoption:** bounded parser and corrupt-file tests, round-trip fixtures and reproducibility against a 1.20.1 frame
15. **Completion state:** COMPLETE_STATIC

## 0408 — `crates/horizon-client-render/src/gfx/census.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a83060332c4e2d452b7267fead735bab847cf47b`
3. **Size:** 6,700 bytes
4. **Coverage:** lines 1–156; complete read through EOF
5. **Purpose:** reports section/LOD residency, vertex and large GPU resource estimates plus CPU bookkeeping
6. **Dependencies / cross-references:** Renderer, arenas, indices, sprite/PBR textures, flat draws, visibility buffer and optional backend allocator report
7. **Implementation / logic:** aggregates map values/capacities and texture/buffer sizes; exposes named GPU totals and optional allocator labels
8. **Findings:** figures are estimates and backend-dependent; some backends return no allocator report, and used bytes differ from reserved/in-flight memory
9. **RustChunk relevance:** useful once Android memory pressure needs measurement; diagnostics should guide optimizations
10. **Decision:** Primary Adaptable; Qualifiers Reference, Optional-future; rebuild inventory using RustChunk ownership
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; depends on future wgpu version and Android backend telemetry
12. **Follow-up checks:** define allocated/resident/used semantics and reconcile temporary/in-flight/upload resources
13. **RustChunk implementation mapping:** renderer memory census and soak telemetry
14. **Evidence required before adoption:** known-allocation tests, backend reconciliation and long-world soak measurement on A22
15. **Completion state:** COMPLETE_STATIC

## 0409 — `crates/horizon-client-render/src/gfx/core_lines.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5ff4682f44693a6b3729e4a2b9276b0c11f6f11a`
3. **Size:** 21,819 bytes
4. **Coverage:** chunks 1–400, 401–489; complete read through EOF
5. **Purpose:** creates resource-pack `core/rendertype_lines` shader pipeline for block outlines with native fallback
6. **Dependencies / cross-references:** CoreProgram, Glue, Naga, fixed std140 blocks, pack_lines, view/projection/fog uniforms and wgpu pipeline
7. **Implementation / logic:** maps line attributes, binds four uniform blocks, creates normal/secondary outline pipelines and catches validation/internal errors
8. **Findings:** fixed block sizes/offsets, reversed-depth and shader input ABI are version-specific; error-scope fallback is a useful safety pattern
9. **RustChunk relevance:** custom GLSL outline replacement is optional and not needed for default block outline
10. **Decision:** Primary Unnecessary; Qualifiers Optional-future, Version-specific; keep base outline native
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; Vanilla 1.20.1 shader ABI/depth convention must be sourced independently
12. **Follow-up checks:** derive target ABI and validate alignment/limits only if pack support is approved
13. **RustChunk implementation mapping:** future shader-pack compatibility module
14. **Evidence required before adoption:** shader translator tests, malformed uniform rejection, image parity and license/pack policy review
15. **Completion state:** COMPLETE_STATIC

## 0410 — `crates/horizon-client-render/src/gfx/core_sky.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9a02f62f06a0f8094ddc4254b17c54d4f051cfd1`
3. **Size:** 17,869 bytes
4. **Coverage:** chunks 1–400, 401–437; complete read through EOF
5. **Purpose:** optionally replaces overworld sky-disc and star GLSL programs
6. **Dependencies / cross-references:** CoreProgram, Glue, Naga, stars triangle generator, prepared resources and fixed uniform blocks
7. **Implementation / logic:** builds sky fan and per-program pipelines; sky uses always-pass depth/no write, stars use overlay blending; failures leave native drawing available
8. **Findings:** hard-coded geometry, uniform ABI, depth and blend semantics are Starling 26.3-era; tests include resource/GPU dependencies
9. **RustChunk relevance:** base sky/stars should remain native; shader replacement is optional compatibility
10. **Decision:** Primary Unnecessary; Qualifiers Optional-future, Version-specific; not needed for first vanilla renderer
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; no 1.20.1 sky shader compatibility is proven
12. **Follow-up checks:** verify vanilla sky/star geometry and order first; defer pack shader work
13. **RustChunk implementation mapping:** later isolated shader-pack layer
14. **Evidence required before adoption:** target-version resource screenshots, ABI tests, device render tests and fallback checks
15. **Completion state:** COMPLETE_STATIC

## 0411 — `crates/horizon-client-render/src/gfx/core_text.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `010566824cce842ce9a1ae7439bf59e022771f2d`
3. **Size:** 11,521 bytes
4. **Coverage:** lines 1–315; complete read through EOF
5. **Purpose:** binds custom resource-pack text shaders for world text, polygon-offset and see-through
6. **Dependencies / cross-references:** CoreProgram, entity vertex layout, atlas/lightmap textures, fixed uniforms and core_lines::uniforms
7. **Implementation / logic:** maps entity attributes, swaps packed sky/block bytes into UV2 order, binds atlas/lightmap, constructs depth-mode pipelines and falls back to entity group
8. **Findings:** bindings, block ABI, vertex layout and light ordering are version-specific; base text should not depend on custom shader translation
9. **RustChunk relevance:** world text eventually matters but custom shader override does not
10. **Decision:** Primary Unnecessary; Qualifiers Optional-future, Version-specific; keep native vanilla text path
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; 1.20.1 font/display modes and light channel layout remain unverified
12. **Follow-up checks:** map 1.20.1 text types and verify light order before optional override
13. **RustChunk implementation mapping:** future resource-pack text adapter
14. **Evidence required before adoption:** 1.20.1 shader fixtures, vertex ABI and pixel tests for light/depth/fallback
15. **Completion state:** COMPLETE_STATIC

## 0412 — `crates/horizon-client-render/src/gfx/core_text/tests/mod.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `68923fc3b8cb1cf5afae1fb1a8e07b07529a1482`
3. **Size:** 7,826 bytes
4. **Coverage:** lines 1–203; complete read through EOF
5. **Purpose:** tests custom world-text light-byte ordering and construction of polygon-offset/see-through pipelines
6. **Dependencies / cross-references:** CoreText, shader Glue constants, offscreen wgpu, prepared vanilla resources and GPU lock
7. **Implementation / logic:** renders a synthetic quad to read UV2 output; ignored resource-backed test translates shaders and creates both pipeline variants
8. **Findings:** GPU adapter required for pixel test; resource test is explicitly ignored; fixtures are not 1.20.1 evidence
9. **RustChunk relevance:** useful test scenarios if custom pack text becomes supported
10. **Decision:** Primary Adaptable; Qualifiers Test-only, Reference, Version-specific; rebuild fixtures only after target mapping
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; depends on current Starling text ABI and resource version
12. **Follow-up checks:** rebuild fixtures from 1.20.1 assets and document skip behavior
13. **RustChunk implementation mapping:** future renderer shader integration tests
14. **Evidence required before adoption:** passing 1.20.1 CPU translation and GPU pixel tests on supported backends
15. **Completion state:** COMPLETE_STATIC

## 0413 — `crates/horizon-client-render/src/gfx/crumbling_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e31ceeb3708abba2c739d3303d75b95b567eb16c`
3. **Size:** 7,570 bytes
4. **Coverage:** lines 1–192; complete read through EOF
5. **Purpose:** ignored GPU regression test for crack-overlay atlas texel alignment during breaking stages
6. **Dependencies / cross-references:** breaking::stage_light, entity.wgsl helper snippet, synthetic 4096×64 atlas and compute readback
7. **Implementation / logic:** probes texel boundaries, neighbours, negative/wrapped UVs and multiple sprite origins; asserts corrected sampling matches expected local texels while old addressing differs
8. **Findings:** explicitly ignored and adapter-dependent; fixture verifies one addressing correction, not all assets or game behavior
9. **RustChunk relevance:** test pattern may help ensure crack-stage overlays remain aligned
10. **Decision:** Primary Adaptable; Qualifiers Test-only, Reference, Version-specific; port property, not shader or atlas constants
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; breaking-stage atlas coordinates are specific to target assets
12. **Follow-up checks:** rebuild expected samples with 1.20.1 sprite stages and test GPU backend variance
13. **RustChunk implementation mapping:** block-breaking overlay UV tests
14. **Evidence required before adoption:** 1.20.1 resource-backed fixtures and executable CPU/GPU sampling checks
15. **Completion state:** COMPLETE_STATIC

## 0414 — `crates/horizon-client-render/src/gfx/cull.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ccc6b6185c223960ab446e0e29ed47ed8f8dcda5`
3. **Size:** 5,700 bytes
4. **Coverage:** lines 1–141; complete read through EOF
5. **Purpose:** GPU occlusion test shader activates phase-two solid draws when a section/tile box passes the depth test
6. **Dependencies / cross-references:** paired gfx/cull.rs, terrain Globals, result stamps, phase-two draw array, camera-relative origins and depth texture
7. **Implementation / logic:** projects bounding-box corners, treats near/large boxes conservatively as visible, rasterizes box triangles, performs reversed-depth comparison and stamps/reactivates associated instances
8. **Findings:** CPU/GPU storage layout and atomic draw ranges must match; packed corner lookup works around a documented Adreno compiler linker failure
9. **RustChunk relevance:** optional optimization after correct CPU frustum/culling path is stable
10. **Decision:** Primary Adaptable; Qualifiers Reference, Version-specific; preserve conservative semantics only after proof
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; target 1.20.1 bounds/depth conventions and Android compiler behavior unverified
12. **Follow-up checks:** inspect paired Rust layout, stamps, indices, bounds and false-negative cases
13. **RustChunk implementation mapping:** future GPU occlusion stage behind CPU fallback
14. **Evidence required before adoption:** shader validation, CPU/GPU equivalence, conservative visibility tests and A22 profiling
15. **Completion state:** COMPLETE_STATIC

## 0415 — `crates/horizon-client-render/src/gfx/custom_sky.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f07f6c23ad8032211cbc17cce1ec38ac4bce882e`
3. **Size:** 36,268 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–889; complete read through EOF
5. **Purpose:** renders optional custom skybox layers from six-face 3×2 textures, nine blend modes and HDR-aware composition
6. **Dependencies / cross-references:** custom_sky SkyLayers/Draw/Blend, custom_sky.wgsl, HDR helpers, linear blending, dynamic uniforms and sky pass
7. **Implementation / logic:** builds cube faces and blend pipelines, 256-byte dynamic uniform slots, one bind group per image, caps a frame at 32 draws and substitutes transparent 1×1 for oversized textures
8. **Findings:** tests document face/blend/HDR behavior; pixel-byte validation is delegated upstream SkyLayers; feature is OptiFine-style not vanilla
9. **RustChunk relevance:** not needed for first Vanilla sky/world draw
10. **Decision:** Primary Unnecessary; Qualifiers Optional-future, Version-specific; defer pack-only visuals
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; no equivalence to Vanilla 1.20.1 or its pack format established
12. **Follow-up checks:** if revisited validate decoded image length, total texture budget, draw cap, face mapping and HDR formats
13. **RustChunk implementation mapping:** separate future custom-sky pack extension
14. **Evidence required before adoption:** explicit approval, format/license review, hostile texture tests and pixel-exact blend/HDR checks
15. **Completion state:** COMPLETE_STATIC

## 0416 — `crates/horizon-client-render/src/gfx/custom_sky.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b6b291a13e97d35b1189d2c2c8792ac2420228f4`
3. **Size:** 3,401 bytes
4. **Coverage:** lines 1–83; complete read through EOF
5. **Purpose:** fragment/vertex WGSL for sampling custom skybox cells and implementing pack blend modes
6. **Dependencies / cross-references:** Uniform ABI from custom_sky.rs, HDR helper, texture/sampler and frame-linear specialization constants
7. **Implementation / logic:** clamps UV half-texel within 3×2 atlas cell, computes brightness coverage, handles multiply/overlay/replace/alpha and premultiplied additive modes
8. **Findings:** layout/color-space/alpha depend on paired Rust pipeline; not a generic sky shader
9. **RustChunk relevance:** optional effect, not baseline renderer
10. **Decision:** Primary Unnecessary; Qualifiers Optional-future, Version-specific; omit from initial game path
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; requires an approved 1.20.1 resource-pack extension and color-space parity
12. **Follow-up checks:** only revisit with CPU reference equations and non-HDR/HDR image fixtures
13. **RustChunk implementation mapping:** future isolated custom-sky shader
14. **Evidence required before adoption:** WGSL validation, paired ABI tests, alpha/HDR GPU pixel comparison
15. **Completion state:** COMPLETE_STATIC

## 0417 — `crates/horizon-client-render/src/gfx/displace.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0104100c3d2950957b86baf8125deddf0b84ecbd`
3. **Size:** 27,931 bytes
4. **Coverage:** chunks 1–400, 401–711; complete read through EOF
5. **Purpose:** selects near solid quads with varying LabPBR height and redraws them as smooth or stepped displaced grids
6. **Dependencies / cross-references:** TerrainVertex arena, native_material shader snippets, LabPBR texture array, compute PICK, indirect draws and optional shadow list
7. **Implementation / logic:** copies at most 65,536 quads from at most 64 sections, compute-filters opaque relief by range/view/facing, atomically appends bounded picks and generates tessellated grids pinned at face edges
8. **Findings:** hard capacity limits, injected shader functions and 24-byte vertex packing are strict contracts; custom LabPBR feature has substantial memory/GPU cost
9. **RustChunk relevance:** shader-pack effect; not needed for normal vanilla terrain
10. **Decision:** Primary Unnecessary; Qualifiers Optional-future, Version-specific; defer material displacement
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; no 1.20.1 core terrain or pack mapping is proven
12. **Follow-up checks:** if revisited validate cell/distance inputs, section/quads caps, indirect/storage limits, shadow agreement and mobile cost
13. **RustChunk implementation mapping:** later isolated shader-pack material module
14. **Evidence required before adoption:** approved feature scope, target pack spec, shader validation, geometry tests and Android profiling
15. **Completion state:** COMPLETE_STATIC

## 0418 — `crates/horizon-client-render/src/gfx/dx12_compiler.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `65c61d1daf34b6110a202867741039e0fab98a3b`
3. **Size:** 5,249 bytes
4. **Coverage:** lines 1–132; complete read through EOF
5. **Purpose:** selects DXC versus FXC for DirectX 12 adapters
6. **Dependencies / cross-references:** wgpu DX12 compiler option, AdapterInfo, executable-relative dxcompiler.dll and WGPU_DX12_COMPILER override
7. **Implementation / logic:** chooses DXC for integrated DX12 GPUs unless forced; validates reopened adapter identity and retains FXC if DLL path/load or adapter comparison fails
8. **Findings:** Windows-only; performance claims are laptop measurements; no Android backend behavior
9. **RustChunk relevance:** none for Android Vulkan/OpenGL scope
10. **Decision:** Primary Unnecessary; Qualifiers Reference, Version-specific; exclude from Android dependency graph
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; outside Android target and unrelated to Java 1.20.1 game behavior
12. **Follow-up checks:** no follow-up in current milestone; revisit only if desktop target added
13. **RustChunk implementation mapping:** none in Android renderer
14. **Evidence required before adoption:** separate desktop approval, DLL/license validation and compiler/device benchmarks
15. **Completion state:** COMPLETE_STATIC

## 0419 — `crates/horizon-client-render/src/gfx/emissive_lookup.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a6e6678c725746f9250cf6577b1879bedea49e07`
3. **Size:** 2,118 bytes
4. **Coverage:** lines 1–63; complete read through EOF
5. **Purpose:** stores emissive sprite overlay lookup in a 256×128 R32Uint texture for GLES
6. **Dependencies / cross-references:** native_emissive::MAX, 15-bit sprite indices and terrain shader lookup
7. **Implementation / logic:** caps pair count, skips identical updates, initializes missing entries to MAX, reverses writes so first duplicate wins, ignores out-of-range base indices safely
8. **Findings:** format/dimensions and packed 15-bit addressing are consumer assumptions; workaround exists for GLES compiler pressure
9. **RustChunk relevance:** might help only if GLES is chosen and shader uniform lookup is measured as a bottleneck
10. **Decision:** Primary Adaptable; Qualifiers Reference, Version-specific; re-evaluate exact backend and address space
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; 1.20.1 emissive sprite IDs and chosen Android backend remain unresolved
12. **Follow-up checks:** verify R32Uint support, lookup indexing, duplicate policy and update bandwidth
13. **RustChunk implementation mapping:** optional emissive sprite lookup table
14. **Evidence required before adoption:** 1.20.1 fixtures, GLES/Vulkan capability checks and CPU/texture lookup equivalence
15. **Completion state:** COMPLETE_STATIC

## 0420 — `crates/horizon-client-render/src/gfx/end_sky.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d74e053df3cd380a2676a747e3bd4866aa225c4c`
3. **Size:** 2,996 bytes
4. **Coverage:** lines 1–86; complete read through EOF
5. **Purpose:** builds and retains six tiled End-sky faces in an immutable vertex buffer keyed by atlas UVs
6. **Dependencies / cross-references:** mesher Vertex, atlas sprite UV, celestial pipeline and quad indices
7. **Implementation / logic:** generates 16×16 quads per face, fixed tint/layer, reuses the buffer while UVs stay identical and releases it when sprite absent
8. **Findings:** geometry/tint/orientation are hard-coded; renderer replacement handles atlas/device recreation
9. **RustChunk relevance:** static geometry cache concept could help after target End sky is correct
10. **Decision:** Primary Adaptable; Qualifiers Reference, Version-specific; rebuild exact target geometry
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; Vanilla 1.20.1 End-sky UV/tiling/tint must be sourced
12. **Follow-up checks:** check face order, atlas bleed, UV changes and device/resource reload
13. **RustChunk implementation mapping:** optional static celestial geometry cache
14. **Evidence required before adoption:** 1.20.1 resource-backed geometry fixture, image comparison and lifecycle tests
15. **Completion state:** COMPLETE_STATIC

## 0421 — `crates/horizon-client-render/src/gfx/end_sky/tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `65acbf515649d21665b6c56410c56e76d20a2271`
3. **Size:** 13,401 bytes
4. **Coverage:** lines 1–332; complete read through EOF
5. **Purpose:** tests End-sky geometry snapshots, static buffer residency and combined-vs-resident pixel equivalence
6. **Dependencies / cross-references:** EndSky, Vertex, Renderer, SHA snapshots, offscreen wgpu and atlas fixtures
7. **Implementation / logic:** hashes quantized geometry; checks 600 unchanged-UV prepares reuse one buffer; compares framebuffer output over yaw/pitch and flash intensities
8. **Findings:** GPU tests can skip on missing adapter; snapshots refer to earlier source revision and require new provenance
9. **RustChunk relevance:** strong test pattern for avoiding repeated geometry uploads and preserving draw pixels
10. **Decision:** Primary Adaptable; Qualifiers Test-only, Reference, Version-specific; retain invariants but regenerate fixtures
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; all geometry hashes and rendering assumptions require 1.20.1 source/assets
12. **Follow-up checks:** regenerate golden fixtures and test resource/device reload; distinguish skipped GPU tests from pass
13. **RustChunk implementation mapping:** End dimension and renderer cache tests
14. **Evidence required before adoption:** source-provenanced fixtures, passing CPU checks and GPU image readback on Android/control backend
15. **Completion state:** COMPLETE_STATIC

## 0422 — `crates/horizon-client-render/src/gfx/entity_batch.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `adeced226f3def3b39055dbc3577f8353f2c983e`
3. **Size:** 29,344 bytes
4. **Coverage:** chunks 1–400, 401–739; complete read through EOF
5. **Purpose:** groups entity quads by material, reuses scratch, sorts selected translucent layers and assembles render-order streams
6. **Dependencies / cross-references:** Vertex layer bits, render-type overlays, OIT flags, fluid/world text/additive/hand tails and draw stages
7. **Implementation / logic:** maps overlays to 16 buckets, records contiguous runs, optionally moves tagged OIT additive quads, sorts fluid/text far-to-near and preserves vector capacities
8. **Findings:** overlay IDs, first-vertex-per-quad and low-16-bit material contract are Starling 26.3-specific; ignored microbench is not executed here
9. **RustChunk relevance:** batching/scratch reuse are useful but start with a smaller 1.20.1-correct draw-layer inventory
10. **Decision:** Primary Rewrite required; Qualifiers Reference, Version-specific; rebuild material table and semantics from target sources
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; all render types, fluids, entity text and OIT behavior must be mapped for 1.20.1
12. **Follow-up checks:** derive official stage table, validate complete-quad assumptions, sort key/stability and CPU cost
13. **RustChunk implementation mapping:** future entity render queue/batcher
14. **Evidence required before adoption:** 1.20.1 render-type inventory, pixel order tests, randomized property tests and A22 timing
15. **Completion state:** COMPLETE_STATIC

## 0423 — `crates/horizon-client-render/src/gfx/entity_outline.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d7d8d805a47248e51d897aff17bde9cbd4bb7518`
3. **Size:** 13,313 bytes
4. **Coverage:** lines 1–343; complete read through EOF
5. **Purpose:** draws glowing-entity silhouettes to an offscreen target, applies Sobel/blur and alpha-blits onto frame
6. **Dependencies / cross-references:** entity shader silhouette entry, entity_outline.wgsl, two textures, samplers, entity/index buffers and pass timer
7. **Implementation / logic:** grows silhouette vertex buffer, releases targets when no glow exists, resizes on frame changes and runs silhouette + Sobel + horizontal/vertical blur + blit
8. **Findings:** no-depth silhouette makes glow visible through walls; RGBA8 targets scale with window and allocation failure isn't handled in this layer
9. **RustChunk relevance:** optional polish after entities and basic renderer work
10. **Decision:** Primary Adaptable; Qualifiers Reference, Optional-future, Version-specific; defer until glow is required
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; 1.20.1 team-color and glow post-chain behavior not verified
12. **Follow-up checks:** check resize/minimize, memory release, radius, texture limits and wall-visibility semantics
13. **RustChunk implementation mapping:** optional entity-outline pass
14. **Evidence required before adoption:** 1.20.1 render-type mapping, pixel fixtures, resize tests and Android profiling
15. **Completion state:** COMPLETE_STATIC

## 0424 — `crates/horizon-client-render/src/gfx/entity_outline.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `bd723f11eed7a844cceb6a1939929b1c6f61d9ff`
3. **Size:** 2,427 bytes
4. **Coverage:** lines 1–60; complete read through EOF
5. **Purpose:** WGSL screen passes extract silhouette edges, blur in two directions and blit
6. **Dependencies / cross-references:** Rust EntityOutline pass order, source texture and sampler bindings
7. **Implementation / logic:** uses center/four-neighbour alpha deltas for edge alpha, weighted color taps, fixed bilinear blur offsets and final texture sample
8. **Findings:** alpha/channel semantics and vertical texture orientation are coupled to Rust blend state; blur radius is fixed
9. **RustChunk relevance:** optional effect only
10. **Decision:** Primary Adaptable; Qualifiers Reference, Optional-future, Version-specific; reproduce from target post-chain
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; needs target outline shader and texture convention
12. **Follow-up checks:** verify alpha/color math, texel orientation, edge radius and output blend mask
13. **RustChunk implementation mapping:** optional entity-outline shader
14. **Evidence required before adoption:** WGSL validation, CPU filter reference and GPU pixel parity against 1.20.1 captures
15. **Completion state:** COMPLETE_STATIC

## 0425 — `crates/horizon-client-render/src/gfx/entity_pixel_test.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `7edaf55aa6d9d7e213c68676f0d388fac7c63723`
3. **Size:** 38,285 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1104; complete read through EOF
5. **Purpose:** offscreen software-Vulkan pixel harness for CPU/instanced entities, HDR, shader-pack ownership and HUD batches
6. **Dependencies / cross-references:** lavapipe/llvmpipe Vulkan adapter, entity/prepared models, pack_post, generated probe ZIP, HUD renderer and mapped readback
7. **Implementation / logic:** creates deterministic 64×64 fixtures, uploads synthetic atlas/lightmap, draws CPU or instanced models, optionally runs HDR and creates a probe resource pack to read pixel output
8. **Findings:** requires CPU Vulkan adapter; some HDR/instance tests are ignored; test spans verify ownership in the probe pack, not general pack compatibility; readback/pitch assumptions need preserving
9. **RustChunk relevance:** pixel-oracle methodology is valuable, but only the helpers needed by RustChunk should be ported
10. **Decision:** Primary Adaptable; Qualifiers Test-only, Reference, Version-specific; replace fixture and shader-pack APIs
11. **Target-version implications:** BLOCKED until 1.20.1 evidence; current entity/HDR/pack data is Starling-specific and not a 1.20.1 compatibility claim
12. **Follow-up checks:** check CI software Vulkan setup, visible skips, readback alignment, and port only 1.20.1-required cases
13. **RustChunk implementation mapping:** future graphics regression harness for entity/HUD and CPU/GPU parity
14. **Evidence required before adoption:** deterministic target fixtures, documented software adapter, expected images and actual Android GPU tests
15. **Completion state:** COMPLETE_STATIC

## 0426 — `crates/horizon-client-render/src/gfx/entity_skin.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b3d359c5a47e8b37066b9c4910a5317bbfa06c9a`
3. **Size:** 30,580 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–EOF; complete read through EOF
5. **Purpose:** GPU entity skinning with CPU expansion fallback
6. **Dependencies / cross-references:** entity_skin.wgsl; model/part/job word arrays; wgpu compute/storage buffers
7. **Implementation / logic:** uploads model geometry once, registers per-frame jobs, grows output buffer geometrically; uses compute only when enabled/supported and falls back to CPU `expand()` after disable/error
8. **Findings:** strict Rust/WGSL word ABI; CPU/GPU byte-parity test exists; subset of model types only; tests not run
9. **RustChunk relevance:** retain CPU baseline and optional acceleration architecture
10. **Decision:** Adaptable; Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; entity model inventory/transforms must be reconstructed from Vanilla 1.20.1; A22 support unknown
12. **Follow-up checks:** validate ABI, bounds, float parity, buffer growth and GPU loss
13. **RustChunk implementation mapping:** future optional entity animation/skinning
14. **Evidence required before adoption:** 1.20.1 fixtures, CPU oracle, GPU parity and A22 profiling
15. **Completion state:** COMPLETE_STATIC

## 0427 — `crates/horizon-client-render/src/gfx/entity_skin.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `3fc7b99468840b0508604cb622af2e4663e4b66e`
3. **Size:** 5,886 bytes
4. **Coverage:** lines 1–143; complete read through EOF
5. **Purpose:** compute shader expands skin jobs into transformed entity vertices
6. **Dependencies / cross-references:** paired Rust ABI: 7-word model, 25-word part, 16-word job, 11-word output vertex
7. **Implementation / logic:** 64-thread workgroup applies part transform and UV/scroll/glint data; `keep` sequencing protects CPU float parity
8. **Findings:** strict offsets and float arithmetic; relies on valid indices and exact CPU pairing
9. **RustChunk relevance:** optional only after CPU entity rendering
10. **Decision:** Rewrite; Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; ABI and UV semantics are Starling-specific
12. **Follow-up checks:** check index bounds, transform order, FMA and backend parity
13. **RustChunk implementation mapping:** optional entity skin compute path
14. **Evidence required before adoption:** WGSL validation and CPU/GPU parity over 1.20.1 fixtures
15. **Completion state:** COMPLETE_STATIC

## 0428 — `crates/horizon-client-render/src/gfx/entity_source.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `72271a47ccd3c47ac0630ca52cf74cff7600a225`
3. **Size:** 2,152 bytes
4. **Coverage:** lines 1–53; complete read through EOF
5. **Purpose:** lowering for legacy Adreno/GLES shader compiler behavior
6. **Dependencies / cross-references:** entity WGSL; older Adreno 3xx compiler issue; source credits and MIT notice
7. **Implementation / logic:** replaces dynamic white-overlay lookup with explicit conditional selections
8. **Findings:** vendor workaround only; derived-source notices/license must be preserved
9. **RustChunk relevance:** pattern for isolating driver workarounds
10. **Decision:** Adaptable; Reference, Version-specific, License-review-required
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; legacy driver evidence does not establish A22 behavior
12. **Follow-up checks:** preserve attribution; reproduce only after current compiler diagnostics
13. **RustChunk implementation mapping:** optional backend shader lowering
14. **Evidence required before adoption:** license review and actual device/backend compilation tests
15. **Completion state:** COMPLETE_STATIC

## 0429 — `crates/horizon-client-render/src/gfx/external.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `3f3deb67be25d792d6d341b29401f5373c141ecf`
3. **Size:** 7,712 bytes
4. **Coverage:** lines 1–151; complete read through EOF
5. **Purpose:** external shader-system hooks at renderer stages
6. **Dependencies / cross-references:** stage enum, renderer settings, shadow camera and culling policy
7. **Implementation / logic:** default no-op; custom implementation can request shadows/draw at selected fixed stages while renderer owns shared camera/cull context
8. **Findings:** private internal hook, not a stable mod ABI; external passes complicate frame/resource lifecycle
9. **RustChunk relevance:** outside Vanilla first milestone
10. **Decision:** Unnecessary; Optional-future, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; does not define Vanilla 1.20.1 rendering stages or public API
12. **Follow-up checks:** separate explicit extension ABI and isolate pack failures
13. **RustChunk implementation mapping:** future resource-pack boundary
14. **Evidence required before adoption:** approved scope, API versioning and hostile-pack/fallback tests
15. **Completion state:** COMPLETE_STATIC

## 0430 — `crates/horizon-client-render/src/gfx/flatten.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d722d7b9fc7bb4967047260b1a8d78c63003962f`
3. **Size:** 2,605 bytes
4. **Coverage:** lines 1–76; complete read through EOF
5. **Purpose:** flatten sorted solid draw ranges for phase-two GPU culling
6. **Dependencies / cross-references:** paired flat.rs/cull.rs and indirect draw buffers
7. **Implementation / logic:** compute copies ordered per-draw quad indices to contiguous GPU list
8. **Findings:** strict paired data layout and ordering assumptions
9. **RustChunk relevance:** possible optimization only after CPU culling works
10. **Decision:** Adaptable; Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; draw representation must derive from 1.20.1 renderer
12. **Follow-up checks:** validate index arithmetic, resets and parity
13. **RustChunk implementation mapping:** future optional GPU culling preprocessing
14. **Evidence required before adoption:** CPU/GPU draw-list equality and bounded index tests
15. **Completion state:** COMPLETE_STATIC

## 0431 — `crates/horizon-client-render/src/gfx/fluid.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `bf93d64e6d3d2fddff33ec4114df762ae660ff2f`
3. **Size:** 2,686 bytes
4. **Coverage:** lines 1–69; complete read through EOF
5. **Purpose:** fluid render pipeline and sampler configuration
6. **Dependencies / cross-references:** fluid WGSL, texture sampler, reversed depth and alpha blend state
7. **Implementation / logic:** nearest texel sampling with linear mip filtering; back-face cull, GreaterEqual reversed depth and depth writes
8. **Findings:** tied to current fluid mesh winding, sorting and depth semantics
9. **RustChunk relevance:** fluids are core gameplay eventually but need a target-specific rewrite
10. **Decision:** Rewrite; Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; 1.20.1 water/lava geometry and transparency rules not verified
12. **Follow-up checks:** inspect fluid meshes, blend order, filtering and depth behavior
13. **RustChunk implementation mapping:** base fluid renderer
14. **Evidence required before adoption:** 1.20.1 fixtures, overlap tests and target GPU image parity
15. **Completion state:** COMPLETE_STATIC

## 0432 — `crates/horizon-client-render/src/gfx/frame_gen.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e205068e7a3f3985bb3dc777fc9e30110dc3dbe0`
3. **Size:** 21,506 bytes
4. **Coverage:** chunks 1–400 and 401–EOF; complete read through EOF
5. **Purpose:** orchestrates FSR 3.1 frame generation and asynchronous presentation
6. **Dependencies / cross-references:** FSR interpolation/optical flow, separate present thread, surface generation, motion/depth history
7. **Implementation / logic:** queues generated frame pairs, bounded in-flight history, resets on surface changes and pauses/falls back to normal present when disabled/failing
8. **Findings:** default off; complex sync/memory/latency; third-party license obligations
9. **RustChunk relevance:** not required to get Minecraft running
10. **Decision:** Unnecessary; Optional-future, High-complexity, Third-party
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not Vanilla behavior and no target Android support proof
12. **Follow-up checks:** defer; review license, pacing, surface loss and memory only if approved
13. **RustChunk implementation mapping:** future optional presentation subsystem
14. **Evidence required before adoption:** license audit, device matrix, frame pacing and visual artifact tests
15. **Completion state:** COMPLETE_STATIC

## 0433 — `crates/horizon-client-render/src/gfx/frame_gen/interpolation.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2cf5d9de5593e8599af94542e39d0cfab6724672`
3. **Size:** 34,360 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–EOF; complete read through EOF
5. **Purpose:** FSR frame reconstruction orchestration
6. **Dependencies / cross-references:** interpolation.wgsl, depth/color/history, jitter, motion vectors and reactive masks
7. **Implementation / logic:** staged temporal reconstruction and blending with disocclusion handling and reset logic
8. **Findings:** algorithm assumes current camera/depth conventions; substantial GPU storage and passes
9. **RustChunk relevance:** no baseline value; defer entire FSR stack
10. **Decision:** Unnecessary; Optional-future, Third-party, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not a 1.20.1 game rule or required renderer behavior
12. **Follow-up checks:** only revisit after stable renderer and license audit; test ghosts/disocclusions
13. **RustChunk implementation mapping:** future isolated frame generation backend
14. **Evidence required before adoption:** motion, temporal history, artifacts, performance and license validation
15. **Completion state:** COMPLETE_STATIC

## 0434 — `crates/horizon-client-render/src/gfx/frame_gen/interpolation.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `6aa3cc60fbd79705583663a0e8c0ff12299b4211`
3. **Size:** 31,593 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–EOF; complete read through EOF
5. **Purpose:** WGSL compute stages for FSR interpolation
6. **Dependencies / cross-references:** paired interpolation.rs; depth/color/history textures, motion/jitter and reactive data
7. **Implementation / logic:** temporal reconstruction, YCoCg logic, disocclusion/reactive masks and generated-frame blend
8. **Findings:** strict paired ABI/dispatch bounds and heavy compute; third-party shader provenance
9. **RustChunk relevance:** not part of initial rendering
10. **Decision:** Unnecessary; Optional-future, Third-party, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not Vanilla 1.20.1 rendering semantics
12. **Follow-up checks:** license, WGSL validation, dispatch bounds and texture format audit if revisited
13. **RustChunk implementation mapping:** future FSR shader package
14. **Evidence required before adoption:** shader validation, motion fixtures and Android profiling
15. **Completion state:** COMPLETE_STATIC

## 0435 — `crates/horizon-client-render/src/gfx/frame_gen/motion.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `205c5d4c3e8126e843116b7746ec11cdf1d4a108`
3. **Size:** 12,029 bytes
4. **Coverage:** complete single fetch through EOF; complete read through EOF
5. **Purpose:** tracks entity/object motion history for frame generation
6. **Dependencies / cross-references:** entity identity/transform history and motion.wgsl
7. **Implementation / logic:** records previous/current object positions for temporal motion vectors
8. **Findings:** must synchronize spawn/despawn/teleport/dimension changes; history reuse can become stale
9. **RustChunk relevance:** only applicable if FSR stack adopted
10. **Decision:** Unnecessary; Optional-future, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; entity identifiers and transform lifecycle are source-specific
12. **Follow-up checks:** test ID reuse, teleport, unload and reset if ever implemented
13. **RustChunk implementation mapping:** future frame generation history
14. **Evidence required before adoption:** deterministic lifecycle and motion-vector tests
15. **Completion state:** COMPLETE_STATIC

## 0436 — `crates/horizon-client-render/src/gfx/frame_gen/motion.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `300ffc470021120285eed695b6dd514ac2a941dd`
3. **Size:** 2,434 bytes
4. **Coverage:** complete single fetch through EOF; complete read through EOF
5. **Purpose:** GPU object motion-vector generation
6. **Dependencies / cross-references:** paired motion.rs and entity history buffers
7. **Implementation / logic:** converts current/previous object state into interpolation motion data
8. **Findings:** coordinate space and struct ABI are strict paired assumptions
9. **RustChunk relevance:** no baseline use without frame generation
10. **Decision:** Unnecessary; Optional-future, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not a 1.20.1 compatibility artifact
12. **Follow-up checks:** validate clip-space, indexing and out-of-range handling if adopted
13. **RustChunk implementation mapping:** future frame-gen shader
14. **Evidence required before adoption:** shader validation and CPU reference tests
15. **Completion state:** COMPLETE_STATIC

## 0437 — `crates/horizon-client-render/src/gfx/frame_gen/optical_flow.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `dca53ce70f4759a6bce9d463a62bdf84595be903`
3. **Size:** 27,144 bytes
4. **Coverage:** chunks 1–400 and 401–EOF; complete read through EOF
5. **Purpose:** FSR optical-flow estimation
6. **Dependencies / cross-references:** AMD FidelityFX SDK 1.1.4 FSR 3.1, optical_flow.wgsl and Rg32Sint output
7. **Implementation / logic:** seven-level luminance pyramid, scene-cut detection, motion search/filter and output scaling
8. **Findings:** third-party MIT provenance; format/compute limits and GPU cost; tests require GPU and were not run
9. **RustChunk relevance:** advanced optional feature only
10. **Decision:** Unnecessary; Third-party, Optional-future, High-complexity
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; no Vanilla rule or A22 format support established
12. **Follow-up checks:** retain notices; validate storage format, cut resets and resource bounds if approved
13. **RustChunk implementation mapping:** future FSR optical-flow backend
14. **Evidence required before adoption:** license audit, shift/cut fixtures and actual target device tests
15. **Completion state:** COMPLETE_STATIC

## 0438 — `crates/horizon-client-render/src/gfx/frame_gen/optical_flow.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `34ecccc8af97954b70711168efe8353dd82fc5ec`
3. **Size:** 21,013 bytes
4. **Coverage:** chunks 1–400 and 401–EOF; complete read through EOF
5. **Purpose:** WGSL optical-flow search/filter kernels
6. **Dependencies / cross-references:** paired optical_flow.rs, luminance pyramid, signed vector buffers
7. **Implementation / logic:** SAD-like patch search, scene-cut clearing, neighbour vector filtering and scaling
8. **Findings:** search radius, pyramid sizes, workgroups and signed ranges are paired contracts
9. **RustChunk relevance:** skip for baseline renderer
10. **Decision:** Unnecessary; Third-party, Optional-future, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not Minecraft 1.20.1 rendering
12. **Follow-up checks:** check license, edge bounds, dispatch and vector limits only if feature chosen
13. **RustChunk implementation mapping:** future FSR optical-flow shader
14. **Evidence required before adoption:** WGSL validation, motion-shift/cut tests and device profiling
15. **Completion state:** COMPLETE_STATIC

## 0439 — `crates/horizon-client-render/src/gfx/frame_policy_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c031146411916009fc61356559eac6086b6aafe9`
3. **Size:** 5,163 bytes
4. **Coverage:** lines 1–137; complete read through EOF
5. **Purpose:** tests HDR frame-format and layered HUD capability policies
6. **Dependencies / cross-references:** wgpu downlevel flags, format usage/features and renderer fallback logic
7. **Implementation / logic:** table-driven 128 combinations check when layered output is enabled or rejected
8. **Findings:** test code only; no actual Android adapter feature report; not executed
9. **RustChunk relevance:** good approach for capability/fallback matrix tests
10. **Decision:** Adaptable; Test-only, Reference
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; API/version feature flags will differ in RustChunk
12. **Follow-up checks:** create chosen-backend capability matrix and fail closed when unsupported
13. **RustChunk implementation mapping:** renderer capability tests
14. **Evidence required before adoption:** table-driven policy tests and real adapter reports
15. **Completion state:** COMPLETE_STATIC

## 0440 — `crates/horizon-client-render/src/gfx/gpu_culling.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4572ccf3f76a933ce5b9b19c33bcb6961620f7a6`
3. **Size:** 156,596 bytes
4. **Coverage:** chunks 1–400 through 3201–3554, contiguous EOF; complete read through EOF
5. **Purpose:** GPU section culling, conservative frustum/reach tests and indirect draw compaction
6. **Dependencies / cross-references:** gpu_culling.wgsl, flat/cull, MULTI_DRAW_INDIRECT_COUNT, resident records, reach graph and async stats
7. **Implementation / logic:** integerized frustum math, apply/cull/scan/scatter, bounded growable buffers, deterministic draw order and CPU fallback for invalid/unsupported conditions
8. **Findings:** large coupled subsystem; exact ABI, cave generations and adapter feature requirements; many embedded GPU tests not executed
9. **RustChunk relevance:** architecture is informative; start with CPU culling and oracle
10. **Decision:** Adaptable; Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; section bounds/depth semantics and Android indirect-count support unverified
12. **Follow-up checks:** test false negatives, stale generations, overflow, record reuse and in-flight GPU lifetime
13. **RustChunk implementation mapping:** future optional GPU culling behind CPU path
14. **Evidence required before adoption:** 1.20.1 CPU oracle, randomized GPU parity, adapter matrix and A22 profiling
15. **Completion state:** COMPLETE_STATIC

## 0441 — `crates/horizon-client-render/src/gfx/gpu_culling.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `6f38a3663e001b6f858e3870268b51b2975f7b77`
3. **Size:** 20,796 bytes
4. **Coverage:** chunks 1–400 and 401–EOF; complete read through EOF
5. **Purpose:** GPU compute WGSL for frustum, reach/cave and ordered draw compaction
6. **Dependencies / cross-references:** paired Rust Params/Section/Update layout, result stamps, run lists and occlusion
7. **Implementation / logic:** applies updates, conservative bounds, face-run filtering and deterministic scan/scatter
8. **Findings:** word offsets, flags, integer scales, atomic ranges and capacities must exactly match Rust; not reusable standalone
9. **RustChunk relevance:** only after stable CPU visibility logic
10. **Decision:** Adaptable; Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; target depth and section conventions are not yet derived
12. **Follow-up checks:** verify ABI, scan totals, stamps, run indexes and CPU/GPU draw ordering
13. **RustChunk implementation mapping:** future optional GPU culling kernel
14. **Evidence required before adoption:** WGSL validation, fuzzed coordinates and exact CPU parity
15. **Completion state:** COMPLETE_STATIC

## 0442 — `crates/horizon-client-render/src/gfx/gpu_occlusion.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ea5a629653f0bf1b1b06a1b037d9fc2d57775486`
3. **Size:** 4,009 bytes
4. **Coverage:** lines 1–104; complete read through EOF
5. **Purpose:** phase-two GPU depth occlusion test for draw candidates
6. **Dependencies / cross-references:** paired count/scan/scatter buffers, depth target and visibility stamps
7. **Implementation / logic:** early-depth box fragment writes visible stamp, then compaction stages retain draws
8. **Findings:** requires specific early-depth and reversed-depth behavior; includes Adreno compiler workaround
9. **RustChunk relevance:** not required before frustum culling
10. **Decision:** Unnecessary; Optional-future, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; device shader compiler and depth semantics unknown
12. **Follow-up checks:** test false negatives and stale stamps after simpler culling is stable
13. **RustChunk implementation mapping:** optional GPU occlusion pass
14. **Evidence required before adoption:** device compiler, depth-edge and CPU/GPU visibility tests
15. **Completion state:** COMPLETE_STATIC

## 0443 — `crates/horizon-client-render/src/gfx/hdr.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e940fcb38d6f3b8272250314326c13f78689fd29`
3. **Size:** 97,652 bytes
4. **Coverage:** chunks 1–400 through 2001–2308, EOF; complete read through EOF
5. **Purpose:** HDR10/PQ or scRGB output, layered world/HUD, tone mapping and screenshots
6. **Dependencies / cross-references:** hdr.wgsl/hdr_light, hud_coverage, surface color spaces, multiple full-screen textures and capture
7. **Implementation / logic:** float/compatibility frame; world retention, hand/HUD coverage, tone curve, HDR capture and SDR screenshot; HDR starts disabled and checks offered output color spaces
8. **Findings:** high memory and pipeline complexity; shader packs may supply own light; display output/capture/calibration coupled; tests not run
9. **RustChunk relevance:** not needed to start a Vanilla game
10. **Decision:** Unnecessary; Optional-future, High-complexity
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not a game-version rule; Android HDR surface/format support unknown
12. **Follow-up checks:** defer; measure target memory, format support, resize/release and output recovery only if approved
13. **RustChunk implementation mapping:** future optional display output subsystem
14. **Evidence required before adoption:** explicit scope approval, adapter/surface matrix, pixel oracle and A22 HDR test
15. **Completion state:** COMPLETE_STATIC

## 0444 — `crates/horizon-client-render/src/gfx/hdr_dither_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `dbf09b699bcd6df60467dad5ed025cb691f7b753`
3. **Size:** 13,556 bytes
4. **Coverage:** lines 1–324; complete read through EOF
5. **Purpose:** GPU regression suite for HDR10 PQ dithering and banding
6. **Dependencies / cross-references:** HDR output/capture, PQ ST2084 calculations, 64x1024 slow ramp and GPU readback
7. **Implementation / logic:** compares dithered live output to undithered screenshot; measures run lengths, local means, near-black and peak precision
8. **Findings:** adapter-specific tolerances; some precision test explicitly skips CPU/software adapter; not executed
9. **RustChunk relevance:** useful general output-quantization test method if HDR later exists
10. **Decision:** Adaptable; Test-only, Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; depends on Starling HDR10 presentation path
12. **Follow-up checks:** port statistical ramp and deterministic screenshot checks only after HDR approval
13. **RustChunk implementation mapping:** future HDR output tests
14. **Evidence required before adoption:** GPU ramps across adapters and screenshot determinism
15. **Completion state:** COMPLETE_STATIC

## 0445 — `crates/horizon-client-render/src/gfx/hdr_icc.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5b4f3f5c00d0ffc6173b4df4717b9d2bea45412b`
3. **Size:** 8,003 bytes
4. **Coverage:** lines 1–210; complete read through EOF
5. **Purpose:** creates HDR screenshot cLLI metadata and ICC v2 matrix-shaper profile
6. **Dependencies / cross-references:** PNG cLLI, ST2084 PQ, BT.2020 primaries adapted to D50 and 4096 point TRC
7. **Implementation / logic:** scans 16-bit BE RGB for MaxCLL/MaxFALL and generates fixed-point XYZ/transfer tags with shared curve
8. **Findings:** trailing bytes not forming six-byte pixels are ignored; empty image protected; profile mainly helps clients ignoring PNG cICP
9. **RustChunk relevance:** not needed unless HDR screenshot export is approved
10. **Decision:** Unnecessary; Optional-future, Reference
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not part of game runtime or Vanilla rules
12. **Follow-up checks:** validate malformed input, size/overflow and independent ICC parser compatibility
13. **RustChunk implementation mapping:** future screenshot metadata encoder
14. **Evidence required before adoption:** PNG/ICC conformance, truncated input and profile consumer tests
15. **Completion state:** COMPLETE_STATIC

## 0446 — `crates/horizon-client-render/src/gfx/hdr_light_reference.txt`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `05f3525bebbb1b6943743744c3ccf4ba3b75852c`
3. **Size:** 3,091 bytes
4. **Coverage:** lines 1–64; complete read through EOF
5. **Purpose:** independent WGSL reference for Starling's HDR mark/tier math
6. **Dependencies / cross-references:** paired HDR shader, world alpha marks, tiers, peak and debug flags
7. **Implementation / logic:** computes per-mark gain, emissive tier and optional easing/clamp for parity tests
8. **Findings:** reference documents display-light policy, not Minecraft light engine; numeric marks are Starling choices
9. **RustChunk relevance:** reuse independent-oracle testing concept only
10. **Decision:** Unnecessary; Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not a source of 1.20.1 lighting semantics
12. **Follow-up checks:** derive a distinct target reference from verified 1.20.1 lightmap behavior
13. **RustChunk implementation mapping:** future rendering math test oracle
14. **Evidence required before adoption:** independent target source, expected values and pixel parity
15. **Completion state:** COMPLETE_STATIC

## 0447 — `crates/horizon-client-render/src/gfx/hdr_start.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ec6aea4b2c11a3713dc51a610a2a9d840ccf773a`
3. **Size:** 2,868 bytes
4. **Coverage:** lines 1–65; complete read through EOF
5. **Purpose:** records failed HDR startup per graphics driver to avoid repeated failed starts
6. **Dependencies / cross-references:** renderer surface/driver identity, settings and filesystem marker
7. **Implementation / logic:** writes marker on HDR activation; removes after first present, off or clean exit; later startup conservatively holds HDR back until retry
8. **Findings:** filesystem errors ignored; stale marker may conservatively block HDR until user retries
9. **RustChunk relevance:** reusable circuit-breaker pattern for optional subsystems
10. **Decision:** Adaptable; Reference, Optional-future
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; driver identity/settings persistence are platform-specific
12. **Follow-up checks:** fault-inject crash/clean exit, corruption, permission error and driver change
13. **RustChunk implementation mapping:** future optional backend failure guard
14. **Evidence required before adoption:** stale marker recovery and user-controlled retry tests
15. **Completion state:** COMPLETE_STATIC

## 0448 — `crates/horizon-client-render/src/gfx/hdr_stats.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `61c3aee02a0453cae2b33c66f55ee3704a489bfb`
3. **Size:** 8,090 bytes
4. **Coverage:** lines 1–209; complete read through EOF
5. **Purpose:** measures per-sprite emissive thresholds for optional HDR output
6. **Dependencies / cross-references:** hdr_stats.wgsl, sprite arrays, Rgba8Unorm measurement texture, Masks and GLES lowering
7. **Implementation / logic:** renders a pass across sprites and stores per-sprite thresholds; GLES rewrites unsigned switch to explicit conditional chain
8. **Findings:** array dimensions/bindings depend on renderer constants; optional display treatment, not game light engine
9. **RustChunk relevance:** skip for first Vanilla lighting path
10. **Decision:** Unnecessary; Optional-future, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; sprite index/texture array semantics require 1.20.1 mapping
12. **Follow-up checks:** check texture dimensions, layer count, shader limits and GLES compiler if revisited
13. **RustChunk implementation mapping:** future optional emissive display analysis
14. **Evidence required before adoption:** 1.20.1 sprite fixtures, bounds and shader backend validation
15. **Completion state:** COMPLETE_STATIC

## 0449 — `crates/horizon-client-render/src/gfx/hdr_written_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a17269fdffe9a050095014294a87cddaf635151d`
3. **Size:** 48,312 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1230, EOF; complete read through EOF
5. **Purpose:** GPU tests for HDR writer parity across terrain/entity/stars/material/transparency/OIT
6. **Dependencies / cross-references:** terrain/entity shaders, independent HDR light oracle, OIT and material APIs v0.1/v0.2
7. **Implementation / logic:** synthetic GPU draws compare float path with legacy oracle; checks RGB/coverage, blend equations and material wrappers
8. **Findings:** many tests skip without float blend/16-bit UNORM/GPU; tests inspected only, not executed
9. **RustChunk relevance:** excellent method for shader/pixel oracle but source-specific API is not reusable
10. **Decision:** Adaptable; Test-only, Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; all mark/overlay/material semantics are Starling-specific
12. **Follow-up checks:** port only target-derived pixel tests after baseline renderer exists; track skip vs pass
13. **RustChunk implementation mapping:** future graphics pipeline regression harness
14. **Evidence required before adoption:** target fixtures, actual Android backend and independent CPU pixel expectations
15. **Completion state:** COMPLETE_STATIC

## 0450 — `crates/horizon-client-render/src/gfx/hud_coverage.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5c49de7ba3cf39154b064f0ecdc2e2a2460ceb5a`
3. **Size:** 16,405 bytes
4. **Coverage:** chunks 1–400 and 401–472, EOF; complete read through EOF
5. **Purpose:** adds HUD coverage attachment without changing primary HUD color pipeline
6. **Dependencies / cross-references:** Naga WGSL transformation, independent blend, R8Unorm coverage and RGBA8 HUD target
7. **Implementation / logic:** requires >=2 targets, independent blend and R8 render+sample+blend capability; wraps fragment result and emits coverage; returns plain pipeline when unsupported
8. **Findings:** coverage derived from blend factors; some modes conservatively full-cover; only WGSL/Naga source supported and secondary outputs dropped
9. **RustChunk relevance:** good capability-gated fallback architecture; advanced layered HUD not needed initially
10. **Decision:** Adaptable; Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; Naga/wgpu versions and shader layouts must match actual port
12. **Follow-up checks:** test all blend factors, shader returns/discards, unsupported packs and fallback
13. **RustChunk implementation mapping:** future optional layered HUD/output
14. **Evidence required before adoption:** device capability matrix, blend oracle, resize/reset and pixel parity
15. **Completion state:** COMPLETE_STATIC

## 0451 — `crates/horizon-client-render/src/gfx/inter_stage_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2b49db5cf8ec4cedf1351e9343bedbf66f9ef129`
3. **Size:** 9,347 bytes
4. **Coverage:** 1–261; complete source read through EOF
5. **Purpose:** validates composed WGSL shader modules against Naga and low-end inter-stage limits
6. **Dependencies / cross-references:** renderer shader sources, Naga parser/validator, test-only shader composition
7. **Implementation / logic:** combines representative terrain/entity/sky/HDR/OIT/world primitive stages and validates module inter-stage input usage
8. **Findings:** contains daily/ignored coverage and source is only inspected; tests were not run
9. **RustChunk relevance:** strong example of validating composed shaders at build/load time and tracking low-end varying limits
10. **Decision:** Adaptable; Test-only, Reference
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; Naga version, shader modules and shader inputs must be derived for 1.20.1
12. **Follow-up checks:** rebuild module inventory and verify target backend inter-stage/varying limits
13. **RustChunk implementation mapping:** future shader-composition validation tests
14. **Evidence required before adoption:** 1.20.1 shader fixtures, Naga validation and actual A22 compiler checks
15. **Completion state:** COMPLETE_STATIC

## 0452 — `crates/horizon-client-render/src/gfx/late_sky.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `59fe2ec2b5b4449f3c301abc1376ed69fee10eb4`
3. **Size:** 4,042 bytes
4. **Coverage:** 1–89; complete source read through EOF
5. **Purpose:** moves native sky draw later on selected Android Vulkan GPUs
6. **Dependencies / cross-references:** renderer stage order, adapter info, sky and depth pipeline state
7. **Implementation / logic:** chooses late sky after solid terrain but before entities/translucency for supported adapter identities, preserving native order/fallback when pipeline setup fails
8. **Findings:** special-cases Android/Vulkan and Mali exclusion; source comments discuss Adreno 710 measurements, not Galaxy A22 proof
9. **RustChunk relevance:** device-specific scheduling may help only after profiling; correctness and depth behavior matter more than copied device labels
10. **Decision:** Adaptable; Reference, Device-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; Starling driver rules and sky order are not target compatibility evidence
12. **Follow-up checks:** measure A22 GPU timing, verify depth/fog order and surface fallback
13. **RustChunk implementation mapping:** optional device-specific sky scheduling policy
14. **Evidence required before adoption:** A22 capture/profiling, image parity and pipeline creation failure tests
15. **Completion state:** COMPLETE_STATIC

## 0453 — `crates/horizon-client-render/src/gfx/late_sky/tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5c6e188694f9a43859e5dc823a79c0d1b9e59010`
3. **Size:** 22,688 bytes
4. **Coverage:** chunks 1–400, 401–562; complete source read through EOF
5. **Purpose:** GPU pixel comparison for normal versus late sky ordering
6. **Dependencies / cross-references:** late_sky, offscreen wgpu renderer, terrain/sky fixtures and readback
7. **Implementation / logic:** renders the same scene through both pass orders and compares pixels under controlled camera/depth conditions
8. **Findings:** test requires GPU and may skip without adapter; not executed during audit
9. **RustChunk relevance:** useful pixel-oracle pattern for validating pass reordering
10. **Decision:** Adaptable; Test-only, Reference
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; fixtures and stage assumptions are Starling-specific
12. **Follow-up checks:** derive reference scenes from 1.20.1 and distinguish skipped from passed tests
13. **RustChunk implementation mapping:** future renderer pass-order tests
14. **Evidence required before adoption:** 1.20.1 captures, supported-device GPU readback and exact comparison
15. **Completion state:** COMPLETE_STATIC

## 0454 — `crates/horizon-client-render/src/gfx/lightning.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a5adab0464df24333d5cac749d78634c66e987f0`
3. **Size:** 8,054 bytes
4. **Coverage:** 1–223; complete source read through EOF
5. **Purpose:** generates and retains procedural lightning geometry
6. **Dependencies / cross-references:** seeded random generation, camera-relative coordinates, lightning atlas UV, cache keys and quad buffers
7. **Implementation / logic:** uses deterministic seed geometry, four bolt layers and 14 segment structure; retains active seed meshes, invalidates when white atlas UV changes and shrinks retained storage when cache is empty
8. **Findings:** additive draw order remains stable; computes in double/world space before camera-relative float conversion to preserve precision
9. **RustChunk relevance:** lightning is gameplay-visible and the seeded/cache/precision patterns are relevant; geometry must match target game
10. **Decision:** Adaptable; Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; Starling 26.3 digest and exact bolt geometry cannot be assumed equal to 1.20.1
12. **Follow-up checks:** compare target vanilla lightning source and verify seed, atlas, dimension and precision behavior
13. **RustChunk implementation mapping:** future lightning geometry/cache subsystem
14. **Evidence required before adoption:** 1.20.1 source-derived seeded fixtures, hash/vertex tests, world-coordinate edge cases and memory churn tests
15. **Completion state:** COMPLETE_STATIC

## 0455 — `crates/horizon-client-render/src/gfx/lightning/tests/mod.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `3b19283cad7e4cee99da6f1b48f87eeb4bfb6084`
3. **Size:** 29,744 bytes
4. **Coverage:** chunks 1–400, 401–751; complete source read through EOF
5. **Purpose:** unit and GPU tests for lightning geometry, seeded stability and cache lifecycle
6. **Dependencies / cross-references:** lightning generator, vertex bytes, seed edge cases, atlas invalidation and offscreen wgpu
7. **Implementation / logic:** checks reference vertex digests, deterministic seeds incl i64 extremes, byte output, cache retention/cleanup and optional GPU draw equivalence
8. **Findings:** GPU differential test is ignored/adapter-dependent; 10k-seed memory churn is only source evidence, not run here
9. **RustChunk relevance:** valuable test design for stable procedural geometry and bounded cache lifecycle
10. **Decision:** Adaptable; Test-only, Reference
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; golden digests are tied to Starling source version
12. **Follow-up checks:** regenerate golden vectors from verified 1.20.1 source and execute CPU/GPU suite later
13. **RustChunk implementation mapping:** lightning subsystem regression tests
14. **Evidence required before adoption:** target-provenanced digests, i64 boundary tests, cache churn and GPU pixel parity
15. **Completion state:** COMPLETE_STATIC

## 0456 — `crates/horizon-client-render/src/gfx/linear_blend.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `74af7b6645db908b1a4fd4c4806069a7cb3bc907`
3. **Size:** 2,228 bytes
4. **Coverage:** 1–51; complete source read through EOF
5. **Purpose:** selects linear-light blending for supported native shader-pack API settings
6. **Dependencies / cross-references:** pack API v0.2 constants, frame texture format and gamma/linear conversion
7. **Implementation / logic:** uses linear storage only when the target format and pack API allow it; otherwise retains gamma-domain fallback to limit banding/regressions
8. **Findings:** the rule is a pack capability/renderer behavior, not a global game setting; gamma conversion constants must be sourced
9. **RustChunk relevance:** linear-vs-gamma distinction is important renderer knowledge, but this code path is optional pack compatibility
10. **Decision:** Adaptable; Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; 1.20.1 vanilla blending and output pipeline must be reconstructed independently
12. **Follow-up checks:** map vanilla color-space stages and verify supported float formats before enabling linear pass
13. **RustChunk implementation mapping:** future renderer color-space policy
14. **Evidence required before adoption:** 1.20.1 color pipeline reference, format capability matrix and pixel ramps
15. **Completion state:** COMPLETE_STATIC

## 0457 — `crates/horizon-client-render/src/gfx/linear_blend_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ebf3e6fd86e858a2c1899b993860091756fab8ce`
3. **Size:** 16,270 bytes
4. **Coverage:** chunks 1–400, 401–416; complete source read through EOF
5. **Purpose:** GPU tests compare gamma and linear material pipelines and fallback behavior
6. **Dependencies / cross-references:** linear_blend, native material shader packs, frame targets and offscreen wgpu pixel readback
7. **Implementation / logic:** renders multiple blend cases and checks expected linear conversion, shared lighting stage behavior and gamma fallback
8. **Findings:** GPU-backed tests inspected only, not executed; shader API v0.2 test semantics are source-specific
9. **RustChunk relevance:** useful test approach for color-space correctness after target pipeline is implemented
10. **Decision:** Adaptable; Test-only, Reference
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; Starling pack API and frame formats are not 1.20.1 proof
12. **Follow-up checks:** build target-derived test patterns and run on actual Android format support
13. **RustChunk implementation mapping:** future color-space rendering tests
14. **Evidence required before adoption:** CPU color reference, target shader fixtures and GPU ramp comparison
15. **Completion state:** COMPLETE_STATIC

## 0458 — `crates/horizon-client-render/src/gfx/lod.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `3e40988a621fadc5c3c164bd0f02677f6c82905f`
3. **Size:** 23,966 bytes
4. **Coverage:** chunks 1–400, 401–608; complete source read through EOF
5. **Purpose:** manages far-terrain LOD tiles and transitions between fine and coarse meshes
6. **Dependencies / cross-references:** section/tile meshes, culling slots, upload budget, resident arenas, visibility sorting and async mesh handoff
7. **Implementation / logic:** keeps prior mesh until replacement is ready, joins pending updates, fades over 600ms, retires old mesh and tracks upload/shrink budgets
8. **Findings:** far terrain and tile contracts are extensive; asynchronous handoff, residency and bounded upload scheduling are reusable, but LOD is optional scope
9. **RustChunk relevance:** resource continuity and no-visible-hole transitions are transferable architecture; far-world support not first milestone
10. **Decision:** Adaptable; Reference, Optional-future, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; tile sizes, terrain schemas and fade behavior must be proven for the target
12. **Follow-up checks:** test stale worker updates, dimension/unload races, memory ceilings and transition popping
13. **RustChunk implementation mapping:** future far-terrain/LOD manager
14. **Evidence required before adoption:** 1.20.1 mesh source mapping, stress tests and A22 GPU-memory/performance measurements
15. **Completion state:** COMPLETE_STATIC

## 0459 — `crates/horizon-client-render/src/gfx/mod_pipelines.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a9d99877ef5e597f7bd8ec23d298841fcd36cec4`
3. **Size:** 33,134 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–EOF; complete source read through EOF
5. **Purpose:** builds and draws externally registered GPU render pipelines and ordered quad batches
6. **Dependencies / cross-references:** mod_api pipeline registry, checked WGSL, generation IDs, renderer stages, upload callbacks and wgpu error scopes
7. **Implementation / logic:** builds required/optional pipelines before publishing a load; optional GPU refusal invalidates only that slot, required refusal aborts; stages and quad runs draw with explicit depth/blend state
8. **Findings:** private mod pipeline API; generation handling protects stale handles; batch bounds and exact vertex layout are strict; tests include GPU failure/recovery/readback but were not run
9. **RustChunk relevance:** not needed in a no-loader Vanilla milestone; load-publication and failure-isolation are general design ideas
10. **Decision:** Unnecessary; Optional-future, Mod-API-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not a Minecraft 1.20.1 vanilla rendering requirement
12. **Follow-up checks:** if mod support is ever approved, define stable ABI, resource limits and required/optional failure contract
13. **RustChunk implementation mapping:** future isolated mod rendering API
14. **Evidence required before adoption:** approved scope, malicious shader/resource tests, generation/lifetime tests and GPU fallback tests
15. **Completion state:** COMPLETE_STATIC

## 0460 — `crates/horizon-client-render/src/gfx/native_material.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0d08a4f04e865a1f0960bd47c817e054f9e84b01`
3. **Size:** 42,319 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–916; complete source read through EOF
5. **Purpose:** integrates custom shader-pack material stage into terrain pipelines
6. **Dependencies / cross-references:** horizon_shader_api v0.1/v0.2, WGSL prefixing, terrain vertex/layout, NativeFrame, HDR, fog, linear blending and displacement
7. **Implementation / logic:** prefixes renderer terrain symbols, combines pack material source with vanilla lighting/fog inputs, creates solid/translucent and optional flat/displaced pipelines, validates Naga module and maps constants
8. **Findings:** strict binding/vertex ABI; tests cover material API and identity material output parity; tests not executed; pack API is not base vanilla
9. **RustChunk relevance:** material stage changes terrain shader, but no-loader first pass should remain vanilla-native
10. **Decision:** Rewrite required; Optional-future, Shader-pack-specific, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; no 1.20.1 pack API contract or terrain ABI is established
12. **Follow-up checks:** derive target terrain vertex/lightmap/fog behavior; validate shader resource/binding counts and pack failure fallback
13. **RustChunk implementation mapping:** future optional shader-pack material adapter
14. **Evidence required before adoption:** 1.20.1 shader fixtures, WGSL validation, pixel parity and resource-budget tests
15. **Completion state:** COMPLETE_STATIC

## 0461 — `crates/horizon-client-render/src/gfx/native_pack.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8bb024e306628595efc6c48ef9f446b4c801e1e9`
3. **Size:** 17,628 bytes
4. **Coverage:** chunks 1–400, 401–456; complete source read through EOF
5. **Purpose:** assembles runtime state for a custom shader pack
6. **Dependencies / cross-references:** native sky/material/post/shadow, option manifest, textures, light tables, displacement, weather, TLAS and pass timing
7. **Implementation / logic:** evaluates pack options, caps displacement cells to available texels, builds optional shadow/sky/material/weather/post parts, collects labels and wraps GPU validation errors as pack refusal
8. **Findings:** pack construction crosses many optional resource/feature boundaries; preserves vanilla renderer if pack is refused; shader API and options are version-specific
9. **RustChunk relevance:** useful integration boundary with transactional construction/failure reporting; complete feature is outside first goal
10. **Decision:** Adaptable; Optional-future, Shader-pack-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; target vanilla has no such custom pack runtime by default
12. **Follow-up checks:** test partial feature failure, option defaults, backend texture/sample limits and pack activation rollback
13. **RustChunk implementation mapping:** future isolated optional resource-pack runtime
14. **Evidence required before adoption:** approved extension scope, malformed/oversized pack tests, full feature capability matrix and lifecycle tests
15. **Completion state:** COMPLETE_STATIC

## 0462 — `crates/horizon-client-render/src/gfx/native_post.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `53a3d8f177d4f8bc2813abb6fb3fd38de1a04283`
3. **Size:** 118,441 bytes
4. **Coverage:** chunks 1–400 through 2801–2939, sequential, EOF; complete source read through EOF
5. **Purpose:** runs custom post-processing stages with named targets and temporal history
6. **Dependencies / cross-references:** NativeFrame, pack manifest, ping-pong render targets, shader bindings, pass labels/timing, surface/world generations
7. **Implementation / logic:** validates and constructs post graph, tracks named input/output targets and temporaries, ping-pongs images, resets temporal state on lifecycle/resize/world changes and schedules final output
8. **Findings:** history reset and target ownership prevent stale frame reuse; target/format/temporary memory budgets and error isolation are complex; tests not run
9. **RustChunk relevance:** temporal resource reset and deterministic graph/lifetime ideas transfer; pack post effects unnecessary at first
10. **Decision:** Adaptable; Optional-future, Shader-pack-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; post schema, uniforms, shader inputs and color handling are Starling-specific
12. **Follow-up checks:** verify all histories clear on world/surface/device transitions; bound target count/dimensions and allocation sizes
13. **RustChunk implementation mapping:** future optional post-processing graph
14. **Evidence required before adoption:** target-derived image fixtures, corrupt pack graph tests, memory budget and resize/world reset tests
15. **Completion state:** COMPLETE_STATIC

## 0463 — `crates/horizon-client-render/src/gfx/native_shadow.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `aa86ad373b2a3be9f9d7b38a25fc104f3e5e5edb`
3. **Size:** 35,564 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–857; complete source read through EOF
5. **Purpose:** builds custom shader-pack shadow-map rendering pipelines and camera
6. **Dependencies / cross-references:** NativeFrame, Shadow settings/options, TerrainShape, entity vertex layout, material IDs, optional displacement grid and WGSL validation
7. **Implementation / logic:** fits pack shadow settings, emits shadow shader with selected solid cutout layers, creates terrain/entity/translucent/flat/displaced pipelines and validates GPU pipeline creation
8. **Findings:** depth comparison and coordinate conventions differ from main world pass; material IDs and displacement ABI are pack-specific; test validates shader/camera math but was not run
9. **RustChunk relevance:** shadow-map architecture is an optional pack feature, not required for Vanilla base world draw
10. **Decision:** Unnecessary; Optional-future, Shader-pack-specific, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not evidence of 1.20.1 vanilla shadow mapping or A22 support
12. **Follow-up checks:** if considered, verify light-space bounds, snapped camera, depth bias, transparent casters and lifecycle
13. **RustChunk implementation mapping:** future isolated shadow-map backend
14. **Evidence required before adoption:** 1.20.1 entity/terrain source mapping, shader validation, shadow pixel fixtures and A22 profiling
15. **Completion state:** COMPLETE_STATIC

## 0464 — `crates/horizon-client-render/src/gfx/native_sky.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `6c47f13df8a5a96fc437310a74d8c5b05b7fc591`
3. **Size:** 16,024 bytes
4. **Coverage:** 1–392; complete source read through EOF
5. **Purpose:** compiles a resource-pack sky stage using renderer sky colour
6. **Dependencies / cross-references:** horizon_shader_api SkyInput, prefixed terrain WGSL Globals/sky code, Naga, NativeFrame and group-0/group-3 layouts
7. **Implementation / logic:** combines checked pack source with prefixed vanilla sky helpers; pipeline draws an opaque sky where native sky draws with no depth writes; pipeline validation errors refuse pack
8. **Findings:** name prefix prevents collisions; test compares identity pack to vanilla pixels and opaque output; GPU test not run
9. **RustChunk relevance:** good pattern for keeping sky pack code isolated and validating parity; not needed for no-loader base
10. **Decision:** Unnecessary; Optional-future, Shader-pack-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; source WGSL and pipeline ABI are Starling-specific
12. **Follow-up checks:** verify target vanilla sky/fog formula and resource lifetimes only if pack support is approved
13. **RustChunk implementation mapping:** future optional sky shader stage
14. **Evidence required before adoption:** 1.20.1 sky reference, WGSL validation, pixel parity and failure isolation
15. **Completion state:** COMPLETE_STATIC

## 0465 — `crates/horizon-client-render/src/gfx/occlusion.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c49e61fb4a7f660fe270437ca00d63c91590d026`
3. **Size:** 73,088 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1200, 1201–1600, 1601–1866; complete source read through EOF
5. **Purpose:** maintains a section visibility graph and asynchronous camera reachability
6. **Dependencies / cross-references:** section block-occlusion masks, direction adjacency, worker thread, bounded edit queue, world generation tags and GPU reach data
7. **Implementation / logic:** rebuilds visibility components from section masks, performs BFS from camera section, propagates partial updates and schedules full rebuilds; conservative fallback keeps everything visible without valid graph
8. **Findings:** algorithm and direction order are tied to source version; camera outside valid graph defaults visible; bounded queue overflow triggers resync; opening/closing edits have different latency
9. **RustChunk relevance:** potentially high-value culling model but should be compared with Vanilla 1.20.1 VisGraph/SetVisibility implementation before adapting
10. **Decision:** Adaptable; Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; comment comments/behavior do not prove exact 1.20.1 parity; vertical range and masks must be re-derived
12. **Follow-up checks:** compare every direction/neighbor bit with 1.20.1 source; test partial updates, graph reset, negative coords, unload/reload, worker generations and stale GPU reach
13. **RustChunk implementation mapping:** future section occlusion graph, preceded by CPU reference
14. **Evidence required before adoption:** 1.20.1 VisGraph oracle, randomized graph properties, race tests and conservative no-false-negative tests
15. **Completion state:** COMPLETE_STATIC

## 0466 — `crates/horizon-client-render/src/gfx/off_page.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e7dd3bac7368dc40bc3e9851fa7b49b4b10ee8b0`
3. **Size:** 2,403 bytes
4. **Coverage:** 1–59; complete source read through EOF
5. **Purpose:** moves geometry and matching metadata between GPU arena pages under a budget
6. **Dependencies / cross-references:** GPU vertex arena, flat draw index records, culling records, allocation/release and upload byte budget
7. **Implementation / logic:** allocates destination, copies vertex bytes, relocates flat draw and culling metadata together, then releases old allocation; refuses move on destination allocation failure
8. **Findings:** all sidecar indices must move atomically with vertex ownership; partial failure must not corrupt draw-to-mesh identity
9. **RustChunk relevance:** transferable safety concept for compaction; page relocation itself is optional
10. **Decision:** Adaptable; Reference, Optional-future
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; arena layout and indirect draw schema must be defined by RustChunk
12. **Follow-up checks:** test no dangling draw/cull references, in-flight command safety, allocation failure and partial move behavior
13. **RustChunk implementation mapping:** future GPU arena compaction
14. **Evidence required before adoption:** hostile fragmentation, budget tests, delayed GPU completion and metadata atomicity checks
15. **Completion state:** COMPLETE_STATIC

## 0467 — `crates/horizon-client-render/src/gfx/oit.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8b5ef3249fcb18aceaa541e87af71835f4011214`
3. **Size:** 39,783 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1052; complete source read through EOF
5. **Purpose:** implements improved order-independent transparency with depth/transmittance/accumulation passes
6. **Dependencies / cross-references:** OIT WGSL stages, float blendable format checks, terrain/cloud depth, water masks, optional callbacks and full-screen composite
7. **Implementation / logic:** checks both feature and actual format blendability, creates bounded targets only when enabled, then executes depth bounds, transmittance, accumulation and composite
8. **Findings:** multiple full-size targets increase memory; some backend formats may not be blendable even if feature bit present; pass data/ordering is custom
9. **RustChunk relevance:** transparent ordering is important, but multi-pass OIT is unnecessary for first playable Vanilla; fallback to ordinary transparency is safer
10. **Decision:** Unnecessary; Optional-future, High-complexity, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not a requirement for 1.20.1 vanilla draw path or A22 capability
12. **Follow-up checks:** profile simpler sorted translucency first; validate device features/formats and memory before any OIT
13. **RustChunk implementation mapping:** future optional OIT backend behind vanilla translucent renderer
14. **Evidence required before adoption:** format capability matrix, bounded render target memory, transparent overlap tests and GPU image parity
15. **Completion state:** COMPLETE_STATIC

## 0468 — `crates/horizon-client-render/src/gfx/oit_features.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5dca66b19616b4c6dd6587ce31a9ab630079202a`
3. **Size:** 10,560 bytes
4. **Coverage:** 1–275; complete source read through EOF
5. **Purpose:** builds OIT pipelines for translucent entities, text, cracks, shadows, swirls, lightning, weather and border
6. **Dependencies / cross-references:** OIT pass targets, entity/weather/border WGSL, vertex layouts, depth bias and per-kind pipeline variants
7. **Implementation / logic:** creates three fragment stages per feature kind while retaining original vertex formats and depth policy; separate pipeline sets for entity, text, crumbling, shadow, swirl, lightning, additive, weather and border
8. **Findings:** the exact list/layer IDs and pass membership are 26.3-specific; can only run if OIT stage available
9. **RustChunk relevance:** feature-specific split is useful but whole system optional
10. **Decision:** Unnecessary; Optional-future, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; render layer IDs, entities and weather schema must be re-created for 1.20.1
12. **Follow-up checks:** map target render types and retain ordinary translucency fallback; test depth bias on mobile
13. **RustChunk implementation mapping:** future optional OIT pipeline set
14. **Evidence required before adoption:** 1.20.1 render-type matrix and GPU pixel tests on Android
15. **Completion state:** COMPLETE_STATIC

## 0469 — `crates/horizon-client-render/src/gfx/pack_atlas.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `24e7525d9e99eb21a497287eb46f3f677e1df815`
3. **Size:** 54,914 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1200, 1201–1295; complete source read through EOF
5. **Purpose:** bridges shader-pack expectations for texture arrays and stitched atlases
6. **Dependencies / cross-references:** Sprite source metadata, pack material IDs, texture array/atlas layout, mip dimensions, filtering and device texture limits
7. **Implementation / logic:** builds atlas slices/texture array mapping, stitches compatible sprite sources and keeps sprite/material coordinate correspondence across mip levels and UV transforms
8. **Findings:** atlas size/layer count, integer index calculations, padding and total decompressed bytes need strict budgets; pack compatibility layer is optional
9. **RustChunk relevance:** atlas coordinate/padding and upload-budget concepts may inform resource atlas, but exact formats and mappings are not target vanilla data
10. **Decision:** Adaptable; Reference, Optional-future, Shader-pack-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; Starling pack atlas contract cannot define 1.20.1 vanilla atlas layout
12. **Follow-up checks:** validate oversized atlas dimensions, integer overflow, layer bounds, mip/UV bleed, companion maps and decompressed resource budgets
13. **RustChunk implementation mapping:** future pack atlas compatibility layer, separate from base sprite atlas
14. **Evidence required before adoption:** 1.20.1 atlas fixtures, adversarial texture sizes, mip pixel tests and Android texture-limit matrix
15. **Completion state:** COMPLETE_STATIC

## 0470 — `crates/horizon-client-render/src/gfx/pack_atlas/fade_test.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `db907ec7a86241eac4b40c65bdb2e0b88b8a87ce`
3. **Size:** 21,650 bytes
4. **Coverage:** chunks 1–400, 401–EOF; complete source read through EOF
5. **Purpose:** tests terrain fade/atlas sample correctness over pack atlas conversions
6. **Dependencies / cross-references:** pack_atlas, sprite padding/midpoint, mip filtering and offscreen rendering
7. **Implementation / logic:** constructs synthetic sprite atlas cases and checks fade samples/edge pixels across configured layouts
8. **Findings:** test-only and GPU-dependent parts were not executed; fixture reflects current pack atlas contract
9. **RustChunk relevance:** good sample design to detect atlas bleed during fades
10. **Decision:** Adaptable; Test-only, Reference
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not a target-version data source
12. **Follow-up checks:** regenerate with 1.20.1 atlas dimensions, mip and fade inputs
13. **RustChunk implementation mapping:** future texture atlas regression tests
14. **Evidence required before adoption:** target sprite fixtures and exact CPU/GPU sampling checks
15. **Completion state:** COMPLETE_STATIC

## 0471 — `crates/horizon-client-render/src/gfx/pack_atlas/midpoint_test.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `3ef22af2057e67bb584fb1beea06d61fb3025de3`
3. **Size:** 24,668 bytes
4. **Coverage:** chunks 1–400, 401–657; complete source read through EOF
5. **Purpose:** tests choosing safe sprite texel midpoints during atlas sampling
6. **Dependencies / cross-references:** pack atlas UV transforms, texture dimensions/mips and GPU sampler
7. **Implementation / logic:** probes center coordinates and nearest safe texel positions to prevent adjacent sprite bleed
8. **Findings:** test-only, expected values are tied to current atlas stitching rules; tests not run
9. **RustChunk relevance:** valuable property for atlas sampling regardless of renderer implementation
10. **Decision:** Adaptable; Test-only, Reference
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; need to define 1.20.1 sprite padding/mipmap behavior independently
12. **Follow-up checks:** test odd/even sprite sizes, mip chains, edge UVs and packed coordinate rounding
13. **RustChunk implementation mapping:** future atlas midpoint tests
14. **Evidence required before adoption:** CPU coordinate oracle, 1.20.1 sprite fixtures and GPU readback
15. **Completion state:** COMPLETE_STATIC

## 0472 — `crates/horizon-client-render/src/gfx/pack_atlas/source_ownership_test.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e74fe9b458deb41c17c6d41a42dfe1690c2f249f`
3. **Size:** 16,765 bytes
4. **Coverage:** chunks 1–400, 401–425; complete source read through EOF
5. **Purpose:** checks sprite/resource ownership through atlas reload and ID reassignment
6. **Dependencies / cross-references:** pack source ownership state, sprite IDs, source files, loader/reload and prepared atlas
7. **Implementation / logic:** verifies source attribution and mappings remain correct when atlas rebuilds and source IDs shift
8. **Findings:** test only; no evidence of 1.20.1 registry IDs or reload behavior; not executed
9. **RustChunk relevance:** ownership invariants are useful to avoid stale sprites and wrong resources
10. **Decision:** Adaptable; Test-only, Reference
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; asset ownership keys and registry lifecycles need target version provenance
12. **Follow-up checks:** rebuild reload tests with target resource IDs and async consumers; verify stale references invalidated
13. **RustChunk implementation mapping:** future resource manager and atlas ownership tests
14. **Evidence required before adoption:** 1.20.1 source-backed pack fixtures, reload/unload race tests and ID stability checks
15. **Completion state:** COMPLETE_STATIC

## 0473 — `crates/horizon-client-render/src/gfx/pack_atlas/stitch.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `333b0a7238d2fa9601d14639c94d660e1ae9d240`
3. **Size:** 6,095 bytes
4. **Coverage:** 1–EOF; complete source read through EOF
5. **Purpose:** stitches compatible sprite mip levels while preserving per-sprite padding/coordinates
6. **Dependencies / cross-references:** pack atlas dimensions, mip chain, sprite regions and texture upload buffers
7. **Implementation / logic:** computes mip placement and copies sprite pixels into combined atlas layers with edge/padding handling
8. **Findings:** dimension/offset arithmetic and allocation sizes are security boundaries for untrusted pack textures; tests and callers must enforce upper bounds
9. **RustChunk relevance:** stitching and padding concepts may be relevant to eventual texture atlas loader, but algorithm/schema needs 1.20.1 comparison
10. **Decision:** Adaptable; Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; Vanilla atlas source must be reconstructed; do not reuse pack-only ID/material rules
12. **Follow-up checks:** check overflow, out-of-range rectangle, mip count, image byte lengths, padding and atlas allocation cap
13. **RustChunk implementation mapping:** future texture atlas stitcher only after target-source comparison
14. **Evidence required before adoption:** adversarial image fixtures, property tests for no overlap/bleed, bounds/overflow checks and pixel parity
15. **Completion state:** COMPLETE_STATIC

## 0474 — `crates/horizon-client-render/src/gfx/pack_center_depth.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b498b273ba083a98cf9e26d952eb0bab62b4ad94`
3. **Size:** 19,362 bytes
4. **Coverage:** chunks 1–400, 401–481; complete source read through EOF
5. **Purpose:** captures centered scene depth for shader-pack stages requiring screen-space depth input
6. **Dependencies / cross-references:** Depth32Float target, center-depth format fallback, readback ring, asynchronous mapping and pack frame inputs
7. **Implementation / logic:** renders/copies depth around the center into a compact buffer for pack consumption; rotates bounded readback slots and falls back when depth format/copy capabilities are limited
8. **Findings:** mapping is asynchronous and may return previous frame; generation/slot ownership matters; pack-specific depth sampling and synchronization complexity
9. **RustChunk relevance:** not needed for basic Vanilla rendering; async readback/ring-slot pattern can inform future diagnostics
10. **Decision:** Unnecessary; Optional-future, Shader-pack-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not a vanilla 1.20.1 core subsystem
12. **Follow-up checks:** if adopted, validate frame age, mapping errors, slot generation, coordinate convention and no blocking on render thread
13. **RustChunk implementation mapping:** future optional screen-space depth service
14. **Evidence required before adoption:** latency tests, slot-reuse races, format capability matrix and target frame-time measurement
15. **Completion state:** COMPLETE_STATIC

## 0475 — `crates/horizon-client-render/src/gfx/pack_draw.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `583dc6a711e00ee6588b04506a9b38f430fba69f`
3. **Size:** 3,967 bytes
4. **Coverage:** 1–EOF; complete source read through EOF
5. **Purpose:** uploads shader-pack per-draw frame uniforms and prepares draw-stage spans
6. **Dependencies / cross-references:** pack draw list, dynamic uniform alignment, renderer stage ordering and per-pass frame data
7. **Implementation / logic:** packs per-draw values into aligned uniform storage and draws bounded contiguous spans at registered stages
8. **Findings:** layout/alignment and pack stage numbering are renderer-specific; splitting/hiding spans must remain deterministic
9. **RustChunk relevance:** not part of initial vanilla no-loader path
10. **Decision:** Unnecessary; Optional-future, Shader-pack-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; draw uniform/field ABI must be independently reconstructed for any future extension
12. **Follow-up checks:** validate dynamic offset alignment, span bounds, ordering, resizing and stale buffer lifetime
13. **RustChunk implementation mapping:** future optional shader-pack draw queue
14. **Evidence required before adoption:** 1.20.1 source fixtures only if extension is approved, alignment tests and GPU draw-order parity
15. **Completion state:** COMPLETE_STATIC

## 0476 — `crates/horizon-client-render/src/gfx/pack_entities.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `40facb393acc23f77496efe91cb45f788226f1a1`
3. **Size:** 72,393 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1200, 1201–1600, 1601–1874; EOF
5. **Purpose:** separates native entity geometry from shader-pack geometry, builds pack entity draw runs and motion history
6. **Dependencies / cross-references:** Frame entity spans, pack_entities inputs, shader programs, entity vertex buffers, uniform slots, shadow caster flags, entity IDs and motion vectors
7. **Implementation / logic:** keeps untagged/native geometry on native draw path; packs custom entities into per-program batches; writes per-run uniform slots; tracks per-entity prior vertex ranges by stable ID and links current vertices to previous frame; grows GPU buffers geometrically
8. **Findings:** source contains many specific overlay/stage IDs and pack-only uniforms; motion history intentionally returns no velocity when model vertex count changes; hidden skin jobs still require output capacity; identity reuse/stale history need careful lifecycle
9. **RustChunk relevance:** separation of renderer-owned and extension-owned geometry is a strong boundary; motion history and bounded geometric growth are useful later; the complete pack path is outside no-loader Vanilla goal
10. **Decision:** Adaptable; Reference, Version-specific; do not port overlay IDs, vertex ABI or pack routing as core
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; all entity layer IDs, shader attributes, item/entity IDs and draw contracts must be derived independently from Vanilla 1.20.1
12. **Follow-up checks:** test entity spawn/despawn/ID reuse, model count changes, hidden jobs, culling, shadow caster routing, dimension changes and stale previous-frame links
13. **RustChunk implementation mapping:** future entity renderer with isolated optional pack extension; CPU/native path remains authoritative
14. **Evidence required before adoption:** 1.20.1 entity/render-type fixtures, stale-ID tests, bounded buffer tests and image parity
15. **Completion state:** COMPLETE_STATIC

## 0477 — `crates/horizon-client-render/src/gfx/pack_entities/material_route_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b802d3c741628207b25a47b95529ec3a87f68733`
3. **Size:** 1,712 bytes
4. **Coverage:** lines 1–62; one complete fetch
5. **Purpose:** tests stable contiguous routing between native material and shader-pack material draws
6. **Dependencies / cross-references:** pack_entities material route classifier and generated spans/material metadata
7. **Implementation / logic:** asserts routing is grouped into contiguous material-type runs and is not inferred solely from alpha/transparency; checks transitions between native and pack-owned material spans
8. **Findings:** test-only; no production renderer code and not executed
9. **RustChunk relevance:** good test invariant for draw ownership and preserving order while routing independent material systems
10. **Decision:** Adaptable; Test-only, Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; material classes and ownership must be mapped to the target renderer; the tested table is Starling-specific
12. **Follow-up checks:** rebuild property tests from the actual 1.20.1 render-layer inventory and include mixed translucent/opaque inputs
13. **RustChunk implementation mapping:** future render queue ownership/routing tests
14. **Evidence required before adoption:** target-derived material fixtures, randomized run-boundary tests and native/extension fallback tests
15. **Completion state:** COMPLETE_STATIC

## 0478 — `crates/horizon-client-render/src/gfx/pack_hand.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5449c2a7d7195fe630cac76d5cfad5e340bacfc7`
3. **Size:** 14,068 bytes
4. **Coverage:** lines 1–371; one complete fetch
5. **Purpose:** renders first-person arm and held items through an optional shader-pack hand program
6. **Dependencies / cross-references:** pack_entities input layout, hand projection/inverse uniforms, per-item IDs, hand vertex buffer, opaque/translucent runs and wgpu draw slots
7. **Implementation / logic:** uses separate hand projection with depth scaling; feeds zero previous-frame velocity for hand; reorders opaque quads before translucent quads while retaining per-item IDs; grows vertex/index capacity geometrically; transmits separate draw slots for each item run
8. **Findings:** hard-codes hand depth factor and shader-pack `currentRenderedItemId`; projection and attribute ABI are pack conventions; only eight uniform slots are retained with last slot shared; hand data differs from world entity data
9. **RustChunk relevance:** first-person hand and item rendering are core game features eventually, but this is only the optional shader-pack adapter; the opaque-before-translucent split is worth examining against Vanilla draw rules
10. **Decision:** Rewrite required for base hand renderer; shader-pack adapter unnecessary for first Vanilla milestone
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; the hand projection, depth scale, item IDs, and translucent layer IDs must be derived from Vanilla 1.20.1 sources
12. **Follow-up checks:** compare base hand FOV/bob/depth against 1.20.1; test translucent item ordering, slot overflow, buffer growth and hand-vs-world projection
13. **RustChunk implementation mapping:** future native first-person hand renderer; optional pack bridge kept separate
14. **Evidence required before adoption:** 1.20.1 hand/item fixtures, projection math tests, transparent ordering property tests and Android pixel tests
15. **Completion state:** COMPLETE_STATIC

## 0479 — `crates/horizon-client-render/src/gfx/pack_images.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `40754638456ad07d6000eb3b7767b1391ff33891`
3. **Size:** 24,199 bytes
4. **Coverage:** chunks 1–400 and 401–644; EOF
5. **Purpose:** manages shader-pack-created image textures and storage buffers with resize/recreate and device capability checks
6. **Dependencies / cross-references:** pack manifest/image declarations, wgpu storage/sampled texture formats, device limits, clear/update/copy paths, frame dimensions
7. **Implementation / logic:** validates image format/dimensions against device limits, allocates supported texture usages and bind groups, tracks resize generation, copies/clears image content and supports optional image/storage access; unsupported cases are refused or downgraded rather than used blindly
8. **Findings:** untrusted pack image dimensions and array layers can cause large allocations; exact format usage and storage support differ by backend; image lifecycle and group rebuild must be synchronized
9. **RustChunk relevance:** bounded dimensions, explicit format capability gating and recreate/reset discipline transfer; the full image API is shader-pack-specific
10. **Decision:** Adaptable; Optional-future, Shader-pack-specific, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; no Vanilla 1.20.1 core renderer requirement for user-created pack images; current wgpu feature flags are version-specific
12. **Follow-up checks:** test overflow/zero dimensions, total GPU memory budget, resize generation, stale bind groups, copy bounds and unsupported storage formats
13. **RustChunk implementation mapping:** future isolated resource-pack image subsystem
14. **Evidence required before adoption:** adversarial manifest/image tests, GPU allocation budget, backend feature matrix and resize/loss tests
15. **Completion state:** COMPLETE_STATIC

## 0480 — `crates/horizon-client-render/src/gfx/pack_lines.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `be1d0e0bac31c7df25482484687149a071a78e13`
3. **Size:** 3,480 bytes
4. **Coverage:** lines 1–72; one complete fetch
5. **Purpose:** provides shader-pack line rendering stage and its native-compatible pipeline setup
6. **Dependencies / cross-references:** pack shader line input, vertex layout, line render pipeline, depth/blend settings and pack stage draw queue
7. **Implementation / logic:** builds a specialized pipeline and prepares line spans with renderer-provided matrices and depth behavior
8. **Findings:** line ABI, line width assumptions, stage names and shader source are coupled to the current pack translator
9. **RustChunk relevance:** ordinary debug/block lines may be relevant later; custom pack line stage is not needed for launch
10. **Decision:** Unnecessary; Optional-future, Shader-pack-specific, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; target line primitive behavior and shader pipeline must be derived from 1.20.1; no pack layer is authorized
12. **Follow-up checks:** map Vanilla debug/block line paths first; only revisit if optional pack support is approved
13. **RustChunk implementation mapping:** future isolated shader-pack line stage
14. **Evidence required before adoption:** 1.20.1 line fixtures, pixel/depth parity and supported backend checks
15. **Completion state:** COMPLETE_STATIC

## 0481 — `crates/horizon-client-render/src/gfx/pack_material_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2082fc5146e1885316c45b8006225b2bff163ace`
3. **Size:** 11,371 bytes
4. **Coverage:** lines 1–261; complete single fetch
5. **Purpose:** GPU regression tests for material-map and terrain material parameter transport
6. **Dependencies / cross-references:** native_material shader generation, synthetic atlas/material-map textures, vertex inputs, offscreen wgpu rendering and pixel readback
7. **Implementation / logic:** builds tiny controlled terrain/material fixtures and checks that source channels and material properties arrive at shader output correctly, including defaults and mapping behavior
8. **Findings:** test-only; test fixtures and material slots belong to Starling's shader-pack API; no execution during audit
9. **RustChunk relevance:** retains useful methodology for material input/output correctness and CPU/GPU oracle testing
10. **Decision:** Adaptable; Test-only, Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; no material channel or shader-pack API from these tests is authoritative for Vanilla 1.20.1
12. **Follow-up checks:** rebuild test inputs from target texture/model/material semantics; include absent-map defaults and malformed-map handling
13. **RustChunk implementation mapping:** future terrain material/pixel regression tests
14. **Evidence required before adoption:** 1.20.1-derived fixtures, CPU oracle, GPU readback and malformed resource tests
15. **Completion state:** COMPLETE_STATIC

## 0482 — `crates/horizon-client-render/src/gfx/pack_paged_maps_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `62420d549f19679bf1f39e432879924bf6044fec`
3. **Size:** 7,909 bytes
4. **Coverage:** lines 1–211; complete fetch
5. **Purpose:** tests paged normal/specular material maps and default behavior for missing pages
6. **Dependencies / cross-references:** paged texture atlas, sprite rectangles, material-map page IDs, generated probe shader and offscreen wgpu readback
7. **Implementation / logic:** creates small synthetic page textures, samples selected sprite rectangles and checks mapping; missing normal page resolves to flat normal and missing specular page to neutral/default values
8. **Findings:** ignored/adapter-dependent GPU tests are not executed; page ID and texture packing are Starling pack contracts, not Vanilla registry data
9. **RustChunk relevance:** default-map semantics and explicit page ownership can inform a later material system, but full paged map feature is optional
10. **Decision:** Adaptable; Test-only, Reference, Optional-future
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; material-map page identifiers and semantics must be rebuilt from 1.20.1 resource source; no direct compatibility claim
12. **Follow-up checks:** test page index overflow, sprite bounds, absent page defaults, reload invalidation and mip bleed
13. **RustChunk implementation mapping:** future optional material-map atlas and tests
14. **Evidence required before adoption:** 1.20.1 resource fixtures, invalid-page tests and GPU pixel readback
15. **Completion state:** COMPLETE_STATIC

## 0483 — `crates/horizon-client-render/src/gfx/pack_post.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b6b455949e7f3f65f75fe1c3a6212d2ac209caeb`
3. **Size:** 270,907 bytes
4. **Coverage:** chunks 1–400 through 6401–6709, consecutive; EOF
5. **Purpose:** implements shader-pack post-processing runtime: program compilation, named targets, shadow/depth, clear/flip, mipmaps, compositing and frame scheduling
6. **Dependencies / cross-references:** horizon_shaders pack parser, WGSL/GLSL translation, pipelines, named colortex/depth/shadow buffers, bind groups, ping-pong images, async center-depth readback and shadow cache
7. **Implementation / logic:** validates and builds optional post programs; groups setup/shadow/deferred/composite/final; binds named inputs and typed uniforms; manages A/B sides, clear=false retained content, lazy mip generation and odd-size downsample; imports world/depth with GL row/depth conversion; caps attachment and sample budgets; caches shadow only with composite scene/light/camera/settings/revision/time key; releases targets and rebuilds groups on resize
8. **Findings:** 270 KB source includes parser/runtime/test contracts; very high complexity and resource attack surface; caches and history must invalidate on world/surface/size changes; async reads require slot/generation handling; many embedded tests are Iris/OptiFine probes, not universal compatibility and were not executed
9. **RustChunk relevance:** use resource budgets, exact reset/lifecycle, fallback and deterministic pass-order concepts; the full shader-pack runtime is not required for Vanilla launch
10. **Decision:** Unnecessary for first Vanilla renderer; Optional-future, Shader-pack-specific, High-complexity, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; post stages, uniforms, buffers and Iris compatibility are not part of Vanilla 1.20.1 baseline API
12. **Follow-up checks:** bound pack zip sizes, program count, target dimensions, attachment/sample count, shader storage and decompressed image bytes; test reset on dimension/surface/device loss, async readback reuse and clear/flip combinations
13. **RustChunk implementation mapping:** later isolated resource-pack post-processing engine, after native renderer is playable
14. **Evidence required before adoption:** approved extension scope, adversarial archive/parser tests, memory budgets, target-version shader fixtures, pixel oracle and lifecycle stress tests
15. **Completion state:** COMPLETE_STATIC

## 0484 — `crates/horizon-client-render/src/gfx/pack_post.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0f7d4221a7c7b38702417392bdbbeb8a421d9c36`
3. **Size:** 3,748 bytes
4. **Coverage:** lines 1–101; complete fetch
5. **Purpose:** full-screen shader helper for copy/blit, world/depth conversion and mip downsample in post pipeline
6. **Dependencies / cross-references:** paired pack_post.rs, source/destination textures, samplers, depth convention and mip target formats
7. **Implementation / logic:** samples/copies color or depth; applies vertical row flip and reverse-Z depth conversion; downsamples odd-sized mip levels with weighted neighbourhood filtering
8. **Findings:** all coordinate/depth choices are coupled to the pack post API and target formats; not a Vanilla shader source
9. **RustChunk relevance:** useful as a reference for careful row/depth conversion and odd mip handling only
10. **Decision:** Adaptable; Reference, Shader-pack-specific, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; 1.20.1 depth/texture convention must be independently sourced for any target shader
12. **Follow-up checks:** compare depth conversion and row orientation to target renderer, test odd mip dimensions and edge weights
13. **RustChunk implementation mapping:** future generic fullscreen copy/downsample utility if needed
14. **Evidence required before adoption:** CPU sampling oracle, odd-size mip fixtures and GPU image parity
15. **Completion state:** COMPLETE_STATIC

## 0485 — `crates/horizon-client-render/src/gfx/pack_post/atlas_mip_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `53dccfdab67306b713cc9ddbf0ba1b52ffb59de9`
3. **Size:** 4,103 bytes
4. **Coverage:** lines 1–110; complete fetch
5. **Purpose:** tests selecting/interpolating mip levels when sampling pack atlas sprites
6. **Dependencies / cross-references:** pack_post runtime, atlas texture, LOD sample behavior and offscreen GPU readback
7. **Implementation / logic:** builds synthetic black/white mip levels and samples intermediate fractional LOD values, asserting expected blended texel outputs
8. **Findings:** test-only GPU regression; pack atlas mip semantics and fixture values are specific; not run
9. **RustChunk relevance:** good test for fractional mip LOD and color interpolation once native mip handling exists
10. **Decision:** Adaptable; Test-only, Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; target sprite mip rules and sampler behavior must be reconstructed for 1.20.1
12. **Follow-up checks:** test mip-chain generation, fractional LOD, odd dimensions, filtering and sprite edge bleed
13. **RustChunk implementation mapping:** future texture atlas mip tests
14. **Evidence required before adoption:** 1.20.1 asset fixtures, CPU LOD oracle and GPU texture samples
15. **Completion state:** COMPLETE_STATIC

## 0486 — `crates/horizon-client-render/src/gfx/pack_post/atlas_name_post_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d9293142548e139d653a417550d04cabc55fee21`
3. **Size:** 3,513 bytes
4. **Coverage:** lines 1–75; complete fetch
5. **Purpose:** tests shader-pack sampler aliases for named atlas/post textures
6. **Dependencies / cross-references:** post sampler binding resolver and Iris-compatible aliases (`gtexture`, `tex`, `texture`)
7. **Implementation / logic:** creates probe programs that read alternate sampler names and checks that each maps to expected atlas/post input
8. **Findings:** observed behavior is attributed to Iris 1.11.7 probe packs; it is not a guaranteed general shader API rule
9. **RustChunk relevance:** useful evidence only if an optional pack compatibility layer is explicitly added
10. **Decision:** Unnecessary; Test-only, Shader-pack-specific, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; no impact on Vanilla 1.20.1 no-loader renderer
12. **Follow-up checks:** keep out of base renderer; if pack support approved, document compatibility source and regression fixtures
13. **RustChunk implementation mapping:** future pack sampler alias compatibility tests
14. **Evidence required before adoption:** reproducible Iris/OptiFine version matrix and pack fixtures
15. **Completion state:** COMPLETE_STATIC

## 0487 — `crates/horizon-client-render/src/gfx/pack_post/celestial_blend_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8ca74884eaf46f89b3d0806b01b125ceca539da6`
3. **Size:** 3,555 bytes
4. **Coverage:** lines 1–100; complete fetch
5. **Purpose:** tests preserving celestial overlay alpha while a sky stage writes other render targets
6. **Dependencies / cross-references:** pack sky stage, colortex outputs, blend directives and GPU pixel readback
7. **Implementation / logic:** synthetic sky shader writes separate outputs and verifies sun/sky coverage values remain independent through blending
8. **Findings:** test-only and GPU dependent; color/alpha rules correspond to the tested pack pipeline and not guaranteed universal behavior
9. **RustChunk relevance:** separation of coverage from color can inform a layered sky compositor
10. **Decision:** Adaptable; Test-only, Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; Vanilla 1.20.1 celestial rendering order/assets need independent evidence
12. **Follow-up checks:** verify alpha and blend semantics against target sky/star renderer; test transparent and opaque scenes
13. **RustChunk implementation mapping:** future celestial composition regression tests
14. **Evidence required before adoption:** target-derived sky fixtures and pixel-level alpha/blend oracle
15. **Completion state:** COMPLETE_STATIC

## 0488 — `crates/horizon-client-render/src/gfx/pack_post/clear_budget_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `1256ff0a2c8fa702057d46d123e6fa6da865d2a8`
3. **Size:** 5,049 bytes
4. **Coverage:** lines 1–146; complete fetch
5. **Purpose:** tests grouping/limiting render-target clears under device color attachment and bytes-per-sample limits
6. **Dependencies / cross-references:** wgpu adapter limits, RGBA16F/RGBA8 targets, clear batching and post attachment groups
7. **Implementation / logic:** creates synthetic multi-target configurations and validates clear groups remain within max color attachments and bytes-per-sample budget
8. **Findings:** test-only and adapter-dependent; no test was run; per-format limits vary across devices
9. **RustChunk relevance:** directly useful principle: calculate attachment and memory budgets against actual adapter capabilities
10. **Decision:** Adaptable; Test-only, Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; wgpu limits/version differ, but device-budget check is generic
12. **Follow-up checks:** create table-driven budget planner, test maximum attachments, mixed formats and partial/unsupported targets
13. **RustChunk implementation mapping:** future renderer target-budget tests
14. **Evidence required before adoption:** adapter capability reports, boundary matrices and memory accounting
15. **Completion state:** COMPLETE_STATIC

## 0489 — `crates/horizon-client-render/src/gfx/pack_post/clear_false_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `7aadbe62008fa49c95cd812e60c792e4c4cddc99`
3. **Size:** 4,824 bytes
4. **Coverage:** lines 1–112; complete fetch
5. **Purpose:** tests retained image content when a post target uses `clear=false`
6. **Dependencies / cross-references:** post ping-pong buffers, frame clear policy, partial writes/discard and blending
7. **Implementation / logic:** renders multiple frames with/without clear, partial fragments and blend; checks untouched pixels retain prior buffer data while cleared buffers start with reset contents
8. **Findings:** test-only GPU behavior, tied to double-buffer flip ordering and explicit clear semantics; not executed
9. **RustChunk relevance:** important reminder that implicit target contents and discard behavior must never be assumed
10. **Decision:** Adaptable; Test-only, Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; target pipeline's frame target lifetime and clear policy must be specified independently
12. **Follow-up checks:** test every load/clear/discard branch, both sides of ping-pong and frame-to-frame persistence
13. **RustChunk implementation mapping:** future renderer render-target lifecycle tests
14. **Evidence required before adoption:** deterministic frame sequences, clear/partial-write tests and GPU pixel checks
15. **Completion state:** COMPLETE_STATIC

## 0490 — `crates/horizon-client-render/src/gfx/pack_post/colortex_mip_blend_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `6a26f9f069938b8ca3f3c572ed5f29c2653a6b05`
3. **Size:** 2,668 bytes
4. **Coverage:** lines 1–62; complete fetch
5. **Purpose:** tests fractional mip-level blending for post color textures
6. **Dependencies / cross-references:** colortex mip generation, sampler LOD and GPU output fixture
7. **Implementation / logic:** samples synthetic levels at 1.5 and 1.25 and asserts expected blended values
8. **Findings:** test-only; exact LOD interpolation is sampler/device path specific; not run
9. **RustChunk relevance:** valuable focused mip sampling oracle
10. **Decision:** Adaptable; Test-only, Reference
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; target mip format/filter and 1.20.1 asset mip rules remain to be verified
12. **Follow-up checks:** test fractional LOD and min/mag filtering on chosen Android backend
13. **RustChunk implementation mapping:** future texture sampling tests
14. **Evidence required before adoption:** CPU reference values and GPU readback on target formats
15. **Completion state:** COMPLETE_STATIC

## 0491 — `crates/horizon-client-render/src/gfx/pack_post/const_offset_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ae84e75fa657c25690df44074caf7cc24bbdd3d9`
3. **Size:** 2,904 bytes
4. **Coverage:** lines 1–71; complete fetch
5. **Purpose:** tests GLSL translator acceptance of constant local texture offsets
6. **Dependencies / cross-references:** horizon_shaders GLSL-to-WGSL translator, `textureLodOffset`, local constant vector and texture sampler
7. **Implementation / logic:** synthesizes shader using local `ivec2` constant offset and verifies translator/runtime build accepts it
8. **Findings:** translator-specific syntax compatibility; test-only and tied to pack pipeline
9. **RustChunk relevance:** not relevant to vanilla implementation unless optional GLSL pack translation is adopted
10. **Decision:** Unnecessary; Test-only, Shader-pack-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; Vanilla 1.20.1 does not require this pack translator feature
12. **Follow-up checks:** only add to a future translator conformance suite if that subsystem is approved
13. **RustChunk implementation mapping:** future GLSL translation conformance
14. **Evidence required before adoption:** translator version matrix and known-good source fixture
15. **Completion state:** COMPLETE_STATIC

## 0492 — `crates/horizon-client-render/src/gfx/pack_post/custom_type_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `553f7969535fba3b4a84e7b5b1c13bfdcd006915`
3. **Size:** 3,416 bytes
4. **Coverage:** lines 1–77; complete fetch
5. **Purpose:** tests shader-pack custom uniform type mismatch behavior
6. **Dependencies / cross-references:** custom uniform declarations, pack property configuration and generated shader bindings
7. **Implementation / logic:** checks exact type reads configured value while mismatched type resolves to zero/default and bool conversions follow explicit rules
8. **Findings:** test-only pack contract; behavior observed for specific translator/runtime version
9. **RustChunk relevance:** good explicit type-safety/fail-closed pattern for external configuration
10. **Decision:** Adaptable; Test-only, Reference, Shader-pack-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not a Vanilla game rule; only relevant to later extension parser
12. **Follow-up checks:** test mismatched declarations, defaulting, integer/float width and bool conversion if pack layer exists
13. **RustChunk implementation mapping:** future external uniform validation tests
14. **Evidence required before adoption:** typed parser tests and hostile/malformed uniform fixtures
15. **Completion state:** COMPLETE_STATIC

## 0493 — `crates/horizon-client-render/src/gfx/pack_post/depth_copy_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `aa8f3cfdafa9ffa809961cbb67543a9d624bfbff`
3. **Size:** 11,932 bytes
4. **Coverage:** lines 1–303; complete fetch
5. **Purpose:** tests depth texture copy for Depth32Float including array-layer handling after multisample pass
6. **Dependencies / cross-references:** wgpu depth attachments, multisample resolve, Depth32Float textures, texture copy and readback
7. **Implementation / logic:** renders controlled depth samples, copies depth texture to destination, maps readback and asserts expected values for 2D and array variants
8. **Findings:** GPU-dependent fixture; API/format support depends on wgpu/backend; test code not executed
9. **RustChunk relevance:** useful exact test pattern for preserving depth data during resource copies
10. **Decision:** Adaptable; Test-only, Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; wgpu version and backend copy support differ; 1.20.1 semantics are not encoded here
12. **Follow-up checks:** verify sample count, layer index, copy aspects, alignment and mobile format support
13. **RustChunk implementation mapping:** future renderer depth-copy tests
14. **Evidence required before adoption:** target backend GPU tests, known depth fixtures and array-layer boundary checks
15. **Completion state:** COMPLETE_STATIC

## 0494 — `crates/horizon-client-render/src/gfx/pack_post/depth_test.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `57ba10f2eb8a798a80df31ec285c955e000f9fb5`
3. **Size:** 32,833 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–949; EOF
5. **Purpose:** original GPU regressions for depth textures and `depthtex0/1/2` across fragment, deferred and compute/post stages
6. **Dependencies / cross-references:** independent fixed 16×16 depth/color fixtures, pack parser, fragment/deferred/composite shader stages, terrain/water/hand draw fixtures and wgpu readback
7. **Implementation / logic:** builds synthetic pack shaders reading depth textures through different stages and world/terrain/water/hand scenes; seeds reverse-Z world depth, runs post pipeline and compares output pixels against independent expected values
8. **Findings:** source explicitly labels tests as original depth-buffer regressions with no pack assets; GPU may be absent and tests can early-return; source was inspected but not run; depth conventions and pipeline stage timing are critical
9. **RustChunk relevance:** valuable independent pixel-oracle approach for depth texture lifecycle and render-stage ordering; not production implementation
10. **Decision:** Adaptable; Test-only, Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; reverse-Z and the depth texture stage contract need to be sourced from Vanilla 1.20.1 and chosen Android backend
12. **Follow-up checks:** verify depth clear value, fragment vs deferred visibility, compute ordering, terrain/water/hand depth writes, row orientation and GPU skip reporting
13. **RustChunk implementation mapping:** future renderer depth semantics and post-stage regression suite
14. **Evidence required before adoption:** 1.20.1 depth source, CPU reference values, GPU readback and actual Android API tests
15. **Completion state:** COMPLETE_STATIC

## 0495 — `crates/horizon-client-render/src/gfx/pack_post/destination_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5252ea3588862f4e2461190efb8e05c12c5fdc7f`
3. **Size:** 20,473 bytes
4. **Coverage:** chunks 1–400 and 401–567; EOF
5. **Purpose:** tests post-processing destination routing, MRT output slots, partial writes, discard, scale and clear/flip history
6. **Dependencies / cross-references:** pack output directives, colortex ping-pong, MRT mapping, shader stage names, optional shadow targets and wgpu pixel readback
7. **Implementation / logic:** builds synthetic packs writing selected target indices; tests partial regions/discard, vertex scale, MRT and keep-main behavior across resize; checks clear=true and clear=false histories over multiple frames
8. **Findings:** test-only GPU fixture uses public shader format and probe observations; multi-target flips and partial coverage are subtle; not run
9. **RustChunk relevance:** preserve exact destination ownership, previous-side semantics and defined clear behavior in any future render graph
10. **Decision:** Adaptable; Test-only, Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; destination numbering/flip rules belong to optional shader-pack runtime, not base Vanilla rendering
12. **Follow-up checks:** test all target indices, holes, MRT attachment limits, discard, scissor/scale, resize, clear and retained-history transitions
13. **RustChunk implementation mapping:** future renderer attachment routing/clear lifecycle tests
14. **Evidence required before adoption:** CPU render-graph oracle, deterministic multi-frame GPU tests and target backend limits
15. **Completion state:** COMPLETE_STATIC

## 0496 — `crates/horizon-client-render/src/gfx/pack_post/end_fan_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4a95b67eb40bb8117809b958a8e2203bd33f1421`
3. **Size:** 6,575 bytes
4. **Coverage:** lines 1–159; complete fetch
5. **Purpose:** tests a shader-pack sky fan at the End during dragon world-fog rendering
6. **Dependencies / cross-references:** pack `gbuffers_skybasic`, End dimension/fog frame fields, colortex color/position outputs and GPU framebuffer readback
7. **Implementation / logic:** constructs synthetic sky shader writing color and vertex position, calculates expected fan-plane intersections and compares pixels; verifies no fan when dragon fog is absent
8. **Findings:** behavior is attributed to Iris 1.11.7 probe pack observations; test-only GPU requirement; does not define native Vanilla End sky
9. **RustChunk relevance:** useful pixel-geometry test approach for sky/fog composition; exact fan is pack behavior
10. **Decision:** Unnecessary; Test-only, Shader-pack-specific, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; Vanilla End sky/fog rules and boss fog geometry must come from 1.20.1 source, not the pack probe
12. **Follow-up checks:** map native End sky and dragon fog source; preserve separation between sky geometry and fog pass
13. **RustChunk implementation mapping:** future End sky/fog regression tests
14. **Evidence required before adoption:** 1.20.1 scene fixtures, analytic ray/plane oracle and GPU pixel comparisons
15. **Completion state:** COMPLETE_STATIC

## 0497 — `crates/horizon-client-render/src/gfx/pack_post/float_into_integer_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `6ef19a909c91ef29e464944d7aa9af7c1d4c0661`
3. **Size:** 2,728 bytes
4. **Coverage:** lines 1–68; complete fetch
5. **Purpose:** tests writing floating point fragment outputs into an integer render target and reading their bit patterns
6. **Dependencies / cross-references:** RGBA32UI colortex, float shader outputs, unsigned sampler and wgpu pixel readback
7. **Implementation / logic:** writes float literals to an integer buffer, samples it as uint and compares exact IEEE-754 bit patterns, while another output retains normalized color
8. **Findings:** comment records behavior measured with Iris 1.11.7 on NVIDIA 615.78.08; vendor/version-specific, test-only and not executed
9. **RustChunk relevance:** valuable warning that cross-format output conversion behavior needs measured tests; do not assume this is portable
10. **Decision:** Adaptable; Test-only, Reference, Device-specific, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not a Vanilla game behavior and not proof for Android GPU drivers
12. **Follow-up checks:** validate render target numeric formats and cross-type writes independently on selected mobile backend; prefer spec-defined behavior
13. **RustChunk implementation mapping:** future format/typed-attachment conformance tests
14. **Evidence required before adoption:** format conformance references, multiple GPU vendors and A22 readback tests
15. **Completion state:** COMPLETE_STATIC

## 0498 — `crates/horizon-client-render/src/gfx/pack_post/forced_flip_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f07e4647266800e8e9023221725a8f012a35cf3b`
3. **Size:** 3,147 bytes
4. **Coverage:** lines 1–74; complete fetch
5. **Purpose:** tests explicit shader-pack flip directives on buffers also written by same pass
6. **Dependencies / cross-references:** Iris-style `flip.<program>.<buffer>` property, ping-pong colortex, multiple composite passes and additive blending
7. **Implementation / logic:** builds a small synthetic pack that forces flips after writes, reads alternate buffer side and checks two-frame output against measured Iris 1.11.7 values
8. **Findings:** test-only measured compatibility behavior; forced flip semantics depend on exact pack runtime and double-buffer lifecycle
9. **RustChunk relevance:** useful test pattern for explicit ping-pong state transitions, but no base Vanilla use
10. **Decision:** Unnecessary; Test-only, Shader-pack-specific, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; does not define native 1.20.1 render target semantics
12. **Follow-up checks:** only port to optional pack compatibility tests with version-pinned fixtures; verify both frames and all written targets
13. **RustChunk implementation mapping:** future pack ping-pong conformance tests
14. **Evidence required before adoption:** Iris/OptiFine version matrix, CPU state model and two-frame GPU readback
15. **Completion state:** COMPLETE_STATIC

## 0499 — `crates/horizon-client-render/src/gfx/pack_post/full_outputs_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e3f4e72732a2a36dc159628b969891cd4d51bb56`
3. **Size:** 4,290 bytes
4. **Coverage:** lines 1–113; complete fetch
5. **Purpose:** tests shader inter-stage output limit handling for shadow programs while retaining water shadow rendering
6. **Dependencies / cross-references:** shadow vertex/fragment shader, GPU `max_inter_stage_shader_variables`, game terrain input and optional water patch varying
7. **Implementation / logic:** constructs shader using full available varying slots; when one extra water-patch varying cannot fit, keeps the shadow program and drops only optional patch feature; with room, retains it
8. **Findings:** specific to water-patch extension and shader-pack shadow program; test-only GPU behavior, not executed
9. **RustChunk relevance:** excellent graceful feature degradation pattern when a GPU limit blocks an optional varying
10. **Decision:** Adaptable; Test-only, Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; target renderer may have different shader stages/feature counts; water patch isn't a default Vanilla requirement
12. **Follow-up checks:** create capability-tier tests that preserve core pass and disable only optional feature rather than rejecting whole pipeline
13. **RustChunk implementation mapping:** future shader capability/fallback tests
14. **Evidence required before adoption:** A22 compiler/varying limit report, target shader tests and required-vs-optional feature policy
15. **Completion state:** COMPLETE_STATIC

## 0500 — `crates/horizon-client-render/src/gfx/pack_post/higher_shadowcolor_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `16da0bf79099e40f357d12b545c68a1218945cb1`
3. **Size:** 3,451 bytes
4. **Coverage:** lines 1–83; complete fetch
5. **Purpose:** tests extended shader-pack shadow color buffers 2–7 for write/read/clear behavior
6. **Dependencies / cross-references:** HIGHER_SHADOWCOLOR optional feature, shadowcomp render targets, texture samplers, clear-color directives and Iris 1.11.7 probe fixtures
7. **Implementation / logic:** writes to shadowcolor2/7, reads higher buffer from another shadow program, checks configured clear color and white default for untouched higher slot across two frames
8. **Findings:** requires explicit HIGHER_SHADOWCOLOR pack feature; behavior measured on Iris 1.11.7 probe packs; test-only GPU fixture not executed
9. **RustChunk relevance:** not required for Vanilla or RustChunk base shadowing; useful only as example of testing optional attachment families
10. **Decision:** Unnecessary; Test-only, Shader-pack-specific, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; higher shadowcolor target set is not vanilla 1.20.1 core API
12. **Follow-up checks:** if future pack layer exists, validate attachment count, clear defaults, slot reuse, frame persistence and unsupported feature refusal
13. **RustChunk implementation mapping:** future shader-pack shadow target compatibility tests
14. **Evidence required before adoption:** version-pinned probe fixture, GPU pixel readback and attachment-limit matrix
15. **Completion state:** COMPLETE_STATIC

## 0501 — `crates/horizon-client-render/src/android_runtime/tests/mod.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a4eef3977de5a0edfe5c86e5655000957d35d95f`
3. **Size:** 5,300 bytes
4. **Coverage:** lines 1–157; EOF
5. **Purpose:** tests Android input mode ownership, gamepad/keypad arbitration and disconnect cleanup
6. **Dependencies / cross-references:** Android runtime input, gamepad events, controller IDs, keypad settings
7. **Implementation / logic:** serial reset; asserts Touch/Controller/Auto, per-frame consumption, removal and release
8. **Findings:** test-only; inactive controller ignored and held buttons released
9. **RustChunk relevance:** acceptance cases for Android routing and stuck-button prevention
10. **Decision:** Adaptable; Test-only, Reference
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; actual Android event mapping and controller profile must match A22
12. **Follow-up checks:** test hot-plug, multiple controllers, taps between frames and keypad disable
13. **RustChunk implementation mapping:** Android input state machine/tests
14. **Evidence required before adoption:** Android instrumented tests; source tests not run
15. **Completion state:** COMPLETE_STATIC

## 0502 — `crates/horizon-client-render/src/api_context.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `561e7ecc213fbc437ef9014003bddf2ec0524229`
3. **Size:** 6,418 bytes
4. **Coverage:** lines 1–162; EOF
5. **Purpose:** adapts engine load/loop contexts into borrowed API views
6. **Dependencies / cross-references:** native load context, mod_api readers, registry, tags, settings, ItemKey
7. **Implementation / logic:** maps origin/client-server side; borrows frozen Arc-backed metadata
8. **Findings:** lifecycle owner remains engine; enum mapping exhaustive; borrowed lifetimes
9. **RustChunk relevance:** boundary between lifecycle owner and borrowed facade
10. **Decision:** Adaptable; Reference, Mod-API-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not a game rule; define RustChunk 1.20.1 contexts independently
12. **Follow-up checks:** test lifetimes, exhaustiveness, missing values, hook order
13. **RustChunk implementation mapping:** internal load-context API if extensions approved
14. **Evidence required before adoption:** lifetime/registry tests with target fixtures
15. **Completion state:** COMPLETE_STATIC

## 0503 — `crates/horizon-client-render/src/api_context/recipe_properties_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b3108231821f5268eb323f9c5ce4338884b91aec`
3. **Size:** 1,248 bytes
4. **Coverage:** lines 1–29; EOF
5. **Purpose:** tests typed item membership in loop generation
6. **Dependencies / cross-references:** LoopReader, ItemKey resolver, recipe property map
7. **Implementation / logic:** resolves item keys and asserts positive/negative/missing membership
8. **Findings:** test-only adapter contract; fixtures not run
9. **RustChunk relevance:** type-safe membership pattern if extension recipes exist
10. **Decision:** Adaptable; Test-only, Mod-API-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; recipe names/item registry rebuilt from 1.20.1
12. **Follow-up checks:** test unresolved keys, generation mismatch and reload
13. **RustChunk implementation mapping:** recipe extension facade tests
14. **Evidence required before adoption:** target item fixtures and generation tests
15. **Completion state:** COMPLETE_STATIC

## 0504 — `crates/horizon-client-render/src/assets.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `946d081b03fe9e180e7e870c2143478e8d5c8b10`
3. **Size:** 28,406 bytes
4. **Coverage:** chunks 1–400, 401–699; EOF
5. **Purpose:** loads stable block registry separately from render assets; manages sprite pixels
6. **Dependencies / cross-references:** world registry/tags, RenderAssets, models, sprite layers, LZ4, generations
7. **Implementation / logic:** validates version/tags; server skips models; render reload rebuilds visuals; handles carry generation; pixels compress after upload
8. **Findings:** stale handles rejected; corrupt decompression can become zero-filled texture
9. **RustChunk relevance:** world/render split and device-loss retention
10. **Decision:** Rewrite; Reference, Data-version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; DATA_VERSION, IDs, tags and assets are Starling 26.3-specific
12. **Follow-up checks:** cap model/texture sizes; expose decompression errors; test reload and generations
13. **RustChunk implementation mapping:** asset registry/render-resource store
14. **Evidence required before adoption:** 1.20.1 fixtures, LZ4 corruption, memory and stale-handle tests
15. **Completion state:** COMPLETE_STATIC

## 0505 — `crates/horizon-client-render/src/assets_registry_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `80b9519cab457d17a05249c71e29230e20a0d59c`
3. **Size:** 2,970 bytes
4. **Coverage:** lines 1–85; EOF
5. **Purpose:** tests registry-cache identity across equal roots/install epochs/mods
6. **Dependencies / cross-references:** Assets::load, mod platform fixtures, temp roots
7. **Implementation / logic:** checks sharing within epoch and separation after reinstall/different mods
8. **Findings:** test-only; equal paths are not registry identity
9. **RustChunk relevance:** prevents cross-mod registry leakage
10. **Decision:** Adaptable; Test-only
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; registry epochs are architecture, not Vanilla data
12. **Follow-up checks:** test concurrency and stale refs across epochs
13. **RustChunk implementation mapping:** registry cache tests
14. **Evidence required before adoption:** install-epoch and concurrent loading tests
15. **Completion state:** COMPLETE_STATIC

## 0506 — `crates/horizon-client-render/src/atlas_sources.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e69a840e136151d084f5954a91eed526defdf793`
3. **Size:** 27,691 bytes
4. **Coverage:** chunks 1–400, 401–715; EOF
5. **Purpose:** parses atlas sources into files, regions and permutations
6. **Dependencies / cross-references:** ResourceSource, atlas JSON, SpriteOrigin, unstitch and palette generation
7. **Implementation / logic:** discovers nested atlases; decodes ordered source operators
8. **Findings:** ordering matters; malformed source rejected; region bounds checked
9. **RustChunk relevance:** bounds and deterministic ordering transfer, format is versioned
10. **Decision:** Rewrite; Reference, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; source types and built-ins need 1.20.1 verification
12. **Follow-up checks:** test archives, nested atlas, malformed JSON, huge regions/overflow
13. **RustChunk implementation mapping:** 1.20.1 atlas resolver
14. **Evidence required before adoption:** target pack fixtures and adversarial region tests
15. **Completion state:** COMPLETE_STATIC

## 0507 — `crates/horizon-client-render/src/audio.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c1bea4717335c852a3008289534ae4ea91420126`
3. **Size:** 138,300 bytes
4. **Coverage:** chunks 1–400 through 3201–3457, contiguous; EOF
5. **Purpose:** sound decode/output/streaming/mixing/attenuation and Android lifecycle
6. **Dependencies / cross-references:** Ogg/Vorbis, mixer, CPAL/platform output, cache, queues, Android lifecycle
7. **Implementation / logic:** async decode; 64MiB cache; bounded retries; panning/attenuation/muffle; caps mod queues
8. **Findings:** platform-sensitive; resampling, shutdown, audio focus and reopen need tests
9. **RustChunk relevance:** audio needed for complete gameplay but can follow first frame
10. **Decision:** Rewrite; Platform-specific, High-complexity
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; sound events/curves rebuilt from 1.20.1
12. **Follow-up checks:** test malformed Ogg, cache cap, disconnect, queue overflow and audio focus
13. **RustChunk implementation mapping:** audio engine with platform adapter
14. **Evidence required before adoption:** 1.20.1 sounds and Android audio soak/tests
15. **Completion state:** COMPLETE_STATIC

## 0508 — `crates/horizon-client-render/src/auth.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `6dcab552e2f7a368026f041d6e10f3fb674a60ab`
3. **Size:** 39,783 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1014; EOF
5. **Purpose:** account token/profile/session, multiplayer join and secure-chat keys
6. **Dependencies / cross-references:** Services Discovery, HTTP, JWT, session file, profile and RSA keys
7. **Implementation / logic:** token in memory; short-lived private session file; timeout/retry and background key lookup
8. **Findings:** security-sensitive; symlink/TOCTOU and date validation need review
9. **RustChunk relevance:** needed after offline single-player for online auth
10. **Decision:** Rewrite; Security-critical, Platform-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; 1.20.1 endpoints, signatures and chat rules verified independently
12. **Follow-up checks:** audit symlinks, atomic creation, private storage, zeroization, clock and rotation
13. **RustChunk implementation mapping:** authentication/session module
14. **Evidence required before adoption:** security review, mocked auth and multiplayer integration
15. **Completion state:** COMPLETE_STATIC

## 0509 — `crates/horizon-client-render/src/autotune.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c87da975cc24278937df73792e008c762c496ff8`
3. **Size:** 11,620 bytes
4. **Coverage:** lines 1–314; EOF
5. **Purpose:** auto-selects GPU culling on sustained CPU bottleneck
6. **Dependencies / cross-references:** CPU/GPU timing feed, 240-frame medians and culling setting
7. **Implementation / logic:** trial after two CPU-bound windows; keep only on measured gain; rejection backoff
8. **Findings:** no timestamps means no decision; thresholds tuned for Starling
9. **RustChunk relevance:** measurement-driven opt-in, not transferable thresholds
10. **Decision:** Adaptable; Performance-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; A22 balance and timestamp support unknown
12. **Follow-up checks:** benchmark distance, thermals, scene changes and timing gaps
13. **RustChunk implementation mapping:** optional renderer autotuner
14. **Evidence required before adoption:** A22 controlled benchmarks and thermal soak
15. **Completion state:** COMPLETE_STATIC

## 0510 — `crates/horizon-client-render/src/ban_notice.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f915bb4bdb4ad706d3af39e1e8c80655ed84ee7e`
3. **Size:** 15,603 bytes
4. **Coverage:** chunks 1–250, 251–407; EOF
5. **Purpose:** decodes multiplayer service account/profile action notices
6. **Dependencies / cross-references:** service payload, profile UUID, multiplayer/name/skin actions
7. **Implementation / logic:** maps recognized actions to notice variants with fallback
8. **Findings:** remote schema changes; unknown actions must not mislead
9. **RustChunk relevance:** only needed for online account integration
10. **Decision:** Rewrite; Service-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not needed offline; response schema must be current
12. **Follow-up checks:** test unknown/malformed actions, expiry and localization
13. **RustChunk implementation mapping:** account policy notice adapter
14. **Evidence required before adoption:** mock service payload/UI localization tests
15. **Completion state:** COMPLETE_STATIC

## 0511 — `crates/horizon-client-render/src/bidi.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `42f7d2154c94c10fe025851e430dcec685c57144`
3. **Size:** 12,738 bytes
4. **Coverage:** lines 1–321; EOF
5. **Purpose:** Arabic shaping and bidirectional Unicode reordering
6. **Dependencies / cross-references:** ICU bidi/shaping, mirror table, glyph style/origin and joining maps
7. **Implementation / logic:** contextual forms, ligatures, bidi levels and paired punctuation mirroring
8. **Findings:** Persian extension coverage and ICU/ZWJ behavior are versioned
9. **RustChunk relevance:** text correctness is core for localized UI
10. **Decision:** Rewrite; Localization-critical
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; 1.20.1 font/Unicode stack must be pinned
12. **Follow-up checks:** test Persian, combining, ZWJ/ZWNJ, RTL/LTR and UTF-16
13. **RustChunk implementation mapping:** text shaping adapter
14. **Evidence required before adoption:** Unicode conformance and target font/layout fixtures
15. **Completion state:** COMPLETE_STATIC

## 0512 — `crates/horizon-client-render/src/bidi/sequence.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `74112027e3ec8b3efc363ab691149f6d1967d973`
3. **Size:** 1,594 bytes
4. **Coverage:** lines 1–44; EOF
5. **Purpose:** maps visual text to styled UTF-16 source ranges
6. **Dependencies / cross-references:** bidi output, Style spans and source offsets
7. **Implementation / logic:** stores reordered chars with original source ranges
8. **Findings:** ligatures change count; offsets are not bytes/scalars
9. **RustChunk relevance:** useful source-to-visual mapping
10. **Decision:** Adaptable; Reference
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; target text offset rules must be chosen
12. **Follow-up checks:** test surrogate pairs, graphemes, styles and reordered selection
13. **RustChunk implementation mapping:** text layout source map
14. **Evidence required before adoption:** Unicode edge and selection tests
15. **Completion state:** COMPLETE_STATIC

## 0513 — `crates/horizon-client-render/src/bidi/sequence_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2eb5aeaa148344f0ab5c4d4b4e3da383ca1d5481`
3. **Size:** 2,075 bytes
4. **Coverage:** lines 1–63; EOF
5. **Purpose:** tests visual sequence source-index/style behavior
6. **Dependencies / cross-references:** sequence map, Unicode reorder and ligature fixtures
7. **Implementation / logic:** checks visible chars retain source ranges/style across reorder
8. **Findings:** test-only; ICU fixtures not run
9. **RustChunk relevance:** reusable shaping regression structure
10. **Decision:** Adaptable; Test-only
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not proof for target Unicode/ICU
12. **Follow-up checks:** add Persian, emoji and combining marks
13. **RustChunk implementation mapping:** text mapping tests
14. **Evidence required before adoption:** pinned Unicode and font fixtures
15. **Completion state:** COMPLETE_STATIC

## 0514 — `crates/horizon-client-render/src/biome.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8889d6f5b16c37525727ce85061420010303a871`
3. **Size:** 50,218 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1200, 1201–1264; EOF
5. **Purpose:** loads biome data/effects, runtime IDs and color maps
6. **Dependencies / cross-references:** biome JSON, registry, climate/effects, spawns, PNG color maps
7. **Implementation / logic:** preserves built-ins, missing-biome entries, deterministic insertion, refuses destructive save at ID exhaustion
8. **Findings:** data version matters; PNG dimensions/parser need validation
9. **RustChunk relevance:** biomes affect terrain, tint, weather and spawns
10. **Decision:** Rewrite; Core, Data-critical
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; IDs/effects/climate from 1.20.1
12. **Follow-up checks:** test migration, malformed PNG/JSON, spawn weights and save exhaustion
13. **RustChunk implementation mapping:** biome registry/tint provider
14. **Evidence required before adoption:** 1.20.1 biome dataset, migration and malformed asset tests
15. **Completion state:** COMPLETE_STATIC

## 0515 — `crates/horizon-client-render/src/block_edit.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `57382c21a70209f1703c5c4466041c157a6a62bc`
3. **Size:** 11,617 bytes
4. **Coverage:** lines 1–307; EOF
5. **Purpose:** bulk block edits grouped by section/chunk
6. **Dependencies / cross-references:** World sections, state IDs, heightmaps, lighting dirtiness
7. **Implementation / logic:** groups writes by section and flags remesh/lighting once
8. **Findings:** bypasses some World::set effects; preserve events/neighbors/fluids/entities
9. **RustChunk relevance:** editor optimization, not default placement
10. **Decision:** Adaptable; Reference
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; world/chunk layout must match 1.20.1
12. **Follow-up checks:** compare canonical mutation effects; test fluids, neighbors, negative coords
13. **RustChunk implementation mapping:** bulk-edit API separate from gameplay
14. **Evidence required before adoption:** mutation parity tests
15. **Completion state:** COMPLETE_STATIC

## 0516 — `crates/horizon-client-render/src/block_entities.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `be9fe5481a46bb614c517cd3e162fd346acf2f02`
3. **Size:** 54,142 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1200, 1201–1392; EOF
5. **Purpose:** owns block entity lifecycle, tick queues, attachments and piston payloads
6. **Dependencies / cross-references:** World/chunks, entities, ticker phases, generation leases and attachment observers
7. **Implementation / logic:** tracks ticker states; generation tokens reject ABA; transactions retire attachments and carry piston payloads
8. **Findings:** async unload/callbacks make generation and lock order critical
9. **RustChunk relevance:** authoritative world lifecycle architecture
10. **Decision:** Rewrite; Core, Concurrency-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; types/ticker order/attachments rebuilt from 1.20.1
12. **Follow-up checks:** stress unload, ID reuse, lock order, generations, piston rollback/save
13. **RustChunk implementation mapping:** block entity store with generation handles
14. **Evidence required before adoption:** 1.20.1 fixtures, race/ABA and save/load tests
15. **Completion state:** COMPLETE_STATIC

## 0517 — `crates/horizon-client-render/src/block_entities/attachment_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `084af68bcd570801c61a61533e38c1d328c70007`
3. **Size:** 8,492 bytes
4. **Coverage:** lines 1–236; EOF
5. **Purpose:** tests attachment replacement/removal and observer retirement
6. **Dependencies / cross-references:** attachment map/scopes, observer index and guard lifetime
7. **Implementation / logic:** checks transfer ownership, replacement retirement, observer cleanup and unlocked callbacks
8. **Findings:** test-only invariants; not run
9. **RustChunk relevance:** component-store lifecycle tests
10. **Decision:** Adaptable; Test-only
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; attachment API is Starling extension, not Vanilla
12. **Follow-up checks:** test observer removal and concurrent replacement/read
13. **RustChunk implementation mapping:** block entity attachment tests
14. **Evidence required before adoption:** observer stress/concurrency tests
15. **Completion state:** COMPLETE_STATIC

## 0518 — `crates/horizon-client-render/src/block_entities/carry.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9ef054373bb3cc9a70c7a1f8393a62df4f5b6182`
3. **Size:** 5,963 bytes
4. **Coverage:** lines 1–157; EOF
5. **Purpose:** moves block entity plus attached data when piston carries holder
6. **Dependencies / cross-references:** entity map, piston movement, attachment ownership, ticker registration
7. **Implementation / logic:** detaches old, transfers one owner, rebinds destination and restores ticks
8. **Findings:** rollback and one-owner invariants critical
9. **RustChunk relevance:** piston movement is vanilla; transaction needs target port
10. **Decision:** Rewrite; Core, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; compare carry/retract to 1.20.1
12. **Follow-up checks:** test failed destination, unload, collision, duplicate position and rollback
13. **RustChunk implementation mapping:** piston/entity transaction logic
14. **Evidence required before adoption:** 1.20.1 parity and single-owner tests
15. **Completion state:** COMPLETE_STATIC

## 0519 — `crates/horizon-client-render/src/block_entities/lease_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `085aa49c53a0e51144c1bc8a471917bac45c9cdf`
3. **Size:** 5,296 bytes
4. **Coverage:** lines 1–146; EOF
5. **Purpose:** tests stale/foreign entity lease rejection and ABA protection
6. **Dependencies / cross-references:** lease generations, block entity store, remove/clear/unload
7. **Implementation / logic:** old leases fail after removal/reuse; wrong-store leases rejected
8. **Findings:** test-only critical identity safety; not run
9. **RustChunk relevance:** generation handles are anti-ABA pattern
10. **Decision:** Adaptable; Test-only
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; target handle API may differ
12. **Follow-up checks:** test generation wrap and concurrent unload
13. **RustChunk implementation mapping:** world handle tests
14. **Evidence required before adoption:** ABA/concurrency tests
15. **Completion state:** COMPLETE_STATIC

## 0520 — `crates/horizon-client-render/src/block_entities/on_load_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ed2a114fb139087f23f231d821850af661715b83`
3. **Size:** 2,352 bytes
4. **Coverage:** lines 1–60; EOF
5. **Purpose:** tests generation-aware block entity on-load batching
6. **Dependencies / cross-references:** chunk load queue, generation tokens, listeners
7. **Implementation / logic:** skips stale/no-listener entries, counts stale against cap, defers newly queued work
8. **Findings:** test-only queue order/fairness contract
9. **RustChunk relevance:** bounded post-load/reentrancy protection
10. **Decision:** Adaptable; Test-only
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; target chunk event order must match 1.20.1
12. **Follow-up checks:** test mass loads, starvation, listener removal and reentrancy
13. **RustChunk implementation mapping:** on-load queue tests
14. **Evidence required before adoption:** deterministic cap/order tests
15. **Completion state:** COMPLETE_STATIC

## 0521 — `crates/horizon-client-render/src/block_entity_anim.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2a4c0513697c32dab816ad92db2d56a27db9a517`
3. **Size:** 36,288 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1050; EOF
5. **Purpose:** tracks animated block entity states
6. **Dependencies / cross-references:** chest, book, shulker, bell, conduit, skull, pot, gateway and RNG
7. **Implementation / logic:** per-position ticks, interpolation, ticker classification and gateway timing
8. **Findings:** later copper variants; Java Random ordering is parity-sensitive
9. **RustChunk relevance:** needed for faithful entity rendering
10. **Decision:** Rewrite; Core, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; animation inventory limited to 1.20.1
12. **Follow-up checks:** verify ticker order, partial tick, Random calls and unload cleanup
13. **RustChunk implementation mapping:** block entity animation state machine
14. **Evidence required before adoption:** 1.20.1 animation fixtures and geometry tests
15. **Completion state:** COMPLETE_STATIC

## 0522 — `crates/horizon-client-render/src/block_entity_cem.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4a87143d10548cdd4ae69341f801260630737bc4`
3. **Size:** 26,547 bytes
4. **Coverage:** chunks 1–400, 401–644; EOF
5. **Purpose:** OptiFine/EMF custom block entity models from .jem
6. **Dependencies / cross-references:** CEM parser, ResourceSource, ModelPart trees and texture overrides
7. **Implementation / logic:** parses files, maps parts and replaces/joins boxes
8. **Findings:** extension-only third-party conventions; no animation
9. **RustChunk relevance:** not needed for no-loader Vanilla
10. **Decision:** Unnecessary; Optional-future, Third-party-format
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; .jem is not Vanilla 1.20.1 core format
12. **Follow-up checks:** exclude from base; if approved cap depth/parts and review license
13. **RustChunk implementation mapping:** isolated CEM adapter
14. **Evidence required before adoption:** approval, license review and malformed-model tests
15. **Completion state:** COMPLETE_STATIC

## 0523 — `crates/horizon-client-render/src/block_entity_render.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d7fde20aa6a29132ad4c240c76bc9533d6e5b586`
3. **Size:** 186,713 bytes
4. **Coverage:** chunks 1–400 through 4801–4950, contiguous; EOF
5. **Purpose:** renders block entities/signs/portals/beams with static geometry cache
6. **Dependencies / cross-references:** baked model JSON, registry, world/tick, font/bidi, atlas/emissive and section snapshots
7. **Implementation / logic:** classifies states; transforms vertices; caches settled geometry by section revision/atlas with 4096-entry cap; keeps dynamic models uncached
8. **Findings:** 26.3 additions and pack paths; model parsing/cache bytes need limits
9. **RustChunk relevance:** CPU geometry/section cache/animation split is useful
10. **Decision:** Rewrite; Core, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; models/types/animation/render IDs are Starling 26.3
12. **Follow-up checks:** budget model/cache; test atlas reload, stale jobs, unload, negative coords and chest pairing
13. **RustChunk implementation mapping:** 1.20.1 block entity renderer with optional section cache
14. **Evidence required before adoption:** target fixtures, direct/cache parity, memory caps and Android profiling
15. **Completion state:** COMPLETE_STATIC

## 0524 — `crates/horizon-client-render/src/block_entity_render_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `eeb319b97a912e1afeb74b55fc8d2dcdf3eda0ec`
3. **Size:** 52,959 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1200, 1201–1570; EOF
5. **Purpose:** tests direct/cached entity parity and dynamic transitions
6. **Dependencies / cross-references:** renderer, CPU direct oracle, atlas revisions, animation callbacks and optional GPU fixtures
7. **Implementation / logic:** covers local section caches, chests, shulkers, bells, pots, banners, signs and portal culling
8. **Findings:** test-only; GPU/prepared cases not executed; some 26.3-only
9. **RustChunk relevance:** direct renderer oracle is a strong pattern
10. **Decision:** Adaptable; Test-only, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; fixtures regenerated for 1.20.1; separate CEM/mod cases
12. **Follow-up checks:** port core block entities and split CPU/GPU tests
13. **RustChunk implementation mapping:** renderer regression suite
14. **Evidence required before adoption:** 1.20.1 CPU oracle, Android GPU readback and cache stress
15. **Completion state:** COMPLETE_STATIC

## 0525 — `crates/horizon-client-render/src/block_sprites.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `90563d83fca1ae77227a7e812bb1beae4b4fc445`
3. **Size:** 18,026 bytes
4. **Coverage:** chunks 1–400, 401–432; EOF
5. **Purpose:** resolves blockstate model faces into sprite/tint/UV/transparency
6. **Dependencies / cross-references:** blockstate variants, model catalog, registry, atlas and fluid textures
7. **Implementation / logic:** builds directional faces, applies overlays/transforms, resolves texture layers and records properties
8. **Findings:** UV semantics versioned; prepared fixture ignored; graph/texture dimensions need bounds
9. **RustChunk relevance:** core mesher input; catalog/schema target-derived
10. **Decision:** Rewrite; Core, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; Starling state/model IDs are not 1.20.1 truth
12. **Follow-up checks:** verify target transforms, multipart, cullface, tint, blend, fluid and missing texture
13. **RustChunk implementation mapping:** 1.20.1 block sprite lookup
14. **Evidence required before adoption:** authoritative assets, UV fixtures and rotation/GPU sampling tests
15. **Completion state:** COMPLETE_STATIC

## 0526 — `crates/horizon-client-render/src/block_states.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `fa3212e8350d6a05943e8349e82f899dd25cdfe9`
3. **Size:** 9,946 bytes
4. **Coverage:** lines 1–247; EOF
5. **Purpose:** exposes immutable facts and visual sprite data for each block state to worker-thread clients
6. **Dependencies / cross-references:** BlockFacts, BlockCollisionRegistry, BlockStateId, FluidState, WorkerContext, BlockSprites and sprite texture layers
7. **Implementation / logic:** copies registry facts by state ID, computes fluid/waterlogged/emission/outline/map color/collision flags, retains worker context and resolves per-state sprites/textures
8. **Findings:** snapshot is Send+Sync and independent of mutable game tables, but IDs/facts remain version-bound; sprite split/index arithmetic and resource generation need consistency
9. **RustChunk relevance:** useful read-only snapshot for async renderer/map tooling; not a replacement for authoritative world state
10. **Decision:** Adaptable; Reference, Version-specific; retain snapshot/lifetime pattern, rebuild fact schema
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; state IDs, block names, map colors, render shapes and fluid facts must come from 1.20.1
12. **Follow-up checks:** test stale snapshot after resource reload, state count/ID bounds, split overflow, missing sprites and worker lifetime
13. **RustChunk implementation mapping:** read-only block-state snapshot for renderer workers and diagnostics
14. **Evidence required before adoption:** 1.20.1 registry fixtures, reload-generation tests, texture index bounds and equality with authoritative state facts
15. **Completion state:** COMPLETE_STATIC

## 0527 — `crates/horizon-client-render/src/bluemap.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b1afc89211f67e214f2cd2884a56a73a593e4029`
3. **Size:** 81,429 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1200, 1201–1600, 1601–2000, 2001–2109; EOF
5. **Purpose:** integrates remote BlueMap tiles into far-terrain visualization with memory/disk cache and a worker queue
6. **Dependencies / cross-references:** BlueMap web settings and tile endpoints, PNG decoder, per-world/server cache, map palette, LOD widths, queue/backoff and chunk renderer
7. **Implementation / logic:** samples cached tile images into height/color/light columns, selects reduced LOD by distance, queues bounded misses, batches changed areas and prunes old disk tiles; server chunk geometry remains the primary path
8. **Findings:** optional third-party map integration; remote PNG/JSON and storage need hard limits; cache invalidation, retry/backoff and map/server identity must not mix worlds
9. **RustChunk relevance:** not needed for basic Vanilla gameplay; bounded cache, LOD fallback and non-authoritative map overlay are useful patterns
10. **Decision:** Unnecessary for initial Vanilla milestone; Optional-future, External-service, High-complexity
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; BlueMap API/tile schema is not part of Vanilla 1.20.1 and can change independently
12. **Follow-up checks:** bound HTTP response, decoded image dimensions, total disk/RAM and queue; validate map identity, paths and stale cache on server/world changes
13. **RustChunk implementation mapping:** future optional external map overlay, isolated from authoritative terrain/chunk state
14. **Evidence required before adoption:** explicit feature approval, URL/SSRF review, hostile image tests, cache-budget tests and A22 performance profiling
15. **Completion state:** COMPLETE_STATIC

## 0528 — `crates/horizon-client-render/src/bluemap_detect.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `fc0390b8f7b0068db3531174e3f967733dfe6eb5`
3. **Size:** 15,990 bytes
4. **Coverage:** chunks 1–400, 401–452; EOF
5. **Purpose:** auto-detects a server's BlueMap web app through conservative address probes and remembers results
6. **Dependencies / cross-references:** BlueMap settings.json, server address/port, URL candidate builder, 4-second probe timeout, 256 KiB response cap, per-server detected.txt cache
7. **Implementation / logic:** only active when auto-detect is enabled; prefers player-specified map; probes a small ordered list of host/map addresses with 500 ms spacing; caches negative result 24 h and found result 7 days
8. **Findings:** external HTTP(S) requests from user-controlled server hostname create SSRF/privacy surface; shared-host rules reduce but do not eliminate risk; plain HTTP used for IP literals
9. **RustChunk relevance:** no role in Vanilla core; illustrates opt-in, bounded probing and cache TTL
10. **Decision:** Unnecessary for initial milestone; Optional-future, External-network, Security-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; BlueMap detection is not a Minecraft protocol requirement
12. **Follow-up checks:** restrict private/link-local/loopback targets and redirects, validate DNS rebinding, cap response/time and avoid cross-server remembered URL reuse
13. **RustChunk implementation mapping:** optional external service discovery module
14. **Evidence required before adoption:** security review, network sandbox tests, redirect/DNS-rebind cases, timeout and cache-expiry tests
15. **Completion state:** COMPLETE_STATIC

## 0529 — `crates/horizon-client-render/src/border.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d9d767a1d40002e28054a5da31b4f48da4af3792`
3. **Size:** 1,217 bytes
4. **Coverage:** lines 1–35; EOF
5. **Purpose:** WGSL shader for scrolling/tinted world-border forcefield wall
6. **Dependencies / cross-references:** BorderRenderState/BorderTransforms from border_render.rs, camera view-projection, forcefield texture and sampler
7. **Implementation / logic:** camera-relative vertex transform adds model offset and common texture translation; fragment samples forcefield, discards zero alpha and multiplies border status tint
8. **Findings:** very small shader; exact blend/depth/pipeline state is supplied by paired renderer and must match border pass
9. **RustChunk relevance:** world border is visible Vanilla behavior; shader is straightforward but must be integrated with target pipeline
10. **Decision:** Rewrite required; Core rendering, Version-specific pipeline state
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; shader binding layout and entry points are Starling-specific even though the visual concept exists in 1.20.1
12. **Follow-up checks:** verify binding ABI, texture sampling, scrolling, alpha discard, depth/blend and color-space output
13. **RustChunk implementation mapping:** world-border render shader
14. **Evidence required before adoption:** 1.20.1 border reference screenshots and GPU image parity on Android
15. **Completion state:** COMPLETE_STATIC

## 0530 — `crates/horizon-client-render/src/border_render.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ff3e7c8b3b611ac76c21bfc26a52de2d8ead2794`
3. **Size:** 9,875 bytes
4. **Coverage:** lines 1–289; EOF
5. **Purpose:** calculates world-border fade/color, nearest side order and cached wall geometry
6. **Dependencies / cross-references:** WorldBorder interpolation/status, camera position, render distance, Java-compatible floating compare, 16-vertex wall buffer and texture transform
7. **Implementation / logic:** extracts interpolated bounds and alpha^4 fade; stable-sorts four sides by distance; rebuilds four wall quads only when bounds change; updates camera/model/texture transforms per frame
8. **Findings:** pure CPU state is separated from GPU for parity tests; Java Double.compare/NaN ordering and floor/ceil edge cases are intentional; cache invalidation must include resource reload
9. **RustChunk relevance:** directly relevant Vanilla client behavior and a good CPU/GPU separation design
10. **Decision:** Primary Rewrite required; Qualifiers Core, Version-specific, Floating-point parity-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; exact world border movement, warning distance, status colors and interpolation must match 1.20.1
12. **Follow-up checks:** test NaN/infinity, camera on border, negative coordinates, bounds change, texture reload and vertex parity
13. **RustChunk implementation mapping:** world-border state extraction and static geometry cache
14. **Evidence required before adoption:** 1.20.1 reference-source comparison, deterministic CPU fixtures and Android pixel tests
15. **Completion state:** COMPLETE_STATIC

## 0531 — `crates/horizon-client-render/src/breaking.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ba056ab17b993e350069807105b3c5a39bed2084`
3. **Size:** 7,360 bytes
4. **Coverage:** lines 1–203; EOF
5. **Purpose:** projects baked block/model faces into destroy-stage crack decal geometry
6. **Dependencies / cross-references:** BakedModel faces/cull groups, Direction, JOML-compatible quaternion math, mesh Vertex and per-stage atlas UV
7. **Implementation / logic:** projects model-space positions into face-oriented decal UVs; packs two normalized UV coordinates into light bytes; preserves all six cull groups plus unculled faces; handles block-entity quads similarly
8. **Findings:** UV projection is sensitive to face orientation, non-cube geometry and float rounding; stage source is encoded through a field otherwise used as light
9. **RustChunk relevance:** block-breaking overlay is core gameplay; keep exact target UV geometry and use tests as parity oracle
10. **Decision:** Primary Rewrite required; Qualifiers Core, Version-specific, Geometry-parity-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; destroy-stage sprite coordinates and shader vertex ABI must derive from 1.20.1
12. **Follow-up checks:** test slabs, stairs, rotated models, translucent faces, block entities, all six directions and UV round-trip
13. **RustChunk implementation mapping:** block-breaking overlay geometry
14. **Evidence required before adoption:** 1.20.1 baked-model fixtures, CPU vertex oracle and GPU pixel parity
15. **Completion state:** COMPLETE_STATIC

## 0532 — `crates/horizon-client-render/src/brewing.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `3feaf1c4ceb61b81ba50e1c8d061d1bb09c8bd22`
3. **Size:** 40,672 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1017; EOF
5. **Purpose:** implements potion/effect registries, potion contents, colors/tooltips and brewing-stand ticking
6. **Dependencies / cross-references:** Potion/effect tables, ItemStack/Items, data-pack brewing recipes, providers, NBT tags, BrewingStand and remainder callbacks
7. **Implementation / logic:** resolves potion/custom effects, names/colors/durations; loads brewing recipe definitions; matches reagent/input; consumes fuel, advances brew time, transforms bottles and drops remainders
8. **Findings:** tables and effect list include newer content; recipe data shape and custom provider semantics need source verification; amplifier/duration parsing and unknown effects need safe bounds
9. **RustChunk relevance:** potions and brewing are core gameplay, but this implementation blends registry, UI and server-tick logic and must be split/rebuilt for 1.20.1
10. **Decision:** Primary Rewrite required; Qualifiers Core, Data-version-specific, Simulation-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; potion/effect registry and brewing rules differ by version; verify whether this brewing recipe format exists in 1.20.1 before adoption
12. **Follow-up checks:** compare all potion IDs/colors/effect flags, brewing inputs/reagents/fuel/remainders, tick counts, custom effects and NBT round-trip to 1.20.1
13. **RustChunk implementation mapping:** potion/effect data layer and brewing-stand simulation
14. **Evidence required before adoption:** authoritative 1.20.1 registry/recipe fixtures, deterministic tick tests, NBT round-trip and edge-case item remainder tests
15. **Completion state:** COMPLETE_STATIC

## 0533 — `crates/horizon-client-render/src/carrier_fences.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `1150992c354a4d059689a005d5768be712f7598d`
3. **Size:** 3,040 bytes
4. **Coverage:** lines 1–84; EOF
5. **Purpose:** locks world cells and carrier identities while a transactional carrier transfer is prepared/committed
6. **Dependencies / cross-references:** world positions, carrier UUIDs, piston/container/edit/mod write gates and transfer recovery
7. **Implementation / logic:** tracks cell/carrier lock sets; blocks piston movement touching locked cells; after post-prepare failure marks world transfer-broken and refuses further transfers until reopen
8. **Findings:** issue-specific carrier-transfer feature, not normal Vanilla behavior; fail-closed recovery is important, but fence release and crash recovery must be atomic
9. **RustChunk relevance:** not required for base Vanilla; transferable transaction/fence safety for a future extension
10. **Decision:** Unnecessary for initial Vanilla milestone; Optional-future, Concurrency-sensitive, Extension-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; carrier transfer/fences are project extension behavior and not a 1.20.1 base game rule
12. **Follow-up checks:** review durable intent log, fence cleanup, world-open recovery, lock ordering and overflow/4096 retention paths
13. **RustChunk implementation mapping:** future transactional carrier/structure transfer feature
14. **Evidence required before adoption:** failure-injection tests at every phase, crash/reopen recovery, lock contention and save consistency
15. **Completion state:** COMPLETE_STATIC

## 0534 — `crates/horizon-client-render/src/chat.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a5644f897e01d2f1d900bbb94ae6bc282a21071b`
3. **Size:** 90,227 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1200, 1201–1600, 1601–2000, 2001–2403; EOF
5. **Purpose:** implements chat screen/editor, message history/filtering, command suggestions and server completion lifecycle
6. **Dependencies / cross-references:** ChatVisibility, signed/filtered messages, command parser, UTF-16 offsets, suggestion provider/server request IDs, history and UI input state
7. **Implementation / logic:** maintains bounded sent history and drafts; handles local completions and generation-tagged server replies; normalizes command input to Java UTF-16 length rules; delays removal/replacement of signed messages and supports filtered display
8. **Findings:** UTF-16 vs UTF-8 byte mapping is critical; stale server suggestion response must not overwrite newer input; signed-chat deletion/filter semantics are protocol-sensitive; file includes 26.3-specific APIs
9. **RustChunk relevance:** chat and command UI are important but must match exact 1.20.1 packet and client behavior
10. **Decision:** Primary Rewrite required; Qualifiers Core, Protocol-sensitive, Unicode-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; chat signing/filtering, command tree and suggestion packet semantics must be checked against Vanilla 1.20.1
12. **Follow-up checks:** test UTF-16 surrogate pairs, rapid typing/out-of-order responses, message deletion, signed/filtered visibility, history and 256-unit boundary
13. **RustChunk implementation mapping:** chat UI/model and command suggestion coordinator
14. **Evidence required before adoption:** 1.20.1 protocol fixtures, server integration, Unicode property tests and UI behavior parity
15. **Completion state:** COMPLETE_STATIC

## 0535 — `crates/horizon-client-render/src/chat_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `de5a9a455910d72c7be456dff13d37fbd85b1df4`
3. **Size:** 53,041 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1200, 1201–1421; EOF
5. **Purpose:** tests chat/editor, server suggestion, history, message filtering and scrolling behavior
6. **Dependencies / cross-references:** ChatScreen/editor state, suggestion source/request IDs, UTF-16 mapping, ChatVisibility and filtered/signature messages
7. **Implementation / logic:** tests draft/history, local-vs-server completion, delayed/obsolete responses, UTF-16 boundaries, filter masking, deletion, double-click and scroll anchors
8. **Findings:** test-only; some expectations and UI interactions reflect Starling 26.3; no tests executed in this audit
9. **RustChunk relevance:** strong acceptance-test inventory for a chat/command port
10. **Decision:** Adaptable; Test-only, Protocol-sensitive, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; expected packet/data and component structures need 1.20.1 fixtures
12. **Follow-up checks:** separate CPU state tests from UI/packet integration, include Persian/emoji and out-of-order network response tests
13. **RustChunk implementation mapping:** chat regression suite
14. **Evidence required before adoption:** 1.20.1 protocol fixtures, Unicode property tests and Android UI automation
15. **Completion state:** COMPLETE_STATIC

## 0536 — `crates/horizon-client-render/src/chunk/block_entity.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0d534bf4fb14b7f2620c0dc86b8e6e3585b14ee3`
3. **Size:** 21,863 bytes
4. **Coverage:** chunks 1–400, 401–601; EOF
5. **Purpose:** defines chunk block-entity data records and NBT-related types used by chunk storage
6. **Dependencies / cross-references:** block entity registry IDs, block positions/state, NBT payloads, chunk serialization and item stacks
7. **Implementation / logic:** models typed block entity variants and common persisted fields for chunk save/load and client render
8. **Findings:** variant list contains later block types/features beyond 1.20.1; serialized keys and defaults are version-dependent
9. **RustChunk relevance:** authoritative chunk/block entity data is core, but schema must be narrowed to 1.20.1
10. **Decision:** Primary Rewrite required; Qualifiers Core, Data-version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; do not carry Starling 26.3 variant list or field names directly into 1.20.1
12. **Follow-up checks:** compare every entity ID/field/default to 1.20.1 NBT and packet sources; unknown IDs must be preserved or safely handled per protocol
13. **RustChunk implementation mapping:** 1.20.1 chunk block-entity schema
14. **Evidence required before adoption:** version-pinned NBT fixtures, save/load round-trip and unknown-ID migration tests
15. **Completion state:** COMPLETE_STATIC

## 0537 — `crates/horizon-client-render/src/chunk/block_entity/mod_models.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `104e3e666703197f93b6f8785d697ccc973e913d`
3. **Size:** 10,252 bytes
4. **Coverage:** lines 1–256; EOF
5. **Purpose:** provides mod block entity field storage with immutable type identity and revision tracking
6. **Dependencies / cross-references:** ModBlockEntity, ModBlockEntityFields, numeric type registry, runtime identity allocator and one-shot client update fields
7. **Implementation / logic:** every DerefMut advances per-entity revision; immutable string/numeric type ID resolved at creation; clone gets new identity; update tag only increments on changed values; one-shot client fields live separately and drop with entity
8. **Findings:** extension-only; revision-on-any-mut access may over-invalidate; wraparound/overflow and one-shot field ownership are key; not Vanilla storage model
9. **RustChunk relevance:** not needed for no-loader Vanilla; revision identity pattern can inform internal cache invalidation
10. **Decision:** Unnecessary for initial milestone; Optional-future, Mod-API-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; numeric mod type IDs and update field channel are Starling extension protocol
12. **Follow-up checks:** test revision overflow, clone identity, callback snapshots, tag merge, drop/unload and concurrent update fields
13. **RustChunk implementation mapping:** future optional mod block-entity data adapter
14. **Evidence required before adoption:** mod API approval, identity/revision stress tests and packet/lifecycle tests
15. **Completion state:** COMPLETE_STATIC

## 0538 — `crates/horizon-client-render/src/cit.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e208e8c8ff0f044b834e0b84a8521208417bf5ad`
3. **Size:** 31,970 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–853; EOF
5. **Purpose:** implements OptiFine CIT rule parsing and item-stack matching for custom textures/models
6. **Dependencies / cross-references:** CIT property files, ItemStack/NBT/enchantments/damage/name/hand, item tags, resource source and rule cache
7. **Implementation / logic:** loads rules, evaluates item/enchantment/damage/hand/name predicates and resolves matching texture/model overrides with priority and fallback
8. **Findings:** third-party CIT grammar and item/component schema are versioned; regex and NBT inputs need bounded complexity; not Vanilla core
9. **RustChunk relevance:** only useful if OptiFine-like compatibility is separately approved
10. **Decision:** Unnecessary for initial Vanilla milestone; Optional-future, Third-party-format, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; 1.20.1 item component data and any CIT grammar must be independently specified
12. **Follow-up checks:** bound rule count, regex time, property file/stack NBT size, path access and matching cache invalidation
13. **RustChunk implementation mapping:** isolated CIT compatibility module
14. **Evidence required before adoption:** explicit feature approval, format/license audit, adversarial regex/NBT and version-pinned fixtures
15. **Completion state:** COMPLETE_STATIC

## 0539 — `crates/horizon-client-render/src/cit_armor.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4fd382248f00f162b0ffececb35cc247e097ffdd`
3. **Size:** 12,334 bytes
4. **Coverage:** lines 1–319; EOF
5. **Purpose:** applies CIT texture rules to armor/elytra and equipment layer names
6. **Dependencies / cross-references:** CIT rules, armor item stacks, equipment layer paths, elytra/cape overrides and renderer texture selection
7. **Implementation / logic:** maps custom CIT armor texture names to armor layers and special elytra assets; resolves per-item overrides
8. **Findings:** asset naming and armor layer model changed across game versions; third-party OptiFine conventions
9. **RustChunk relevance:** not required in Vanilla first milestone
10. **Decision:** Unnecessary; Optional-future, Third-party-format, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; armor/equipment render assets must use 1.20.1 names and models
12. **Follow-up checks:** compare all armor/elytra layers with 1.20.1 and validate resource path/case behavior
13. **RustChunk implementation mapping:** optional CIT armor adapter
14. **Evidence required before adoption:** target resource fixtures and explicit format/license approval
15. **Completion state:** COMPLETE_STATIC

## 0540 — `crates/horizon-client-render/src/cit_assets.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `557d6666c8828612e351a38fa7cdfd5c73915850`
3. **Size:** 13,538 bytes
4. **Coverage:** lines 1–344; EOF
5. **Purpose:** resolves and loads CIT model/texture assets from resource roots while enforcing asset path rules
6. **Dependencies / cross-references:** CIT namespace, ResourceSource, model JSON, parent resolution and texture sprite loader
7. **Implementation / logic:** reserves a namespace, resolves relative model parents with max depth 16, creates sprites and validates names/paths
8. **Findings:** third-party model references need depth/count/image-size caps; resource path containment must hold after normalization/symlink resolution
9. **RustChunk relevance:** path containment and bounded model recursion are generally reusable; full CIT loader is optional
10. **Decision:** Adaptable; Reference, Security-sensitive, Third-party-format
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; format and item model data do not define Vanilla 1.20.1 core assets
12. **Follow-up checks:** test traversal, symlink escape, parent cycles/depth, huge textures, duplicate IDs and missing parents
13. **RustChunk implementation mapping:** future optional resource-pack model resolver
14. **Evidence required before adoption:** adversarial path tests, recursion budget and image decompression caps
15. **Completion state:** COMPLETE_STATIC

## 0541 — `crates/horizon-client-render/src/cit_glint.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2b88f647618d483e7ab301da81a409d0faef3956`
3. **Size:** 16,139 bytes
4. **Coverage:** lines 1–398; EOF
5. **Purpose:** builds custom CIT enchantment glint layers from matched rules
6. **Dependencies / cross-references:** CIT rules, enchantment IDs, item stacks, hand/slot, texture layers and glint shader
7. **Implementation / logic:** selects/combines matching glint rules by priority/layer/hand; preserves native glint when no custom rule remains
8. **Findings:** layer selection and enchantment property identifiers are OptiFine/CIT contracts; cache keys must include hand and item context
9. **RustChunk relevance:** optional visual extension only
10. **Decision:** Unnecessary; Optional-future, Third-party-format
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; enchantment registry and component data must match 1.20.1 if future CIT layer added
12. **Follow-up checks:** test main/off hand cache separation, multiple enchantments, missing texture fallback and rule removal
13. **RustChunk implementation mapping:** future CIT glint adapter
14. **Evidence required before adoption:** version-pinned item/enchantment fixtures and GPU image parity
15. **Completion state:** COMPLETE_STATIC

## 0542 — `crates/horizon-client-render/src/client_resources.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0c55e475b81fca89b18bfac98f76c5b096cc93de`
3. **Size:** 5,534 bytes
4. **Coverage:** lines 1–143; EOF
5. **Purpose:** exposes loaded client resource tree and decoded PNG pixels to worker-thread clients
6. **Dependencies / cross-references:** resource overlay root, prepared_files reader, atlas texture path resolver, PNG decode and resource reload generations
7. **Implementation / logic:** reads only plain paths under assets/, resolves namespaced textures, returns top-first unpremultiplied RGBA pixels; caller must request a new tree after reload
8. **Findings:** resource reads occur from disk and may race a reload; API notes possible mixed pack versions until generation signal changes; decoded dimensions/bytes need caps
9. **RustChunk relevance:** useful bounded asset-reader interface, but public native-mod API is not needed in Vanilla-only port
10. **Decision:** Adaptable; Reference, Mod-API-specific, Resource-lifecycle-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; pack overlay precedence and texture data must be reconstructed from 1.20.1
12. **Follow-up checks:** bind reads to immutable generation snapshots, cap bytes/dimensions, test reload race and path traversal/symlink containment
13. **RustChunk implementation mapping:** internal versioned client resource reader
14. **Evidence required before adoption:** 1.20.1 overlay fixtures, path security and generation-consistency tests
15. **Completion state:** COMPLETE_STATIC

## 0543 — `crates/horizon-client-render/src/clouds.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `af76ba8c6741e19816bf3718d188ceebc9482c27`
3. **Size:** 21,158 bytes
4. **Coverage:** chunks 1–400, 401–630; EOF
5. **Purpose:** renders vanilla-style cloud layers with cached tessellation and movement offsets
6. **Dependencies / cross-references:** weather/cloud settings, camera, dimension height/fog, color and cloud mesh cache
7. **Implementation / logic:** builds fancy volumetric or fast flat cloud geometry; caches when snapped camera origin/settings unchanged; updates texture/model offset as cloud layer drifts
8. **Findings:** cloud style, dimension/fog and mesh ordering are version-specific; vertex count and far clip require bounds
9. **RustChunk relevance:** clouds are visible Vanilla rendering and this CPU cache strategy is useful
10. **Decision:** Primary Rewrite required; Qualifiers Core, Version-specific, Performance-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; cloud height/style/fog/time/texture rules must be verified for 1.20.1
12. **Follow-up checks:** test fast/fancy parity, negative camera coordinates, resource reload, fog/dimension transitions and buffer budget
13. **RustChunk implementation mapping:** cloud renderer and cached geometry builder
14. **Evidence required before adoption:** 1.20.1 reference scenes, CPU mesh fixtures and Android GPU pixel/performance tests
15. **Completion state:** COMPLETE_STATIC

## 0544 — `crates/horizon-client-render/src/collisions.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `99416c267577ddb9385c46d7912e1aa637cbcfc5`
3. **Size:** 48,411 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1200; EOF
5. **Purpose:** provides collision and movement shape queries for block states and contextual entities
6. **Dependencies / cross-references:** BlockCollisionRegistry, world/chunk state, AABB/voxel shapes, pistons, border, fluids, entities and collision context
7. **Implementation / logic:** queries local and translated voxel boxes, applies contextual collision exceptions and entity-specific movement rules, caps candidate volumes and uses section palette fast paths
8. **Findings:** collision is simulation-critical; 26.3 block/state inventory and special-case rules may differ; non-finite/out-of-bounds AABBs must not leak into movement
9. **RustChunk relevance:** core gameplay and physics; exact 1.20.1 parity mandatory
10. **Decision:** Primary Rewrite required; Qualifiers Core, Simulation-critical, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; rebuild from 1.20.1 block collision/outline/interaction source and state registry; do not assume all current specials existed
12. **Follow-up checks:** test negative coordinates, chunk boundaries, pistons, border, fluids, entities, powder snow, ladders, open/closed shulkers and NaN/infinite shapes
13. **RustChunk implementation mapping:** collision query service used by movement and block interaction
14. **Evidence required before adoption:** authoritative 1.20.1 shape fixtures, randomized movement parity and edge-case stress tests
15. **Completion state:** COMPLETE_STATIC

## 0545 — `crates/horizon-client-render/src/command_block.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `381bbdb55355feec2eb836405da8dd6f4ce1ce5c`
3. **Size:** 9,662 bytes
4. **Coverage:** lines 1–259; EOF
5. **Purpose:** stores and simulates command block NBT, mode mapping and scheduling predicates
6. **Dependencies / cross-references:** CommandBlock entity fields, NBT tags, scoreboard/text components and command packet mode ordinal
7. **Implementation / logic:** loads/saves command, output, execution fields and flags; maps impulse/repeating/chain modes; defines tick/repeat/power-edge predicates
8. **Findings:** core data is relatively small but execution permission, redstone scheduling and packet ordinals are protocol/gameplay sensitive; command execution engine is separate
9. **RustChunk relevance:** command blocks are Vanilla gameplay but can be staged after world/chunk basics
10. **Decision:** Primary Rewrite required; Qualifiers Core, Protocol-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; mode ordinal, NBT field names and scheduling semantics must match 1.20.1 exactly
12. **Follow-up checks:** test malformed NBT, unknown ordinals, rising/falling power, conditional/chain behavior and command output visibility
13. **RustChunk implementation mapping:** command block entity model and tick-state logic
14. **Evidence required before adoption:** 1.20.1 command block tests, NBT round-trip, redstone sequence simulation and protocol packet tests
15. **Completion state:** COMPLETE_STATIC

## 0546 — `crates/horizon-client-render/src/connected.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `34603fa69d289687313d84a6dc483b4419fdb084`
3. **Size:** 54,267 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1200, 1201–1401; EOF
5. **Purpose:** implements OptiFine connected-texture rule matching and face adjacency selection
6. **Dependencies / cross-references:** OptiFine CTM properties, block/state IDs, model faces, neighbor positions, sprite lookup and texture atlases
7. **Implementation / logic:** loads connection rules, evaluates block/face neighbors and chooses replacement sprite/overlay according to CTM method
8. **Findings:** large optional third-party rule grammar; block registry/state IDs and orientation rules are Starling-specific; matching cost and resource limits need bounds
9. **RustChunk relevance:** not part of Vanilla core; useful only for OptiFine compatibility
10. **Decision:** Unnecessary for initial Vanilla milestone; Optional-future, Third-party-format, Version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; CTM is not a Vanilla 1.20.1 rule and should not contaminate base mesher
12. **Follow-up checks:** cap rules and matches, test all adjacency/method modes, reload invalidation, priority and malformed property files
13. **RustChunk implementation mapping:** isolated OptiFine CTM adapter
14. **Evidence required before adoption:** explicit extension approval, grammar/license audit and target-version fixture matrix
15. **Completion state:** COMPLETE_STATIC

## 0547 — `crates/horizon-client-render/src/containers.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `382a2754c4c97690b96b696148eb28c2a33f2f7e`
3. **Size:** 46,050 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1131; EOF
5. **Purpose:** manages container/block entity menu state, slots, pairing and specialized rendering/interaction flags
6. **Dependencies / cross-references:** Container block entities, item stacks, inventory slots, menu data, double chest pairing and newer block-specific variants
7. **Implementation / logic:** maps chest/trapped chest/ender chest, furnace/smoker/blast furnace, hopper, dispenser/dropper, brewing, barrel, shulker, crafter and other menu-bearing blocks into data used by UI/render
8. **Findings:** variant list includes 26.3 additions; slot layout, sided inventory and menu semantics are server-authoritative and must not be inferred from renderer table
9. **RustChunk relevance:** containers are core gameplay but exact inventory and interaction behavior must come from 1.20.1
10. **Decision:** Primary Rewrite required; Qualifiers Core, Data-version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; Crafter and post-1.20.1 block variants must be excluded from 1.20.1 base; slot fields must match target menu protocol
12. **Follow-up checks:** test each target container inventory size, NBT, double-chest split, sided slots, open/close state and menu packet sync
13. **RustChunk implementation mapping:** container entity data plus UI/menu adapter
14. **Evidence required before adoption:** 1.20.1 container registry/NBT/menu fixtures and server-client slot synchronization tests
15. **Completion state:** COMPLETE_STATIC

## 0548 — `crates/horizon-client-render/src/core_shader.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `31d6b9d5850881484dafcdca11e1187bae0447a2`
3. **Size:** 44,061 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1008; EOF
5. **Purpose:** loads/rewrites core resource-pack GLSL shaders into the renderer's WGSL pipeline
6. **Dependencies / cross-references:** GLSL source parser/fixups, Naga, shader source includes, pipeline metadata, vanilla core shader definitions and bindings
7. **Implementation / logic:** collects and preprocesses pack shader source, injects compatibility helpers and adapts declarations/entry points before Naga/WGSL validation
8. **Findings:** shader translation is high complexity; parser correctness, bounded input and backend-specific GLSL constructs are risks; not required for vanilla core shaders if target source is native
9. **RustChunk relevance:** not needed for a no-loader Vanilla first milestone; retain only if custom shader pack support is prioritized
10. **Decision:** Unnecessary for initial Vanilla milestone; Optional-future, Shader-pack-specific, High-complexity
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; GLSL versions, shader names and uniform ABI are Starling/pack-specific and do not define 1.20.1 game rules
12. **Follow-up checks:** cap source/expanded bytes, include depth, functions/samplers/arrays and specialization count; fuzz syntax and fail atomically to native pipeline
13. **RustChunk implementation mapping:** future isolated shader-pack compatibility translator
14. **Evidence required before adoption:** explicit feature approval, licensed format scope, shader corpus, fuzz tests, Naga validation and Android driver matrix
15. **Completion state:** COMPLETE_STATIC

## 0549 — `crates/horizon-client-render/src/core_shader/glsl_fixups.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5cedb1cf19ea4dab83e7b8d5ce9491a3efb7ac07`
3. **Size:** 27,882 bytes
4. **Coverage:** chunks 1–400, 401–712; EOF
5. **Purpose:** rewrites selected GLSL constructs for Naga/WGSL compatibility using bounded source transformations
6. **Dependencies / cross-references:** core_shader parser/scanner, sampler functions, GLSL array constructors and token/brace/parenthesis spans
7. **Implementation / logic:** specializes sampler-taking helper overloads by actual sampler arguments, sizes supported unsized arrays and reverts entire source when edits overlap or exceed work budget
8. **Findings:** good defensive rule: refuse partial rewrite and return original shader; scanners and 64-variant/256-array limits must be tested against adversarial syntax
9. **RustChunk relevance:** general bounded-rewrite/fail-closed technique is reusable; feature itself belongs to optional shader pack layer
10. **Decision:** Adaptable; Reference, Security-sensitive, Shader-pack-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; must not rewrite native 1.20.1 shader contracts without approved translator
12. **Follow-up checks:** fuzz nested comments/macros/overloads, UTF-8 offsets, overlapping spans, large inputs and fallback behavior
13. **RustChunk implementation mapping:** future optional shader source preprocessor
14. **Evidence required before adoption:** property/fuzz tests, golden translation corpus, no-partial-edit invariant and Naga validation
15. **Completion state:** COMPLETE_STATIC

## 0550 — `crates/horizon-client-render/src/core_shader/glsl_fixups/tests/mod.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `3f701307844c778c3e3e97aec1af3d289c35824c`
3. **Size:** 15,899 bytes
4. **Coverage:** lines 1–358; EOF
5. **Purpose:** tests GLSL fixup rewrites, sampler overload specialization, array sizing and failure fallback
6. **Dependencies / cross-references:** glsl_fixups.rs scanner, sampler helper examples, GLSL source snippets and expected transformed text
7. **Implementation / logic:** asserts supported syntax transforms exactly and unsupported/ambiguous inputs remain unchanged
8. **Findings:** test-only; grammar corpus is specific to current translator; not executed
9. **RustChunk relevance:** strong golden-test pattern for source transformations and atomic fallback
10. **Decision:** Adaptable; Test-only, Reference, Shader-pack-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; fixture GLSL constructs and Naga behavior are translator-version-specific
12. **Follow-up checks:** port only after translator approved; add adversarial nesting, malformed delimiters and size limits
13. **RustChunk implementation mapping:** shader translator conformance tests
14. **Evidence required before adoption:** golden source/expected pairs, fuzz corpus, Naga validation and Android backend compilation
15. **Completion state:** COMPLETE_STATIC

## 0551 — `crates/horizon-client-render/src/crash.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a157fdb2892e65ccec466341311442ed65d718d4`
3. **Size:** 53,469 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–994; EOF
5. **Purpose:** collects structured crash diagnostics and attributes failures to client threads and extension hooks
6. **Dependencies / cross-references:** panic capture, thread snapshots, build/platform metadata and mod-hook attribution
7. **Implementation / logic:** assembles version/OS/architecture/runtime mode and stack data; preserves failure origin across callbacks
8. **Findings:** reports may expose usernames, local paths and server names; export needs consent/redaction
9. **RustChunk relevance:** useful diagnostics after playable build; failure provenance transfers
10. **Decision:** Adaptable; Reference, Privacy-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; metadata must describe Android/Java 1.20.1 runtime
12. **Follow-up checks:** redact paths/secrets, cap report size, test nested panic/shutdown crash
13. **RustChunk implementation mapping:** RustChunk crash diagnostics
14. **Evidence required before adoption:** redaction, fault-injection and Android privacy tests
15. **Completion state:** COMPLETE_STATIC

## 0552 — `crates/horizon-client-render/src/custom_sky.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `382cf4bcecb0c098310cd75a2d2f99b05e45c9bf`
3. **Size:** 3,318 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** draws optional custom sky layers supplied by resource-pack data
6. **Dependencies / cross-references:** custom sky descriptors, texture atlas, renderer sky pass, camera and environment
7. **Implementation / logic:** prepares layer geometry and texture bindings then schedules pack-defined sky content
8. **Findings:** format/order is extension-specific; texture/memory and alpha/depth ordering need checks
9. **RustChunk relevance:** not needed for initial Vanilla sky; future visual extension only
10. **Decision:** Unnecessary; Optional-future, Resource-pack-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; custom sky format is not Vanilla 1.20.1 behavior
12. **Follow-up checks:** cap textures/layers; validate orientation, alpha, reload and device loss
13. **RustChunk implementation mapping:** isolated custom-sky layer
14. **Evidence required before adoption:** approval, format/license review, 1.20.1 sky fixtures and GPU parity
15. **Completion state:** COMPLETE_STATIC

## 0553 — `crates/horizon-client-render/src/datapack.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a483ca64f13cc0f32bee635ccb0e03196e37e333`
3. **Size:** 89,498 bytes
4. **Coverage:** chunks 1–400 through 2001–2220, consecutive; EOF
5. **Purpose:** loads and merges data-pack content into client-visible registry/resource state
6. **Dependencies / cross-references:** pack roots, typed registry entries, tags, slot sources, reload generation and parser
7. **Implementation / logic:** discovers pack data, decodes typed definitions, resolves ordered references and publishes snapshots at reload boundaries
8. **Findings:** precedence, registry identity and generation lifetime are critical; untrusted input needs size/depth limits
9. **RustChunk relevance:** datapack loading is core, but schema and merge rules must be rebuilt from 1.20.1
10. **Decision:** Rewrite; Core, Data-version-specific, Parser/Lifecycle-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; 26.3 registry schemas and later pack fields are not authoritative for 1.20.1
12. **Follow-up checks:** test precedence, duplicate IDs, tag cycles, malformed input, limits, rollback and stale handles
13. **RustChunk implementation mapping:** 1.20.1 datapack loader/registry builder
14. **Evidence required before adoption:** official 1.20.1 fixtures, adversarial parser, reload and save/load tests
15. **Completion state:** COMPLETE_STATIC

## 0554 — `crates/horizon-client-render/src/datapack/slot_sources.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f906f6ee914b81b45ed122fa0d785edd1175439d`
3. **Size:** 6,833 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** resolves slot-source declarations and references used by datapack item/slot rules
6. **Dependencies / cross-references:** datapack declarations, tag/file references, ordered lists and resource generation
7. **Implementation / logic:** parses selectors and resolves references while preserving deterministic order
8. **Findings:** missing/duplicate references affect output; format is framework-specific
9. **RustChunk relevance:** parser safety transfers; slot-source extension may remain optional
10. **Decision:** Adaptable; Reference, Mod-API-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; source semantics must be checked against actual 1.20.1 format
12. **Follow-up checks:** test missing/cyclic references, duplicates, malformed IDs and reload invalidation
13. **RustChunk implementation mapping:** datapack source resolver
14. **Evidence required before adoption:** 1.20.1 fixtures, deterministic ordering and malformed/cycle tests
15. **Completion state:** COMPLETE_STATIC

## 0555 — `crates/horizon-client-render/src/dimension_transition.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `60b7e0cae3826e8c54322f6044c3b4418b081257`
3. **Size:** 10,740 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** coordinates client transition when player changes dimension/world context
6. **Dependencies / cross-references:** world/session generation, dimension registry, camera, renderer resources and async world load
7. **Implementation / logic:** tracks transition phase and target context, coordinates fade/loading handoff and resets world-scoped renderer state
8. **Findings:** stale async completions and prior-dimension resources must not leak; timing is version-specific
9. **RustChunk relevance:** dimension changes are core; generation-safe cleanup matters
10. **Decision:** Rewrite; Core, Lifecycle-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; dimension IDs/effects/respawn/portal protocol must match 1.20.1
12. **Follow-up checks:** test rapid swaps, disconnect mid-transition, stale completion and resource release
13. **RustChunk implementation mapping:** world/session transition coordinator
14. **Evidence required before adoption:** 1.20.1 protocol fixtures, race and Android surface lifecycle tests
15. **Completion state:** COMPLETE_STATIC

## 0556 — `crates/horizon-client-render/src/dynamic_light.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `840c029a74a7bb33cc9813b7fc8c08164aac4cf7`
3. **Size:** 11,830 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** collects dynamic light sources for optional renderer lighting
6. **Dependencies / cross-references:** entity/item/block emitters, world/camera positions, radius/intensity and renderer cache
7. **Implementation / logic:** updates source positions and combines bounded contributions without changing world light
8. **Findings:** dynamic illumination is extension-only, not the Vanilla light engine; source count/radius need caps
9. **RustChunk relevance:** optional visual feature; never replace block/sky light simulation
10. **Decision:** Unnecessary; Optional-future, Performance-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; implement 1.20.1 light propagation independently
12. **Follow-up checks:** cap sources/radius; test unload/teleport/item change, negative coords and A22 cost
13. **RustChunk implementation mapping:** optional dynamic-light overlay
14. **Evidence required before adoption:** approval, target profiling and lifecycle tests
15. **Completion state:** COMPLETE_STATIC

## 0557 — `crates/horizon-client-render/src/dynamic_resolution.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `feaf80277340dc48e8ec72721e98a3897f083dc1`
3. **Size:** 8,806 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** adjusts render resolution from observed GPU timing to control frame cost
6. **Dependencies / cross-references:** GPU timestamps, render scale, user floor, frame history and resize path
7. **Implementation / logic:** uses filtered timing, bounded scale and hysteresis before lowering render size
8. **Findings:** thresholds/settling are renderer-specific; missing timestamps and resize churn need safe handling
9. **RustChunk relevance:** measurement-driven scaling is optional after stable rendering
10. **Decision:** Adaptable; Performance-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; A22 timing/thermal behavior unknown; do not copy thresholds
12. **Follow-up checks:** benchmark thermal throttling, UI sharpness, resize lifecycle and no-timestamp fallback
13. **RustChunk implementation mapping:** dynamic-resolution controller
14. **Evidence required before adoption:** A22 benchmarks, thermal soak and image-quality comparison
15. **Completion state:** COMPLETE_STATIC

## 0558 — `crates/horizon-client-render/src/effects.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d85c8a77d963dafb920acd0c317269a65ac07eb8`
3. **Size:** 37,441 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–987; EOF
5. **Purpose:** simulates status-effect durations, hidden chains and effect-derived attributes
6. **Dependencies / cross-references:** MobEffect registry/data, active effects, amplifier/duration, hidden effects and entity tick
7. **Implementation / logic:** ticks timers, merges stronger/longer instances and promotes hidden weaker effects
8. **Findings:** IDs/flags/durations are versioned; Java overflow/shift and expiry order affect parity
9. **RustChunk relevance:** status effects are core simulation and must match 1.20.1
10. **Decision:** Rewrite; Core, Simulation-critical
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; 26.3 effect inventory must be rebuilt from 1.20.1
12. **Follow-up checks:** test hidden-chain promotion, refresh, expiry, large durations, attributes and save/load
13. **RustChunk implementation mapping:** 1.20.1 effect registry/state machine
14. **Evidence required before adoption:** official fixtures, deterministic tick/property and NBT tests
15. **Completion state:** COMPLETE_STATIC

## 0559 — `crates/horizon-client-render/src/elyby.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `febf2f5fb7a6b1d1a7a838493cd1d4038917913e`
3. **Size:** 11,334 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** integrates Ely.by account/skin service into client identity and cosmetic loading
6. **Dependencies / cross-references:** Ely.by endpoints, profile/skin metadata, HTTP client, player identity and cache
7. **Implementation / logic:** queries and maps external profile/cosmetic data into client skin cache
8. **Findings:** external provider schema and availability are outside Minecraft; user identifiers and network calls need privacy/timeouts
9. **RustChunk relevance:** not needed for Vanilla single-player or official account path
10. **Decision:** Unnecessary; Optional-future, External-service
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not Minecraft 1.20.1 core behavior
12. **Follow-up checks:** consent, validate redirects/cache keys, bound responses and fail offline
13. **RustChunk implementation mapping:** third-party profile/skin adapter
14. **Evidence required before adoption:** current service/API review, privacy/security and offline fallback tests
15. **Completion state:** COMPLETE_STATIC

## 0560 — `crates/horizon-client-render/src/entity.wgsl`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `1f235cc5db6361577548e551d29d4a455e1aea9a`
3. **Size:** 34,281 bytes
4. **Coverage:** chunks 1–400, 401–666; EOF
5. **Purpose:** implements entity vertex/fragment shading for model, texture, lighting and overlay passes
6. **Dependencies / cross-references:** entity vertex layout, model/skin atlas, packed light/overlay, normals, fog, glint and bind groups
7. **Implementation / logic:** transforms vertices, samples texture/light/overlay and applies render-layer color/alpha
8. **Findings:** WGSL bindings and packed fields are Starling-specific; precision and alpha/depth ordering matter
9. **RustChunk relevance:** entity rendering is core but shader contract must be rewritten for 1.20.1
10. **Decision:** Rewrite; Core, GPU-ABI-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; entity fields/render layers must come from 1.20.1
12. **Follow-up checks:** verify stride/offsets, UV/light ordering, glint, cutout, fog and mobile compiler limits
13. **RustChunk implementation mapping:** 1.20.1 native entity shader
14. **Evidence required before adoption:** target fixtures, WGSL validation, CPU/GPU oracle and Android pixel parity
15. **Completion state:** COMPLETE_STATIC

## 0561 — `crates/horizon-client-render/src/environment.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `69e5a99fcdf017abe6dab30da10d5729e3fec6ee`
3. **Size:** 65,242 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1200, 1201–1583; EOF
5. **Purpose:** provides dimension/biome environment values for sky, fog, weather and renderer effects
6. **Dependencies / cross-references:** dimension effects, biome attributes, time/weather, sky/fog colors and optional Polytone expressions
7. **Implementation / logic:** combines dimension defaults with biome overrides, computes time values and exposes frame inputs
8. **Findings:** many overrides are 26.3/Polytone features; precedence/interpolation need target mapping
9. **RustChunk relevance:** environment rendering is core; expression extensions are optional
10. **Decision:** Rewrite; Core, Version-specific, Data-critical
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; dimension fields, biome colors, fog and weather behavior must come from 1.20.1
12. **Follow-up checks:** test defaults, precedence, time interpolation, weather, reload and unsupported expressions
13. **RustChunk implementation mapping:** 1.20.1 environment provider
14. **Evidence required before adoption:** authoritative resources, screenshots and deterministic time/weather tests
15. **Completion state:** COMPLETE_STATIC

## 0562 — `crates/horizon-client-render/src/environment/noise.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `53204329d25b1f6501ec1ce38abda0944f1a6784`
3. **Size:** 4,979 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** reproduces Polytone PerlinSimplexNoise for legacy colormap expressions
6. **Dependencies / cross-references:** SimplexNoise, LegacyRandom, octave sets/seeds and measured Polytone outputs
7. **Implementation / logic:** constructs octave-specific simplex levels using Java random-consumption order and normalized weights
8. **Findings:** explicitly measured against Polytone 26.3-6.8.6; this is compatibility code, not target Vanilla noise proof
9. **RustChunk relevance:** only useful if Polytone is ported; random parity is instructive
10. **Decision:** Unnecessary; Optional-future, Third-party-format
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; 1.20.1 worldgen noise comes from its own implementation
12. **Follow-up checks:** test seed/octave gaps, random consumption and negative coordinates against 1.20.1 oracle
13. **RustChunk implementation mapping:** isolated Polytone module
14. **Evidence required before adoption:** approval, license review and deterministic target noise fixtures
15. **Completion state:** COMPLETE_STATIC

## 0563 — `crates/horizon-client-render/src/extras.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e13406744826738d512cc590fecc244031709643`
3. **Size:** 44,970 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1005; EOF
5. **Purpose:** defines optional Horizon Extras features and persisted client settings
6. **Dependencies / cross-references:** feature catalog, settings, item/player context, renderer toggles, FPS/CPS counters and hooks
7. **Implementation / logic:** maps extras to enable predicates/settings; includes optional display, input, lighting, reconnect and convenience behavior
8. **Findings:** features are non-Vanilla and some depend on later systems; default-off matters
9. **RustChunk relevance:** extras should not delay first Vanilla launch
10. **Decision:** Unnecessary; Optional-future, Client-extension-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; catalog includes later features and hooks outside 1.20.1
12. **Follow-up checks:** separate base preferences; test default-off, malformed settings and missing dependencies
13. **RustChunk implementation mapping:** optional extras registry
14. **Evidence required before adoption:** feature approval, target map and Android persistence tests
15. **Completion state:** COMPLETE_STATIC

## 0564 — `crates/horizon-client-render/src/extras_ui.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `aac583cac88b64d887f61c2e7537425fa69444f2`
3. **Size:** 21,279 bytes
4. **Coverage:** chunks 1–400, 401–571; EOF
5. **Purpose:** renders UI for optional Horizon Extras and extension-specific controls
6. **Dependencies / cross-references:** extras registry, screen/widget state, input focus, settings and previews
7. **Implementation / logic:** builds pages/controls from available features and applies user choices
8. **Findings:** tied to current UI framework and catalog; accessibility/controller focus need checks
9. **RustChunk relevance:** not core gameplay; UI patterns may inform later settings screen
10. **Decision:** Unnecessary; Optional-future, UI-framework-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; widget names/ranges must match features implemented for 1.20.1
12. **Follow-up checks:** test focus, resize, accessibility, localization and persistence
13. **RustChunk implementation mapping:** future optional settings UI
14. **Evidence required before adoption:** Android UI automation and settings round-trip
15. **Completion state:** COMPLETE_STATIC

## 0565 — `crates/horizon-client-render/src/fast_hash.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a9062a352dbfb76d84f9ccb25936e4fa22002bf0`
3. **Size:** 190 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** re-exports shared Fx hasher from horizon-core under legacy client path
6. **Dependencies / cross-references:** horizon_core::fast_hash and integer-keyed hot maps
7. **Implementation / logic:** contains no local algorithm; aliases shared implementation
8. **Findings:** security/performance properties belong to upstream hasher, not this file
9. **RustChunk relevance:** little to port; avoid copying implementation just to retain old path
10. **Decision:** Adaptable; Dependency-organization-only
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; select a stable hash based on RustChunk threat model and key types
12. **Follow-up checks:** benchmark maps; review untrusted keys before non-cryptographic hasher
13. **RustChunk implementation mapping:** shared core collection utility
14. **Evidence required before adoption:** dependency/license review and adversarial-key benchmarks
15. **Completion state:** COMPLETE_STATIC

## 0566 — `crates/horizon-client-render/src/fluid_models.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ac572e79a2c6139539a94ff07ae85ed687d67e1f`
3. **Size:** 20,695 bytes
4. **Coverage:** chunks 1–400, 401–499; EOF
5. **Purpose:** resolves mod fluid looks/models and item-fluid appearance
6. **Dependencies / cross-references:** NeoForge FluidLook/FluidModel, sprite IDs, FluidAppearance, block sprite registry and reload
7. **Implementation / logic:** separates world fluids from tank-only fluids; resolves sprites/overlays/tint on reload; vanilla water/lava table wins
8. **Findings:** NeoForge fluid container/model semantics are extension-specific; lock/reload order matters
9. **RustChunk relevance:** water/lava core; provider is for modded fluid support
10. **Decision:** Unnecessary; Optional-future, NeoForge-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; Vanilla fluid assets/tints must come from 1.20.1, not NeoForge registration
12. **Follow-up checks:** test reload, duplicate IDs, invalid sprites, tank-only fluids and lock contention
13. **RustChunk implementation mapping:** optional mod-fluid adapter
14. **Evidence required before adoption:** approval, dependency review, 1.20.1 fluid fixtures and reload tests
15. **Completion state:** COMPLETE_STATIC

## 0567 — `crates/horizon-client-render/src/fluid_render.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f4881cf571ea0694c6940560a02e2b012df1e5b9`
3. **Size:** 8,108 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** renders tiled still-fluid geometry for mod-provided fluid appearance
6. **Dependencies / cross-references:** FluidModel, resolved appearance, sprites, vertices, tint and overlay
7. **Implementation / logic:** builds repeated face UVs and vertex data for still/flowing/overlay
8. **Findings:** source includes Create Team MIT notice; preserve attribution; targets mod fluid appearance
9. **RustChunk relevance:** possible future mod-fluid renderer only
10. **Decision:** Unnecessary; Optional-future, Third-party-license
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; not Vanilla 1.20.1 base fluid behavior
12. **Follow-up checks:** review MIT notice; test tiling, tint, alpha, reload and malformed model values
13. **RustChunk implementation mapping:** isolated mod-fluid mesh renderer
14. **Evidence required before adoption:** license audit and texture/mesh pixel tests
15. **Completion state:** COMPLETE_STATIC

## 0568 — `crates/horizon-client-render/src/fog.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4aed707a9c51d5d0b8e4f5f444056c15af6c10df`
3. **Size:** 34,530 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–911; EOF
5. **Purpose:** computes native fog mode, color, distance and render-stage behavior
6. **Dependencies / cross-references:** camera/environment, dimension effects, biome/weather, fluids, blindness/darkness and pack overrides
7. **Implementation / logic:** selects fog medium/distances by camera context and blends environment/status conditions
8. **Findings:** 26.3 additions and pack hooks are mixed into core; negative/NaN distances and transitions matter
9. **RustChunk relevance:** fog is core rendering but must match 1.20.1 formulas/order
10. **Decision:** Rewrite; Core, Floating-point-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; fog types, distances, fluids and effect behavior must be compared to 1.20.1
12. **Follow-up checks:** test water vision, lava, powder snow, blindness, darkness, rain, portals and camera planes
13. **RustChunk implementation mapping:** 1.20.1 fog evaluator
14. **Evidence required before adoption:** source assertions, scene images and Android visual tests
15. **Completion state:** COMPLETE_STATIC

## 0569 — `crates/horizon-client-render/src/font.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `87d94dee29732468c857013357e9beccb7c8bf65`
3. **Size:** 77,805 bytes
4. **Coverage:** chunks 1–400, 401–800, 801–1200, 1201–1600, 1601–1986; EOF
5. **Purpose:** loads font providers, builds glyph metrics/bitmaps and manages font atlas
6. **Dependencies / cross-references:** bitmap/space/Unihex/TrueType providers, font JSON, ab_glyph, Unicode shaping, atlas and glyph cache
7. **Implementation / logic:** resolves provider chains, advances/bearings, rasterizes glyphs and packs pages; caps provider reference depth
8. **Findings:** provider fallback/order matter; fonts/dimensions and nested providers need bounds; Unicode/font data are versioned
9. **RustChunk relevance:** font support core for chat/UI/signs; needs target compatibility and memory caps
10. **Decision:** Rewrite; Core, Unicode/Resource-version-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; 1.20.1 provider types/glyph widths/resource semantics must be sourced
12. **Follow-up checks:** test malformed JSON, huge glyph images, recursion, missing glyphs, RTL/emoji and atlas eviction
13. **RustChunk implementation mapping:** 1.20.1 font provider/atlas subsystem
14. **Evidence required before adoption:** official fixtures, Unicode conformance, malformed font tests, memory budget and Android text pixels
15. **Completion state:** COMPLETE_STATIC

## 0570 — `crates/horizon-client-render/src/fusion.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `7ad30dfb22387ec9539e7911a9e2fb43e10fc300`
3. **Size:** 25,542 bytes
4. **Coverage:** chunks 1–400, 401–648; EOF
5. **Purpose:** implements Fusion connected-texture rules for pack-defined connecting models and tiled sprites
6. **Dependencies / cross-references:** OptiFine Fusion mcmeta, connecting models, parent refs, texture sheets/layouts, block registry/state props and CTM picker
7. **Implementation / logic:** loads sheet metadata, resolves model refs, maps eight neighbor predicates to state lists and chooses tiles per face
8. **Findings:** format is horizon_optifine::fusion; depth/tile bounds guarded; layer overflow falls back to Vanilla; registry IDs are source-specific
9. **RustChunk relevance:** not required for Vanilla; third-party pack compatibility only
10. **Decision:** Unnecessary; Optional-future, OptiFine/Fusion-format
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; Fusion is not Vanilla 1.20.1 behavior or core resource format
12. **Follow-up checks:** cap model depth/sheet dimensions/rules; test rotations, uvlock, adjacency and visibility
13. **RustChunk implementation mapping:** isolated Fusion/CTM adapter
14. **Evidence required before adoption:** approval, format/license review, adversarial tests and target texture fixtures
15. **Completion state:** COMPLETE_STATIC

## 0571 — `crates/horizon-client-render/src/gfx/pack_post/history_reset_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e93f42995d0ca6509266f432bd8eaf74997180a3`
3. **Size:** 4,662 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** tests temporal post history is cleared on world/surface lifecycle changes
6. **Dependencies / cross-references:** pack post runtime, history textures, surface/world generations and reset hooks
7. **Implementation / logic:** seeds previous-frame history then exercises reset for world replacement, resize and renderer restart
8. **Findings:** test-only; protects against ghosting but tied to optional pack-post machinery; not run
9. **RustChunk relevance:** history reset invariant useful for any later temporal effect
10. **Decision:** Adaptable; Test-only, Optional-future
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; Starling post runtime is not Vanilla contract
12. **Follow-up checks:** port only with future temporal pipeline; add device loss/world unload cases
13. **RustChunk implementation mapping:** temporal render graph tests
14. **Evidence required before adoption:** deterministic multi-frame reset assertions and Android GPU readback
15. **Completion state:** COMPLETE_STATIC

## 0572 — `crates/horizon-client-render/src/gfx/pack_post/image_formats.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `863bb824f795d758fa7460655b2df0d9cf796b58`
3. **Size:** 3,445 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** maps GLSL storage-image qualifiers to Naga/wgpu storage texture formats
6. **Dependencies / cross-references:** GLSL qualifiers, Naga global image variables and wgpu bind layout entries
7. **Implementation / logic:** maps supported float/unorm/snorm/integer format strings; rewrites Rg11b10 when layout binds RGBA16F
8. **Findings:** unknown qualifiers return None; backend capability remains specific
9. **RustChunk relevance:** capability mapping/fail-closed behavior useful; translator optional
10. **Decision:** Adaptable; Reference, Shader-pack-specific, Backend-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; format support and Naga/wgpu version differ; no A22 support assumed
12. **Follow-up checks:** test qualifiers, access modes, feature requirements and shader/layout mismatches
13. **RustChunk implementation mapping:** optional shader translator format adapter
14. **Evidence required before adoption:** Android capability matrix, Naga validation and image read/write tests
15. **Completion state:** COMPLETE_STATIC

## 0573 — `crates/horizon-client-render/src/gfx/pack_post/integer_colortex0_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e1fb4007d460087d9813d5d549d507c10a300ea6`
3. **Size:** 4,052 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** tests integer colortex0 sampling/writing in shader-pack post-processing
6. **Dependencies / cross-references:** pack post, integer texture formats, shader output type and texture readback
7. **Implementation / logic:** creates synthetic shader targeting integer colortex0 and checks expected values/sampler behavior
8. **Findings:** test-only; pack-specific; not run; backend support varies
9. **RustChunk relevance:** numeric attachment test methodology for future render graph
10. **Decision:** Adaptable; Test-only, Shader-pack-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; colortex0 type conventions are not Vanilla renderer rules
12. **Follow-up checks:** validate signed/unsigned formats, clears, sampler access and backend restrictions if pack exists
13. **RustChunk implementation mapping:** typed render-target tests
14. **Evidence required before adoption:** GPU readback matrix and CPU oracle
15. **Completion state:** COMPLETE_STATIC

## 0574 — `crates/horizon-client-render/src/gfx/pack_post/material_route_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `972d679dea2219029e42e6aac01c3b68205ca5c8`
3. **Size:** 5,666 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** tests routing between native material and pack-owned material draws
6. **Dependencies / cross-references:** native material pass, pack ownership tags, entity/terrain spans and stage router
7. **Implementation / logic:** builds mixed native/pack sequences and asserts contiguous spans and ownership boundaries
8. **Findings:** test-only; material API/stage numbers are current pack runtime; not run
9. **RustChunk relevance:** draw ownership separation can inform extension boundary
10. **Decision:** Adaptable; Test-only, Shader-pack-specific
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; native material API version is not Vanilla 1.20.1 semantics
12. **Follow-up checks:** test interleaved ownership, zero spans, transparency order and failure fallback
13. **RustChunk implementation mapping:** native/extension draw queue tests
14. **Evidence required before adoption:** CPU route oracle, target draw fixtures and GPU parity if extension enabled
15. **Completion state:** COMPLETE_STATIC

## 0575 — `crates/horizon-client-render/src/gfx/pack_post/mipmap_box_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `edf7ef1e74c8cebee9cd14ead9393b43adbe76de`
3. **Size:** 3,064 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** tests box-filter mipmap generation for odd/even image sizes and edge texels
6. **Dependencies / cross-references:** pack post mipmap path, source/destination dimensions, filter kernel and GPU readback
7. **Implementation / logic:** checks box-filter samples, odd extents and edge handling
8. **Findings:** test-only; pack-post sampling/formats; not run
9. **RustChunk relevance:** mipmap bounds tests useful for a native atlas implementation
10. **Decision:** Adaptable; Test-only, Reference
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; target mip generation and gamma/color handling follow 1.20.1 pipeline
12. **Follow-up checks:** test odd/even, 1xN, 1x1, alpha, color-space and CPU/GPU parity
13. **RustChunk implementation mapping:** texture mipmap builder tests
14. **Evidence required before adoption:** CPU filter reference, target sprite fixtures and Android readback
15. **Completion state:** COMPLETE_STATIC

## 0576 — `crates/horizon-client-render/src/gfx/pack_post/mixed_size_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `6cb5e53ddfacfab9ffc71a502a1662e596d951fa`
3. **Size:** 3,843 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Regression fixture for shader-pack `size.buffer` compatibility across relative and pixel-sized color attachments.
6. **Dependencies / cross-references:** `horizon_shaders` pack parsing/property loading; post-process program output sizing; GPU fixture/readback.
7. **Implementation / logic:** At 16×16, two differently declared buffers both resolve to 4×4 and the composite program draws; at 32×32 they resolve to 8×8 versus 4×4 and that program is skipped. Different relative sizes also skip at load.
8. **Findings:** Test-only; behavior intentionally differs from the cited Iris behavior where a size mismatch rejects the whole pack. No GPU test was executed.
9. **RustChunk relevance:** Useful as a regression contract for RustChunk's optional pack renderer, not for vanilla world rendering.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, Render-target-sizing-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; retain only if the optional pack layer is in scope and its buffer-sizing contract is independently selected.
12. **Follow-up checks:** Validate exact size expression rules, resize invalidation, skip diagnostics and policy for one invalid program versus whole-pack failure.
13. **RustChunk implementation mapping:** Shader-pack post-process target compatibility tests
14. **Evidence required before adoption:** GPU-backed assertions on equal and unequal attachment dimensions, plus versioned pack fixtures and Android resize testing.
15. **Completion state:** COMPLETE_STATIC

## 0577 — `crates/horizon-client-render/src/gfx/pack_post/noise_resolution_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c3e7c7b19b3c9d1b43f4c38cf888a4960108e9ea`
3. **Size:** 2,322 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Regression fixture for the shader-pack `noiseTextureResolution` declaration.
6. **Dependencies / cross-references:** Fragment/vertex GLSL preprocessing, `noisetex` allocation and post-process sampler bindings.
7. **Implementation / logic:** A constant found in a fragment shader controls noise texture width; the same declaration in a vertex shader is ignored and the test observes the default 256-sized texture through its shader probe.
8. **Findings:** Test-only GPU fixture; it is not evidence that the default or extension belongs to Minecraft Vanilla 1.20.1. Test not run.
9. **RustChunk relevance:** Can guide an isolated shader-pack compatibility layer if noise texture semantics are adopted.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, GLSL-stage-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; this is extension behavior, not a vanilla rendering contract.
12. **Follow-up checks:** Check declaration scanning by stage, macro expansion, default resolution, allocation limits and sampler visibility.
13. **RustChunk implementation mapping:** Shader-pack noise texture sizing tests
14. **Evidence required before adoption:** Independent parser tests plus GPU readback for fragment-only, vertex-only, macro and default cases.
15. **Completion state:** COMPLETE_STATIC

## 0578 — `crates/horizon-client-render/src/gfx/pack_post/packed.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `417a4c1d5caccaf2537e56dda2ca1fdc0ac17816`
3. **Size:** 13,076 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Implements packed normalized color-buffer quantization and fragment-output rewriting for small shader-pack formats.
6. **Dependencies / cross-references:** `horizon_shaders::Format/Kind`; Naga IR fragment entry-point result structs; target output locations; GPU texture format stand-ins.
7. **Implementation / logic:** Maps selected formats to channel bit counts, clamps and rounds normalized values to bytes, keeps high bits and repeats them for readback. Rewrites Naga fragment outputs to quantize selected output locations, and bitcasts float outputs to integer output types where requested.
8. **Findings:** Probe-derived mappings include RGB565 and R3_G3_B2 being treated as 5/6/5 bits in the cited driver; comments explicitly warn some integer target values are undefined by GL and driver-specific. Embedded CPU test exists but was not run.
9. **RustChunk relevance:** Potentially reusable only inside an optional shader-pack renderer; Naga mutation and target formats should not leak into the Vanilla rendering path.
10. **Decision:** Adaptable; Shader-pack-specific, Backend-sensitive, Naga-transform
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification and backend capability review; not a vanilla requirement.
12. **Follow-up checks:** Run Naga validation after rewriting, test sparse/multiple output locations, integer outputs, NaN payloads, exact format capabilities and several Vulkan/Metal/GL drivers.
13. **RustChunk implementation mapping:** Shader-pack fragment-output format adaptation
14. **Evidence required before adoption:** Cross-backend golden readbacks, shader validation, format-feature checks and tests for each supported packed format.
15. **Completion state:** COMPLETE_STATIC

## 0579 — `crates/horizon-client-render/src/gfx/pack_post/packed_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `452e64ea1aa3d1e38279e5b5b4b0c9271c531e8f`
3. **Size:** 4,485 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** GPU regression tests for RGB5_A1, RGB565 and R3_G3_B2 attachment write/clear/readback behavior.
6. **Dependencies / cross-references:** `packed.rs` quantization, shader-pack MRT routing, GPU fixture and two-frame ping-pong target behavior.
7. **Implementation / logic:** Builds a small synthetic pack that writes selected values and clear colors into packed targets, then checks byte-level readback across two frames.
8. **Findings:** Expected values are taken from an Iris 1.11.7 probe; the source itself notes some GPU rounding may vary. Tests inspected only; not executed.
9. **RustChunk relevance:** Provides precise regression inputs if the optional packed-format emulation is retained.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, Format/backend-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 and hardware-format validation; this is shader-pack compatibility, not core gameplay.
12. **Follow-up checks:** Run on multiple backends; include clear colors, write values around rounding boundaries, alpha behavior and successive frames.
13. **RustChunk implementation mapping:** Packed color attachment conformance tests
14. **Evidence required before adoption:** Independent expected-value calculation and GPU readback on target devices/adapters.
15. **Completion state:** COMPLETE_STATIC

## 0580 — `crates/horizon-client-render/src/gfx/pack_post/r11f_image_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b358bcfc520ce6773306dbb534c20a038c304ce7`
3. **Size:** 2,376 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Regression test for a compute shader image declared as R11F_G11F_B10F and backed by an RGBA16F stand-in.
6. **Dependencies / cross-references:** Shader-pack compute image declarations, `PackPost` image binding, GPU storage image support and final sampling.
7. **Implementation / logic:** Creates an image resource, dispatches a compute shader that stores (0.25, 1.5, 3.0), then samples the stand-in and checks normalized readback.
8. **Findings:** Test-only GPU fixture; the test was not run. Mobile adapter storage-image and format-feature support remains unverified.
9. **RustChunk relevance:** Potential compatibility requirement for optional compute shader packs; not needed by vanilla core unless independently proven.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, GPU-format-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 verification; preserve behind explicit optional-pack capability checks.
12. **Follow-up checks:** Validate storage binding support, format compatibility, conversion precision, image dimensions and fallback behavior on target Android GPUs.
13. **RustChunk implementation mapping:** Compute image-format compatibility tests
14. **Evidence required before adoption:** Adapter capability matrix and GPU readback for each supported image format/fallback.
15. **Completion state:** COMPLETE_STATIC

## 0581 — `crates/horizon-client-render/src/gfx/pack_post/rgb_alpha_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `eeaeb172432b41c4626f088d076d0a6af24bad12`
3. **Size:** 4,589 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Tests alpha-channel semantics for three-channel and four-channel shader-pack color attachments.
6. **Dependencies / cross-references:** MRT formats RGB16F/RGB8/RGB32F/RGB32UI/RGB16/RGBA16F; clear values; render-target readback.
7. **Implementation / logic:** Writes, clears and leaves several targets unwritten over two frames, then samples alpha and green to assert three-channel alpha reads as 1 while RGBA16F preserves alpha 0.
8. **Findings:** GPU test only, based on Iris probe values; not executed. Format/backend behavior must be confirmed for wgpu adapters.
9. **RustChunk relevance:** Useful regression evidence for pack texture format mapping and implicit alpha defaults.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, Format-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 and adapter-specific format validation.
12. **Follow-up checks:** Exercise all mapped formats and fallback formats on Vulkan/Metal/Android; verify writes, clears and uninitialized-target policy.
13. **RustChunk implementation mapping:** Color attachment alpha semantics tests
14. **Evidence required before adoption:** Readback matrix by format and backend, with cleared/written/unwritten cases.
15. **Completion state:** COMPLETE_STATIC

## 0582 — `crates/horizon-client-render/src/gfx/pack_post/runtime_length_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `aa049488627de3c7d41dc9dc5db9112d0fa07536`
3. **Size:** 1,908 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Tests runtime-sized GLSL storage-buffer array `.length()` behavior for a pack buffer block.
6. **Dependencies / cross-references:** GLSL 4.30 buffer blocks, std430 layout, `bufferObject.0` resource allocation, shader transpilation and compute/render binding.
7. **Implementation / logic:** Declares a 32-byte storage buffer with a runtime float array and expects `.length()` to return eight entries.
8. **Findings:** Test-only GPU fixture, not run; this is shader-pack GLSL behavior rather than Vanilla client protocol or simulation.
9. **RustChunk relevance:** May inform an isolated GLSL compatibility implementation if runtime array blocks are required.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, GLSL-430
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1; do not make GLSL 4.30 a baseline requirement for the Android vanilla renderer.
12. **Follow-up checks:** Verify buffer byte lengths, array stride, std430 layout, zero-length handling and shader compiler/backend parity.
13. **RustChunk implementation mapping:** Shader-pack storage-buffer reflection tests
14. **Evidence required before adoption:** GPU readback plus parser/reflection assertions for several element types and buffer lengths.
15. **Completion state:** COMPLETE_STATIC

## 0583 — `crates/horizon-client-render/src/gfx/pack_post/shadow_faces_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `12f86447a6355b999132169535f7fbc331b293bc`
3. **Size:** 5,004 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Tests whether the shader-pack shadow pass renders both front- and back-facing terrain faces.
6. **Dependencies / cross-references:** Shadow pipeline, terrain vertex layout, face winding/culling, `gl_FrontFacing` translation and shadow color target.
7. **Implementation / logic:** Synthetic terrain geometry splits opposite windings across the screen; the fragment shader writes red/blue by face orientation and the test expects both in the shadow map.
8. **Findings:** GPU test only and not executed; expectation is derived from an Iris 1.11.7 probe, not a universal renderer rule.
9. **RustChunk relevance:** Potential optional-pack regression contract for shadow culling policy.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, Culling-sensitive
11. **Target-version implications:** BLOCKED pending 1.20.1 renderer mapping and backend verification; vanilla culling and shader-pack culling must remain distinct.
12. **Follow-up checks:** Check winding conversion, front-face definition, shadow pipeline culling, mirrored transforms and API backend parity.
13. **RustChunk implementation mapping:** Shader-pack shadow-face culling tests
14. **Evidence required before adoption:** GPU readback using both windings, multiple transforms, and comparison with intended pack specification.
15. **Completion state:** COMPLETE_STATIC

## 0584 — `crates/horizon-client-render/src/gfx/pack_post/single_side_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a4d96f401f129aa80b52a6ebb7b7a1fd5df0e703`
3. **Size:** 4,057 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Tests lazy A/B allocation and aliasing for color and shadow ping-pong buffers.
6. **Dependencies / cross-references:** Composite/shadow-composite output routing, buffer flips, shadow color targets, frame-to-frame resource binding.
7. **Implementation / logic:** A second texture side is expected only for a buffer written by a composite-style program or explicitly flipped; read-only/unused buffers share A/B views. Two frames check sampled values and texture identity.
8. **Findings:** Test-only GPU fixture and not run. Aliasing must not create read/write feedback loops in other command orders.
9. **RustChunk relevance:** Can guide memory-efficient ping-pong allocation in an optional shader-pack renderer; not a vanilla rendering primitive by itself.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, Resource-lifetime-sensitive
11. **Target-version implications:** BLOCKED pending target renderer/backend validation and 1.20.1 integration design.
12. **Follow-up checks:** Check every read/write/flip combination, multi-pass ordering, resize/history reset, and wgpu alias/feedback validation.
13. **RustChunk implementation mapping:** Shader-pack ping-pong resource allocator tests
14. **Evidence required before adoption:** Resource identity assertions, frame readbacks and validation-layer runs across backends.
15. **Completion state:** COMPLETE_STATIC

## 0585 — `crates/horizon-client-render/src/gfx/pack_post/sky_depth_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9a663d34e98f910e71fd72298b52c0fcece399af`
3. **Size:** 7,891 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Tests shader-pack sky fragment depth and the condition that sky only appears where world depth remains at the far plane.
6. **Dependencies / cross-references:** Sky and celestial shader inputs, reverse-Z depth buffer, GL depth conversion, colortex1 float/half-float fallback.
7. **Implementation / logic:** Checks sky disc and sun fragments read their own `gl_FragCoord.z`, and that sky is visible at far depth but occluded when world depth is nearer; accepts supported half-float rounding neighbors.
8. **Findings:** Synthetic GPU test not run. The test encodes Starling/Horizon depth conventions and Iris probe behavior; not target-version proof.
9. **RustChunk relevance:** Useful for validating sky/depth integration in an optional shader-pack renderer.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, Depth-convention-sensitive
11. **Target-version implications:** BLOCKED pending Vanilla 1.20.1 depth convention and sky pipeline verification.
12. **Follow-up checks:** Verify reverse-Z mapping, depth far/near values, celestial transform, float fallback and occlusion on target GPUs.
13. **RustChunk implementation mapping:** Shader-pack sky depth regression tests
14. **Evidence required before adoption:** Controlled depth fixtures, GPU readback and target-version sky/depth reference.
15. **Completion state:** COMPLETE_STATIC

## 0586 — `crates/horizon-client-render/src/gfx/pack_post/sky_disc_blend_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `12e62f40911de318cdd5052292818f0f96325194`
3. **Size:** 3,910 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Tests the default and pack-overridden blend state for the sky disc output.
6. **Dependencies / cross-references:** `gbuffers_skybasic`, sky render target alpha, shader-pack blend properties and final texture sampling.
7. **Implementation / logic:** The synthetic sky shader writes a fixed RGBA value; default path should preserve it unblended, while pack-wide or per-target blend declarations should alter the result.
8. **Findings:** GPU fixture only, not run; expected values are based on an Iris 1.11.7 probe.
9. **RustChunk relevance:** Optional shader-pack blend-state regression, separate from vanilla sky draw defaults.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, Blend-state-sensitive
11. **Target-version implications:** BLOCKED pending 1.20.1 and blend-state parity checks; do not override vanilla defaults without an explicit pack path.
12. **Follow-up checks:** Check global versus per-buffer precedence, alpha factors, default state and interaction with sky depth.
13. **RustChunk implementation mapping:** Sky shader blend-state tests
14. **Evidence required before adoption:** GPU readback for disabled/default, global blend and per-attachment blend modes.
15. **Completion state:** COMPLETE_STATIC

## 0587 — `crates/horizon-client-render/src/gfx/pack_post/snorm_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `3432c5a1b9db650bf18bd2eb4779df0cbf896cf7`
3. **Size:** 4,922 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Tests signed-normalized shader-pack render target clamping and quantization.
6. **Dependencies / cross-references:** RGBA8_SNORM, RGBA16_SNORM, R16_SNORM formats; adapter format features; pipeline attachment support.
7. **Implementation / logic:** Writes values below −1 and above 1, fractional values and clear colors, then checks SNORM quantization readback; test requests adapter-specific normalized-format features and skips if unsupported.
8. **Findings:** GPU-only and not run. Explicit feature gate means the behavior is conditional on adapter capability; expected data is probe-derived.
9. **RustChunk relevance:** Relevant only if optional packs require SNORM outputs and the backend can support them.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, Format/backend-sensitive
11. **Target-version implications:** BLOCKED pending 1.20.1 and target-device feature discovery; never assume SNORM renderability on Android.
12. **Follow-up checks:** Probe format renderability/filterability, 8/16-bit conversion, rounding and capability fallback on each target GPU.
13. **RustChunk implementation mapping:** SNORM attachment capability and quantization tests
14. **Evidence required before adoption:** Adapter feature matrix and readback tests for supported and unsupported devices.
15. **Completion state:** COMPLETE_STATIC

## 0588 — `crates/horizon-client-render/src/gfx/pack_post/terrain_parts_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `bb7c8a13c5a6a652af5779af710965536a97a56e`
3. **Size:** 16,204 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Tests solid/cutout terrain program routing, fallback, alpha-test thresholds and part failure behavior for shader packs.
6. **Dependencies / cross-references:** Terrain part classification, `gbuffers_terrain[_solid/_cutout]`, vertex color/AO, alphaTestRef, pack properties and pipeline build.
7. **Implementation / logic:** Synthetic strips cover solid, cutout and lava; tests generic fallback, single split-program behavior, failed part coupling, cutout alpha threshold (>0.5), solid alpha preservation, and shared pack-level alphaTest behavior.
8. **Findings:** Large GPU-only test suite not run. Vertex alpha also represents AO, so it must not be conflated with material opacity. The expected behavior comes from Iris probes.
9. **RustChunk relevance:** Potentially important if retaining optional shader-pack terrain routing; not a Vanilla 1.20.1 terrain specification.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, Pipeline/alpha-test-sensitive
11. **Target-version implications:** BLOCKED pending authoritative 1.20.1 terrain/material pipeline evidence and backend tests.
12. **Follow-up checks:** Separate AO from alpha-test semantics; verify split program fallback, threshold boundaries, failed pipeline handling and alphaTestRef in vertex/fragment stages.
13. **RustChunk implementation mapping:** Shader-pack solid/cutout terrain routing tests
14. **Evidence required before adoption:** GPU fixture matrix across generic/split/missing/failing programs and vertex-alpha combinations.
15. **Completion state:** COMPLETE_STATIC

## 0589 — `crates/horizon-client-render/src/gfx/pack_post/translucent_color_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `7442b527d543627445693092882ee5f71465f490`
3. **Size:** 6,909 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Tests that translucent draws sample the preceding deferred scene even when writing the same logical color buffer.
6. **Dependencies / cross-references:** Deferred pass order, terrain translucent stage, ping-pong target selection, legacy gaux alias and blend state.
7. **Implementation / logic:** Covers buffer 4 and its legacy alias, one/two deferred passes, blended/unblended water and repeated frames; compares output against independently calculated colors.
8. **Findings:** GPU fixture not run. Correctness depends on avoiding read/write feedback while preserving scene contents across deferred and translucent stages.
9. **RustChunk relevance:** Useful regression contract for resource hazards and ordering in an optional shader-pack renderer.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, Render-target-feedback-sensitive
11. **Target-version implications:** BLOCKED pending 1.20.1 render graph and wgpu backend validation.
12. **Follow-up checks:** Verify ping-pong selection and bind-group refresh for odd/even deferred stages, blend modes, aliases and frame reuse.
13. **RustChunk implementation mapping:** Shader-pack translucent compositing tests
14. **Evidence required before adoption:** GPU readback plus resource hazard/validation checks for every deferred-count and blend combination.
15. **Completion state:** COMPLETE_STATIC

## 0590 — `crates/horizon-client-render/src/gfx/pack_post/trinary_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `17daf8cd1a215faf2ce1f5a906ac2cca3440f3ef`
3. **Size:** 3,493 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Tests GLSL `min3`, `max3` and `mid3` operations for float, signed-int and unsigned-int scalars/vectors.
6. **Dependencies / cross-references:** GLSL 330 compatibility, `GL_AMD_shader_trinary_minmax` extension parsing/transpilation and fragment outputs.
7. **Implementation / logic:** Builds a synthetic shader with eight component-wise cases and checks hand-calculated minima, maxima and medians.
8. **Findings:** Test-only shader-pack extension case, not run; requires extension support or a deliberate translation/emulation rule.
9. **RustChunk relevance:** Useful only for an optional GLSL extension-compatibility layer.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, GLSL-extension-specific
11. **Target-version implications:** BLOCKED pending target GLSL/compiler support; not part of Vanilla 1.20.1 baseline.
12. **Follow-up checks:** Check extension gating, overloads, vector/scalar types, NaN behavior and emulation correctness where unsupported.
13. **RustChunk implementation mapping:** GLSL trinary min/max extension tests
14. **Evidence required before adoption:** Compiler-level tests and GPU output comparison on native and emulated paths.
15. **Completion state:** COMPLETE_STATIC

## 0591 — `crates/horizon-client-render/src/gfx/pack_post/undrawn_terrain_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2be178922241c8994d7e93962d64e3d25af68888`
3. **Size:** 2,072 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Checks terrain/water handoff flags when a pack contains a composite program but omits terrain-specific gbuffers programs.
6. **Dependencies / cross-references:** `GameInputs.terrain`, shader pack stage loading, `PackPost::has_terrain/has_water` and `try_build`.
7. **Implementation / logic:** Loads a synthetic composite-only pack and asserts the resulting post object reports both terrain and water handoff flags.
8. **Findings:** The module comment describes a no-terrain-program scenario, while the actual assertion checks only `has_terrain/has_water` flags; it does not render pixels to prove draw/no-draw behavior. Preserve this distinction rather than treating it as visual evidence. Test not run.
9. **RustChunk relevance:** Can inform pack/game ownership decisions, but the test alone does not settle actual terrain draw semantics.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, Handoff-semantics-sensitive
11. **Target-version implications:** BLOCKED pending 1.20.1 renderer ownership rules and a pixel-level test that resolves the comment/assertion interpretation.
12. **Follow-up checks:** Trace flag consumers into the game draw loop; add rendered pixel/depth assertions for composite-only, no-program and fallback cases.
13. **RustChunk implementation mapping:** Shader-pack terrain ownership/handoff tests
14. **Evidence required before adoption:** Call-site trace and GPU readback showing exactly which component draws or suppresses terrain and water.
15. **Completion state:** COMPLETE_STATIC

## 0592 — `crates/horizon-client-render/src/gfx/pack_post/unknown_sampler_terrain_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `63c4271b5c91f520adb2e6570173750261f5484f`
3. **Size:** 5,210 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Tests fallback texture-unit binding for unknown samplers and certain color/depth sampler names in terrain gbuffers shaders.
6. **Dependencies / cross-references:** Terrain `GbuffersInputs`, atlas binding at texture unit 0, `colortex0`-`colortex3` aliases, `gdepth` and generated bind groups.
7. **Implementation / logic:** A synthetic atlas has a known RGBA color; a terrain program samples an unknown name, colortex0 and gdepth at different screen columns and checks they all resolve to the atlas in this fixture.
8. **Findings:** Test-only GPU fixture, not run. Fallback binding is a compatibility convention from the cited shader-pack/Iris behavior and must not be mistaken for vanilla resource semantics.
9. **RustChunk relevance:** Potentially useful for shader-pack sampler aliasing, but fallback-to-atlas behavior needs explicit, scoped rules.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, Sampler-fallback-sensitive
11. **Target-version implications:** BLOCKED pending target shader-pack spec and exact mapping table; no general unknown-sampler fallback in vanilla core.
12. **Follow-up checks:** Trace complete sampler table and resource binding order; verify read/write alias behavior and missing sampler diagnostics.
13. **RustChunk implementation mapping:** Shader-pack terrain sampler fallback tests
14. **Evidence required before adoption:** Specification-to-binding table plus GPU tests for atlas, depth, colortex aliases and truly unknown names.
15. **Completion state:** COMPLETE_STATIC

## 0593 — `crates/horizon-client-render/src/gfx/pack_post/weather_depth_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `dc83349922481b7218c54e8e5bce4b61b3dbd8c9`
3. **Size:** 10,870 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Ignored host-GPU oracle for weather transparency, occlusion/discard and depth-buffer invariance.
6. **Dependencies / cross-references:** Weather geometry/pipeline, `rain.depth` property, `gbuffers_weather` and fallback program, resize lifecycle and depth/color readback.
7. **Implementation / logic:** Exercises rain/snow quads across two shader program names and three `rain.depth` settings, repeated and resized targets; expects weather color/occlusion changes but depth remains 0.5.
8. **Findings:** Explicitly `#[ignore]` and requires a host GPU adapter (adapter acquisition unwraps); test was not run. It is an oracle encoded in source, not a verified PASS.
9. **RustChunk relevance:** Potential regression oracle for optional weather shader support and depth ownership.
10. **Decision:** Adaptable; Test-only, Ignored GPU oracle, Shader-pack-specific, Depth-sensitive
11. **Target-version implications:** BLOCKED pending 1.20.1 weather pass and depth-write policy; source does not establish that the target implementation has this pipeline.
12. **Follow-up checks:** Review ignored-test rationale, adapter availability, weather fallback program and depth state across resize/frame transitions.
13. **RustChunk implementation mapping:** Shader-pack weather depth tests
14. **Evidence required before adoption:** Run on supported GPU backends and verify color, occlusion/discard and unchanged depth with independent captures.
15. **Completion state:** COMPLETE_STATIC

## 0594 — `crates/horizon-client-render/src/gfx/pack_post/work_group_fold_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b3ce0c42c1fc76200e7e2a3f657b7fbfe0122256`
3. **Size:** 2,574 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Tests compute dispatch folding when declared work-group count exceeds a backend per-dimension dispatch limit.
6. **Dependencies / cross-references:** GLSL 4.30 compute translation, `workGroups` metadata, wgpu dispatch dimension constraints, built-in work-group IDs and image store.
7. **Implementation / logic:** Declares 70,000×1×2 work groups, then probes the final 64 groups of the second layer; expected output confirms remapped work-group IDs/counts still reflect the declared dispatch.
8. **Findings:** Test-only GPU fixture, not executed. Must distinguish logical declared dimensions from physical folded dispatch geometry.
9. **RustChunk relevance:** Can guide optional shader-pack compute compatibility; not a vanilla gameplay capability.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, Compute-dispatch-sensitive
11. **Target-version implications:** BLOCKED pending selected wgpu version/device limits and 1.20.1 shader feature scope.
12. **Follow-up checks:** Check remapping in all dimensions, built-in ID consistency, overflow, zero extents and actual device dispatch limits.
13. **RustChunk implementation mapping:** Shader-pack compute work-group folding tests
14. **Evidence required before adoption:** GPU readback at over-limit and in-limit dimensions plus property-based mapping checks.
15. **Completion state:** COMPLETE_STATIC

## 0595 — `crates/horizon-client-render/src/gfx/pack_post/world_target_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4d795712b66c858d2c30974c5db6e6c38f9c1170`
3. **Size:** 14,602 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Tests world color/depth target replacement, retained-view content updates, resize behavior and scaled final blitting.
6. **Dependencies / cross-references:** `PackPost` bind groups, world color/depth views, final program, reverse-Z depth sampler, picture/window dimensions and post-processing run.
7. **Implementation / logic:** Replaces color, depth or both at constant size; mutates retained contents; resizes; compares reused pipelines against fresh bindings. Also checks a smaller resolution-scale picture fills the larger window.
8. **Findings:** GPU regression suite, not run. It tests stale binding/resource refresh and is not evidence that replacement works on any target device.
9. **RustChunk relevance:** High-value renderer cache/invalidation contract if building a RustChunk graphics layer.
10. **Decision:** Adaptable; Test-only, Renderer-resource-lifecycle-sensitive, Resolution-scale-sensitive
11. **Target-version implications:** BLOCKED pending 1.20.1 render-target lifecycle and Android GPU verification.
12. **Follow-up checks:** Test bind-group recreation on new views and resized views, update-only content, missing final shader and scaled pixel mapping.
13. **RustChunk implementation mapping:** World render target binding/cache tests
14. **Evidence required before adoption:** Fresh-binding equivalence and full-window readback across colour/depth/resize scenarios.
15. **Completion state:** COMPLETE_STATIC

## 0596 — `crates/horizon-client-render/src/gfx/pack_post/wrong_type_uniform_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d2304fc07503cb24ac25c3a6d0d3a89474efb816`
3. **Size:** 2,570 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Tests built-in GLSL uniform type mismatch behavior in pack programs.
6. **Dependencies / cross-references:** Uniform reflection and type validation for built-ins such as `viewWidth`, `viewHeight` and `fogShape`; program-specific uniform binding.
7. **Implementation / logic:** A synthetic composite shader declares built-in names with incorrect GLSL types and expects those uniforms to be disabled/read as zero; the final stage declares matching types and checks the resulting values.
8. **Findings:** Test-only GPU fixture, not run; behavior is based on Iris 1.11.7 compatibility observations.
9. **RustChunk relevance:** Potential rule for pack uniform reflection; not a vanilla client interface.
10. **Decision:** Adaptable; Test-only, Shader-pack-specific, Uniform-reflection-sensitive
11. **Target-version implications:** BLOCKED pending the target pack specification and 1.20.1 renderer uniform contract.
12. **Follow-up checks:** Build a complete built-in name/type table; test wrong scalar/vector/signedness and ensure one bad declaration cannot corrupt other bindings.
13. **RustChunk implementation mapping:** Shader-pack built-in uniform type tests
14. **Evidence required before adoption:** Reflection-level unit tests and GPU readback for correct and incorrect types.
15. **Completion state:** COMPLETE_STATIC

## 0597 — `crates/horizon-client-render/src/gfx/pack_shadow.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ea9db58ee7a93a8e61453358f365dc2d73b7f5aa`
3. **Size:** 10,856 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Implements shader-pack shadow map and shadow color targets, buffer flipping, clear lifecycle and pre-translucent depth copy.
6. **Dependencies / cross-references:** wgpu textures/views/samplers; `horizon_shaders::Shadow` and `SHADOW_COLORS`; device texture limits; shadow and shadow-composite stages.
7. **Implementation / logic:** Allocates Depth32Float `shadowtex0`, optional `shadowtex1`, up to eight shadow color buffers with shared or doubled A/B views, clear colors and linear LessEqual comparison sampler. Clears lazily on the first frame pass, separately clears untouched buffers, and copies depth before translucent geometry. Android caps each side at 4096.
8. **Findings:** The 4096 Android cap bounds depth storage to roughly 64 MiB per full-size map, before color buffers; 8192 depth alone would be about 256 MiB. Resource count and formats can still be large. Shader-pack-only.
9. **RustChunk relevance:** Reusable as an isolated optional shadow subsystem after target memory/capability policy is redesigned; must not replace vanilla shadow behavior without evidence.
10. **Decision:** Adaptable; Shader-pack-specific, Android-memory-bounded, GPU-resource-heavy
11. **Target-version implications:** BLOCKED pending 1.20.1 shadow semantics and Galaxy A22-class GPU memory/format measurements; optional pack support only.
12. **Follow-up checks:** Measure color+depth memory, check max texture dimension, format renderability, clear behavior, history reset and depth1 copy order; expose safe per-device resolution caps.
13. **RustChunk implementation mapping:** Optional shader-pack shadow target manager
14. **Evidence required before adoption:** Device capability/memory budget, render validation and frame-by-frame clear/copy readbacks.
15. **Completion state:** COMPLETE_STATIC

## 0598 — `crates/horizon-client-render/src/gfx/pack_sky.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b63bb803c96479a6eac04a5479955398c3f4093d`
3. **Size:** 15,955 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Builds vanilla-derived sky geometry and supplies sky/celestial vertex inputs to shader-pack stages.
6. **Dependencies / cross-references:** Horizon sky/star geometry, per-frame sky/fog/sunrise state, celestial atlas UV/color, `pack_uniforms::tilt_matrix`, wgpu vertex/uniform buffers.
7. **Implementation / logic:** Prebuilds horizon-enclosing geometry, sky/void discs, sunset fan, stars and End fan; writes per-frame color/rotation/brightness uniforms and sun/moon triangle vertices. `prepare` orders SKY, optional SUNSET, SUN/MOON, STARS and VOID; End fog switches to a separate fan.
8. **Findings:** The module adapts geometry from the pinned client and embeds probe-derived End fan details. It marks sky far-depth behavior and says sky fragments do not write depth; exact geometry/state is version-bound.
9. **RustChunk relevance:** Useful as a structural reference for an optional pack sky adapter, but target Vanilla sky geometry, celestial sprites and time/fog rules must be re-derived.
10. **Decision:** Adaptable; Shader-pack-specific, Version-bound, Sky/depth-sensitive
11. **Target-version implications:** BLOCKED pending authoritative Minecraft 1.20.1 sky renderer, celestial texture and End fog behavior; do not copy this newer client's geometry as target truth.
12. **Follow-up checks:** Compare 1.20.1 Overworld/Nether/End sky geometry, sun/moon sprite mapping, sunrise, star rotation, void disc, fog and reversed depth.
13. **RustChunk implementation mapping:** Shader-pack sky stage adapter
14. **Evidence required before adoption:** Versioned geometry/state fixtures and screenshots/readbacks against official 1.20.1 behavior.
15. **Completion state:** COMPLETE_STATIC

## 0599 — `crates/horizon-client-render/src/gfx/pack_textures.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `115c79c708ea4ca23fc0846c52cd9bb4f5c97df1`
3. **Size:** 15,000 bytes
4. **Coverage:** single complete read through EOF
5. **Purpose:** Uploads shader-pack custom textures and resolves stage-specific sampler names to image bindings.
6. **Dependencies / cross-references:** `horizon_shaders::CustomTexture/Texture/Texels/Group`; wgpu texture/view formats, device dimensions/features, atlas and lightmap resources.
7. **Implementation / logic:** Resolves image and resource sources; currently maps built-in resources only to dynamic lightmap or block atlas; selects 1D/2D/3D views, sample types, filter/clamp metadata; converts float/int/uint texels to normalized, SNORM, integer or half-float storage; validates size and byte count; binds by stage, name, buffer alias and dimension.
8. **Findings:** Unsupported resources produce notes and are skipped; format fallback to half floats and single-mip texture creation are compatibility choices. Integer width/format mapping and row layout need adapter/spec validation.
9. **RustChunk relevance:** Potentially reusable as an optional custom-texture subsystem; resource identifiers and vanilla atlas/lightmap layouts must be re-derived for 1.20.1.
10. **Decision:** Adaptable; Shader-pack-specific, Format-sensitive, Resource-coverage-limited
11. **Target-version implications:** BLOCKED pending 1.20.1 resource IDs, atlas/lightmap lifecycle, wgpu format feature matrix and Android texture limits.
12. **Follow-up checks:** Test 1D/2D/3D upload, all numeric formats, byte packing, clamping, filterability, alias selection, noise texture and every unsupported resource note.
13. **RustChunk implementation mapping:** Optional shader-pack custom texture loader/binder
14. **Evidence required before adoption:** Known texel byte fixtures, adapter capability matrix and GPU sampling tests for every supported format/dimension.
15. **Completion state:** COMPLETE_STATIC

## 0600 — `crates/horizon-client-render/src/gfx/pack_timing.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `6454bd24ab30c3d6d7a7a3476fb89cb97cfa4526`
3. **Size:** 72,375 bytes
4. **Coverage:** ranges 1–400, 401–800, 801–1200, 1201–1600 and 1601–2000; range 2001–2400 returned empty, confirming EOF before line 2001
5. **Purpose:** Implements nonblocking GPU pass timing, optional pass-part timing, pipeline-statistics counters, frame capture and JSON serialization.
6. **Dependencies / cross-references:** wgpu timestamp/pipeline-statistics query sets and features; queue completion callbacks; async buffer mapping; `serde_json`; F3 overlay/capture consumers; render and compute pass helpers.
7. **Implementation / logic:** Records timestamp pairs with bounded capacity 128; optionally counts up to 32 statistics segments; maps resolved buffers asynchronously in a later frame; keeps 15-sample windows for medians and up to 4096 frames when requested. Alternates detailed timing/counter frames, calibrates fragment counters as pixels or 2×2 quads, tracks pass/part spans, and serializes timing/counter JSON.
8. **Findings:** Timing is unavailable without TIMESTAMP_QUERY; detailed counters/inside-pass/encoder stamps are feature-dependent and may be absent on Android. Pixel-vs-quad calibration only recognizes two observed units; unknown units omit per-pixel ratio. Query capacity can drop excess spans. Unit tests and GPU tests exist but were not run.
9. **RustChunk relevance:** Optional diagnostics only; never a prerequisite for getting the vanilla game running. Could inform profiling after a rendering baseline works.
10. **Decision:** Adaptable; Optional diagnostics, GPU-feature-sensitive, Nonblocking-query lifecycle
11. **Target-version implications:** BLOCKED pending wgpu/API version and target Android GPU feature support; keep off the critical path and disabled gracefully when unsupported.
12. **Follow-up checks:** Validate query resolve alignment/capacity, callbacks/map failures, device loss, timing overlap, pass/part sums, counter calibration, bounded logs and performance cost on Android.
13. **RustChunk implementation mapping:** Optional GPU profiling and capture subsystem
14. **Evidence required before adoption:** Cross-backend timing tests, known GPU workloads, supported/unsupported feature paths and capture round-trip tests.
15. **Completion state:** COMPLETE_STATIC
