# RustChunk — Architecture Discovery Method

## 1. Purpose and boundary

This document defines how RustChunk will discover the architecture of the pinned Starling source before proposing RustChunk architecture pillars. It is a research and evidence protocol, not an implementation plan and not a declaration that Starling is suitable for Minecraft 1.20.1.

The confirmed RustChunk target is **Minecraft Java Edition 1.20.1 Vanilla**. The practical goal is the simplest technically reliable route to a playable Android game. The reference device is a **Samsung Galaxy A22 4G, 6 GB RAM, 128 GB storage**.

The pinned Starling snapshot identifies itself as v0.9.0 and Minecraft Java Edition 26.3. Treat the two Minecraft versions as different targets. Any direct reuse or compatibility claim must be proven against 1.20.1. No Forge assumption may be introduced into the first target.

This stage is limited to preparing the discovery method and recording a complete structural inventory. It does not authorize reading all source contents, assigning Ledger review IDs, choosing architecture pillars, creating project code, building APKs, or changing the pinned reference.

## 2. Immutable source and evidence baseline

Primary reference:
- Repository: `rustchunkedition-blip/starling-fork`
- Observed branch: `starling`
- Commit: `0e5bb58a44efa8e38ee067172a11e3c573829976`
- Recursive tree SHA: `6acb102d50d80693b093ea955441659e2e438a09`
- Snapshot labels: Starling v0.9.0 / Minecraft Java Edition 26.3
- Tree: 12,916 entries, 11,727 blobs, 1,189 trees, 180,651,889 blob bytes, `truncated=false`.

The exact path/SHA/size record for every tree entry is stored in `STARLING_TREE_MANIFEST.tsv`; its structural summary is in `STARLING_SOURCE_INVENTORY.md`. Re-fetch and verify the commit, tree SHA, complete-tree flag and selected blob metadata before each source-study batch. A branch label alone is never sufficient provenance.

Use an evidence classification for every claim:
- **Source-confirmed:** verified in the complete contents of the cited source file(s).
- **Manifest-confirmed:** verified only from Git tree path/type/SHA/size or package/build metadata.
- **Documentation claim:** asserted by README or documentation but not yet independently verified.
- **Runtime-confirmed:** observed in a named build/test/runtime execution with reproducible procedure and artifact/log.
- **Inference:** plausible interpretation supported by evidence, explicitly marked as inference.
- **Unknown / blocked:** evidence is incomplete, unavailable, contradictory or out of scope.

Do not promote a documentation claim or inference to source-confirmed/runtime-confirmed without the corresponding evidence. Every diagram edge must be labeled with its evidence basis or marked as a hypothesis.

## 3. Discovery sequence

### Phase 0 — Pin, scope and integrity

Before discovery work:
1. Verify exact repository owner/name and read-only treatment of Starling.
2. Verify immutable commit SHA and recursive tree SHA.
3. Verify the recursive tree is complete and not truncated.
4. Verify selected path, blob SHA and exact byte size before reading a file.
5. Record source changes, missing paths, gitlinks, generated artifacts and vendored boundaries explicitly.
6. Re-check the active RustChunk audit branch and that `main` has not moved before any write.

A changed commit/tree invalidates the prior path inventory for subsequent source claims. Create a new pin event before proceeding.

### Phase 1 — Structural inventory

**Status: completed for the pinned Git tree only.**

The source inventory records every blob and tree entry with path, object kind, SHA, and blob size. It also summarizes top-level groups, file suffix counts and the 75 immediate crate directories under `crates/`.

Use this inventory to choose investigation clusters. Do not assign review IDs or mark source files reviewed from path metadata. Exclude or separately classify docs, media, generated files, binary assets, third-party inputs, fixtures, benchmarks, packaging and tooling.

### Phase 2 — Build-system and dependency graph

