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