Inspect build and package metadata under the active review authorization:
- Workspace manifests, member lists, local path dependencies, build-dependencies, dev-dependencies and target-specific dependencies.
- Feature flags, optional dependencies, `cfg(target_os/target_arch)`, target triples and conditional compilation.
- Rust toolchain pin, Cargo configuration, build scripts, native link directives and environment variables.
- Gradle/Android plugin files, Android manifests, NDK/CMake/ndk-build files, Java/Kotlin build files, native packaging and ABI filters where present.
- CI workflow definitions, build matrices, artifact names, signing and release pipeline definitions.
- Submodules/gitlinks, vendored dependencies, generated code and package provenance.
- License files, copyright notices and source-of-origin records.

Deliver a dependency register with direct/transitive relationships, version, feature/target conditions, license/provenance, build role, runtime role (only when confirmed), and 1.20.1/Android risk. Build a directed graph from verified manifest edges. Keep build-time dependencies separate from runtime dependencies and test-only tooling separate from app dependencies.

Do not equate Cargo workspace membership with inclusion in the Android APK. Verify actual target builds and linking paths.

### Phase 3 — Module responsibility and API boundaries

Review source files in bounded authorized batches. For each file, record:
- responsibility evidenced by its contents;
- public types/functions/traits and their callers/consumers;
- data structures, serialization formats and invariants;
- error propagation, logging and recovery;
- concurrency, ownership and thread-affinity assumptions;
- state lifecycle and persistence responsibility;
- target/platform gates and compile-time feature conditions;
- dependencies and reverse dependencies;
- whether it participates in app startup, normal gameplay, tooling, tests, packaging or optional features;
- relevant version-specific assumptions and evidence gaps.

Build a module map with verified edges only. Distinguish public API from implementation detail, and stable boundaries from incidental internal coupling. Large files and generated modules must be split into inspectable logical units without losing whole-file coverage.

### Phase 4 — Runtime and data-flow traces

Trace the real lifecycle as separate flows; do not infer a call chain from directory names:
1. App process cold start, Android activity/service lifecycle and configuration changes.
2. First-run onboarding, settings/profile setup and persistent storage access.
3. Account authentication/session acquisition, token storage and refresh (secrets must never be copied into audit records).
4. Minecraft runtime acquisition/preparation, asset/library retrieval, version metadata resolution and offline/error behavior.
5. Game process creation or embedded-runtime startup, arguments, environment, working directory and process ownership.
6. Client initialization, window/surface creation, renderer/device selection and resource loading.
7. Input path from touch/controller/keyboard/sensor to game actions, focus and pause/resume handling.
8. Main loop, simulation/tick scheduling, rendering, audio and network event flow.
9. World creation, save/load, autosave, app backgrounding, process death and recovery.
10. Multiplayer connection, protocol/session boundaries and disconnect handling.
11. Shutdown, child-process cleanup, native resource release and crash handling.
12. Update/install path, profile/data migration and rollback behavior.

For every flow, create a sequence diagram or ordered trace with entry point, participating modules, thread/process, inputs/outputs, state owner, failure modes and evidence citations. Mark unproven steps as hypotheses. Where execution is not available, label the result a static trace, not runtime proof.

### Phase 5 — Android and native integration boundary

Locate and verify:
- Android application/package entry points and manifest declarations;
- minimum/target SDK and permission model;
- supported ABIs and per-ABI native libraries;
- Rust target triples, NDK toolchain, linker and C/C++ build integration;
- JNI/FFI boundary and data ownership across languages;
- Android Activity/Surface lifecycle, focus, pause/resume and configuration change handling;
- graphics instance/device/surface/swapchain and backend choice;
- audio, touch, text input/IME, clipboard, vibration, controller and sensor paths;
- storage model, scoped storage, save location, file picker/content URI handling;
- background work, foreground services, process limits, memory pressure and thermal/performance controls;
- APK/AAB assembly, split APKs, signing, update and installation path.

For each interface, record the caller/callee, ABI/signature, ownership/lifetime, synchronization, error mapping and test evidence. Do not assume the Android path is the same as desktop merely because it shares a crate.

### Phase 6 — Minecraft 1.20.1 compatibility delta

Create a version-delta matrix comparing the pinned 26.3-oriented source assumptions with the required 1.20.1 target. Investigate, at minimum:
- game classes/structures and client bootstrap assumptions;
- protocol version, packets, registries, identifiers and serialization;
- item/block/entity/world-generation behavior and data formats;
- resource/asset indexes, libraries, version manifests and mappings;
- datafixer and save compatibility;
- rendering pipeline, shaders, graphics requirements and resource formats;
- input and UI behavior;
- authentication/session services and launcher/runtime requirements;
- optional mod APIs, loaders and mod compatibility;
- build-time generated data and version-conditioned tables.

Use authoritative 1.20.1 inputs and lawful provenance. Separate exact incompatibilities from unknowns. Record the proposed validation/test for every delta. Do not use 26.3 test fixtures as proof of 1.20.1 parity.

### Phase 7 — Reuse and implementation suitability assessment

Classify each reviewed component independently:
- **Reuse candidate:** potentially usable with minimal changes, pending license, target and test validation.
- **Adapt candidate:** behavior/code may be retained with a defined interface or version/platform adaptation.
- **Concept/pattern only:** design insight may inform an independent implementation.
- **Rewrite required:** relevant responsibility, but implementation cannot safely or lawfully be reused or is too tightly bound to the wrong target.
- **Exclude:** outside the first playable target or not worth carrying.
- **Undetermined:** evidence or project decisions remain insufficient.

The RustChunk Ledger's approved primary decisions remain authoritative: Essential, Adaptable, Rewrite required, Unnecessary, Undetermined. The labels above explain how the discovery report discusses candidates; do not create a second conflicting decision system. Every conclusion must state the target, reason, source evidence, license/provenance status, downstream effects and residual uncertainty.

Do not copy third-party or Minecraft proprietary code/assets into RustChunk based solely on technical usefulness. Verify licensing and redistribution rights first. The public RustChunk repository must contain only permitted material.

### Phase 8 — Architecture options and pillar proposal

Only after Phases 0–7 have sufficient evidence, prepare at least one coherent candidate architecture and alternatives where meaningful. The proposal must include:
- component/pillar map and responsibility boundaries;
- process/thread and platform boundaries;
- dependency direction and interface contracts;
- startup-to-first-world flow;
- runtime/Java arrangement and game-version strategy;
- rendering/input/storage/networking boundaries;
- asset and dependency provenance strategy;
- build, package, update and diagnostics approach;
- first-playable milestone and out-of-scope features;
- risks, unknowns, alternatives and reversal costs;
- validation plan on the Galaxy A22 4G baseline.

Each proposed pillar must specify its purpose, non-responsibilities, public interfaces, dependency direction, lifecycle/ownership, target assumptions, tests, measurable acceptance criteria and risks. The user reviews and explicitly approves the pillar map before implementation. A discovery report is not implementation authorization.

## 4. Investigation workstreams

Use these workstreams to organize evidence. They are questions, not presumed modules or approved pillars.

| Workstream | Questions |
|---|---|
| Android shell / launcher | What process and component owns the app lifecycle, UI, settings, profiles and packaging? |
| Runtime provisioning | How is the Java runtime obtained, selected, invoked and cleaned up? |
| Game bootstrap | Where are version metadata, libraries, arguments and client entry points resolved? |
| Rendering / graphics | What backend is used, where are surface/device resources created, and what is Android-specific? |
| Input / interaction | How do touch, IME, controller and sensors reach game actions? |
| Game client / simulation | Which crates own client state, tick loop, entities, world and rendering responsibilities? |
| Protocol / multiplayer | Which protocol version and network/session components are assumed? |
| Storage / persistence | Where are profiles, saves, assets, settings and caches stored and migrated? |
| Account / security | What is the authentication/session model, secret boundary and token lifecycle? |
| Mods / extensions | What formats, runtime hooks, native interfaces and compatibility guarantees exist? |
| Assets / resources | What is fetched, transformed, cached, packaged, licensed or generated? |
| Build / release | How are Android ABIs built, packaged, signed, updated and diagnosed? |
| Tests / parity | Which tests are deterministic unit, fixture, integration, device, protocol or end-to-end tests? |
| Third-party / legal | What source, version, license, notices and redistribution restrictions apply? |

## 5. Required discovery artifacts

Maintain these outputs on `audit/initial-review`:
1. `STARLING_TREE_MANIFEST.tsv` — complete pinned Git-tree path/type/SHA/size inventory.
2. `STARLING_SOURCE_INVENTORY.md` — structural summary and explicit inventory limitations.
3. `ARCHITECTURE_DISCOVERY.md` — this method and workstream checklist.
4. Dependency register — workspace, target, runtime and test relationships with provenance.
5. Module/API map — responsibilities, public interfaces, verified dependencies and boundaries.
6. Runtime sequence maps — startup, preparation, game lifecycle, input, render, storage, network and shutdown.
7. Android integration map — application entry, lifecycle, native bridge, ABIs, graphics and packaging.
8. Minecraft 1.20.1 delta matrix — verified incompatibilities, unknowns and validation tasks.
9. Reuse/adapt/rewrite/exclude matrix — source-grounded and license-aware.
10. Risk/unknown/decision register — severity, evidence, owner/decision needed and downstream impact.
11. Pillar proposal — options, interfaces, acceptance criteria and explicit user decision gate.

Artifacts 4–11 are **not yet complete**. Their creation and content review must remain within the user's explicit authorization rules.

## 6. Source-review authorization and checkpoint discipline

The authorization rules are unchanged:

| Authorization | Source files | 25-file checkpoints |
|---|---:|---:|
| Ordinary | 50 | 2 |
| Exceptional | 100 | 4 |
| Global | 200 | 8 |

One reviewed source file produces one detailed Ledger record. Stop at the active authorization boundary; never read ahead. At each 25-file checkpoint, finish records and related docs, commit on `audit/initial-review`, read every changed file back, verify blob SHA/byte size/field labels and values/EOF/source evidence/Index-Ledger alignment/branch state, then continue only on PASS. A checkpoint is a verification boundary, not a fresh authorization boundary. A 50-file report boundary within an active 100/200 grant does not terminate that grant. Each Ledger file is independently capped at 200 records.

Do not create review IDs for paths solely because they appear in the structural Manifest. Record only what was actually reviewed. Use the approved 15-field Ledger schema and append-only QA log.

## 7. QA exit criteria for architecture discovery

Discovery is ready for a pillar proposal only when:
- the commit/tree identity and inventory are current and reproducible;
- every in-scope source file is accounted for as reviewed, blocked or explicitly excluded;
- the workspace/build graph is evidence-backed and separates app/runtime/tool/test targets;
- key public interfaces and dependency directions are documented;
- Android application lifecycle and native integration boundaries are traced;
- the startup-to-first-world and shutdown paths are traced to the extent the code and test environment allow;
- 1.20.1 compatibility deltas and unresolved version risks are explicit;
- test evidence is classified by actual test type and execution status;
- dependencies, licenses, assets and redistribution constraints are recorded;
- reusability recommendations cite source evidence and distinguish conceptual reuse from code reuse;
- all high-risk unknowns and decision points are visible;
- the pillar proposal contains boundaries, contracts, tests and measurable acceptance criteria;
- checkpoint commits and read-back QA pass, and no out-of-scope files were inspected.

If runtime or device execution is unavailable, the report must say so and lower its claims accordingly. Static analysis cannot satisfy a runtime/device criterion.

## 8. Explicit non-goals of this stage

This document and its accompanying inventory do not:
- establish a completed audit of Starling's source contents;
- prove any Starling feature works on Android or on the Galaxy A22;
- prove Starling supports Minecraft 1.20.1;
- select or approve RustChunk architecture pillars;
- authorize source review beyond the active user grant;
- authorize copying code, data, assets or dependencies;
- create RustChunk code, builds, APKs or releases;
- authorize writing to `main`, Old or the Starling reference repository.

**Current result:** discovery method prepared; structural tree inventory completed for the pinned snapshot; source-content review and runtime validation remain unstarted.
