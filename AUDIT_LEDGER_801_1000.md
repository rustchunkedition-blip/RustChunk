<!-- 200-ID audit window 0801–1000; current Exceptional 100-file grant authorizes 0801–0900 only. IDs 0901–1000 require a separate explicit grant. -->

# RustChunk — Starling Source Audit Ledger (0801–1000)

Source repository/ref: `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`  
Pinned recursive tree: `6acb102d50d80693b093ea955441659e2e438a09`  
RustChunk repository/branch: `rustchunkedition-blip/RustChunk` / `audit/initial-review`

This is the single cumulative Ledger for the full 200-ID window 0801–1000. The current user authorization covers only IDs 0801–0900 (the first 100-ID half). IDs 0901–1000 are not authorized and must not be fetched or inspected until a separate explicit grant is issued.

At the initial freeze, IDs 0801–0900 are selected in the Master Register as `UNREVIEWED`. No source contents have yet been reviewed for this window. Add exactly one fully populated 15-field record per authorized source, in ID order, only after fetching the pinned blob, validating its exact SHA and byte size, and reading through EOF (or using the approved evidence method for a non-text file). The four current checkpoints are 0801–0825, 0826–0850, 0851–0875 and 0876–0900. Each checkpoint must be committed, read back and independently QA-verified before continuing.

The filename identifies the complete 200-ID window, not the current number of records. Maximum capacity: 200 records.

## 0801 — `crates/horizon-world/src/active_effect_tick.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `29011b999aa9716d9331b6924386638c67ae18c2`
3. **Size:** 7,499 bytes
4. **Coverage:** 1–209 EOF (209 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Ticks active effects through separate server and client paths: server callbacks, inactive-effect removal and periodic updates; client ambience/invisibility particle cadence, particle selection and spawn positions.
6. **Dependencies / cross-references:** LivingEntity effect instances, effect definitions, level/world hooks, RNG and Java-compatible map iteration.
7. **Implementation / logic:** Iteration and mutation order plus RNG draw count are observable. The server/client split and callback timing depend on Starling 26.3 contracts.
8. **Findings:** Adapt the lifecycle pattern only after comparing 1.20.1 duration boundaries, periodic update cadence, particle rules and callbacks.
9. **RustChunk relevance:** 1.20.1 LivingEntity active-effect ticking and client effect particles.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, RNG, Client-particles, Java-collection; **Reason:** Adapt the lifecycle pattern only after comparing 1.20.1 duration boundaries, periodic update cadence, particle rules and callbacks.
11. **Target-version implications:** Verify Java map ordering/mutation, callback sequence, RNG draws, duration expiry and periodic update timing.
12. **Follow-up checks:** LivingEntity active-effect ticking and client effect-particle emission.
13. **RustChunk implementation mapping:** Target-source comparison, controlled random vectors, callback traces and server/client parity.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0802 — `crates/horizon-world/src/active_effects.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ca4f194a8a48c00b95fa1b495f99e246088e5ef3`
3. **Size:** 5,768 bytes
4. **Coverage:** 1–173 EOF (173 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Owns active effect entries and dirty state; add, update, force-replace, remove, clear and aggregate blend-factor operations.
6. **Dependencies / cross-references:** Effect instances and registry, lifecycle callbacks, entity side and Java-compatible map semantics.
7. **Implementation / logic:** Several operations mutate before callbacks; errors can leave partial state. Force replacement, remove-without-update and server-only clear are distinct paths.
8. **Findings:** Reuse the lifecycle separation, not the newer callback contract, until exact 1.20.1 behaviour is proven.
9. **RustChunk relevance:** 1.20.1 active MobEffect collection and add/update/remove notifications.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Effect-lifecycle, Callback-order, Java-collection; **Reason:** Reuse the lifecycle separation, not the newer callback contract, until exact 1.20.1 behaviour is proven.
11. **Target-version implications:** Test callback order under failure, no-op removal, force replacement, clear semantics, dirty transitions and map iteration.
12. **Follow-up checks:** LivingEntity active effect collection and lifecycle hooks.
13. **RustChunk implementation mapping:** 1.20.1 callback traces and failure-injection tests for all mutation paths.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0803 — `crates/horizon-world/src/attribute_health.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d4db63012347104d51b6fe7987aba34d0b5a9da6`
3. **Size:** 5,135 bytes
4. **Coverage:** 1–139 EOF (139 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Connects max-health and max-absorption attributes to shared health operations, observer updates and death state.
6. **Dependencies / cross-references:** Attribute handles, synchronized float storage, LivingEntity/Player hooks and absorption storage.
7. **Implementation / logic:** Health mutation uses observer-backed synced data; absorption follows separate storage because Player synchronization differs.
8. **Findings:** Reuse attribute-derived maxima vs health mutation separation, while preserving Player/non-Player storage exactly as 1.20.1 does.
9. **RustChunk relevance:** LivingEntity health/max-health and Player absorption.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Entity-health, Synced-state, Version-specific; **Reason:** Reuse attribute-derived maxima vs health mutation separation, while preserving Player/non-Player storage exactly as 1.20.1 does.
11. **Target-version implications:** Verify identifiers, clamping/heal semantics, death threshold, Player absorption sync and observer order.
12. **Follow-up checks:** Target LivingEntity health helpers and Player absorption fields.
13. **RustChunk implementation mapping:** Target source comparison and boundary fixtures for clamp, heal, death and sync notifications.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0804 — `crates/horizon-world/src/attribute_map.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4f8cc457f6e7ce8081ee282fa461ba8f4f0018b8`
3. **Size:** 5,943 bytes
4. **Coverage:** 1–184 EOF (184 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Generic attribute map with supplier prototypes, lazy instance creation, dirty update collection and synchronization queues.
6. **Dependencies / cross-references:** Attribute definitions/suppliers, mutable instances, entity callbacks and attribute packets.
7. **Implementation / logic:** Read-only queries do not instantiate or dirty values; reset touches existing instances; creation is explicit. Modification enters update queue before later sync checks.
8. **Findings:** Useful model for lazy instances and dirty updates; exact queue order, iteration and callback-failure behaviour need 1.20.1 parity.
9. **RustChunk relevance:** AttributeMap/AttributeInstance and entity attribute updates.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Attribute-cache, Mutation-order, Sync-queues; **Reason:** Useful model for lazy instances and dirty updates; exact queue order, iteration and callback-failure behaviour need 1.20.1 parity.
11. **Target-version implications:** Test cache miss vs creation, read-only queries, reset, queue order, sync filters and partial state after callback failure.
12. **Follow-up checks:** Target AttributeMap and outgoing attribute synchronization.
13. **RustChunk implementation mapping:** Trace comparisons for create/modify/queue ordering and injected callback errors.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0805 — `crates/horizon-world/src/attribute_updates.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f97f6477f592b48cb01424d41c6310775686d254`
3. **Size:** 2,310 bytes
4. **Coverage:** 1–57 EOF (57 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Dispatches changes for max health, max absorption, entity scale and server-side waypoint range.
6. **Dependencies / cross-references:** Attribute kinds, LivingEntity/Player mutation hooks, dimension refresh and waypoint manager.
7. **Implementation / logic:** Each branch has ordered world calls; waypoint resolves manager before reading attribute and tracks only positive range.
8. **Findings:** Only kinds present in Vanilla 1.20.1 may be ported; later waypoint/scale integrations must not leak into target registries.
9. **RustChunk relevance:** 1.20.1 attribute-change dispatch for living entities and dimensions.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Entity-attribute-dispatch, Server-only, Version-specific; **Reason:** Only kinds present in Vanilla 1.20.1 may be ported; later waypoint/scale integrations must not leak into target registries.
11. **Target-version implications:** Compare target registry keys, health/absorption clamp, dimension refresh timing and server-only side effects.
12. **Follow-up checks:** Target-version attribute update dispatcher.
13. **RustChunk implementation mapping:** Registry inventory and callback-order tests for every retained attribute.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0806 — `crates/horizon-world/src/attributes/entity.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `bde696fba47fcb3c3f0b96d237d620904245546b`
3. **Size:** 31,942 bytes
4. **Coverage:** 1–815 EOF (815 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Attribute catalogue with IDs/default rows, JSON import, data-version metadata, mod-added attributes, template copying, bound widening and lazy entity instances.
6. **Dependencies / cross-references:** Attribute registry, JSON resources, modifier definitions, mod IDs and entity instance storage.
7. **Implementation / logic:** Mod attributes sort after vanilla entries; lazy ensure copies supplier data and queues update/sync; observer edits and reset-existing-only rules affect state.
8. **Findings:** Catalogue concepts are useful, but Starling 26.3 + NeoForge extensions do not define the 1.20.1 Vanilla attribute list or wire order.
9. **RustChunk relevance:** 1.20.1 vanilla attribute registry/defaults and entity attribute synchronization.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Registry-data, Mod-extension, Version-specific, Sync-order; **Reason:** Catalogue concepts are useful, but Starling 26.3 + NeoForge extensions do not define the 1.20.1 Vanilla attribute list or wire order.
11. **Target-version implications:** Verify target IDs/order/defaults, data-version gates, template copy, bounds, lazy instances and packet ordering; exclude mod additions.
12. **Follow-up checks:** Target-version attribute registry and entity attribute update packet.
13. **RustChunk implementation mapping:** Target registry/source comparison and packet fixtures; prove mod attributes absent from baseline.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0807 — `crates/horizon-world/src/attributes/live.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0c4c082404a20cd6b17ba02ff890195957d56cf6`
3. **Size:** 15,165 bytes
4. **Coverage:** 1–461 EOF (461 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Live attribute keys/handles, owner identity, cached/computed values, modifier mutation and update/sync queues.
6. **Dependencies / cross-references:** Shared attribute catalogue, entity-owned instances, modifier identities and effect modifiers.
7. **Implementation / logic:** Key identity uses catalogue pointer plus ID; handles include owner identity/index. Dirty cached reads, recomputation and permanent effect modifier add/remove have distinct effects.
8. **Findings:** Preserve observable owner isolation, identity and invalidation; Rc/pointer representation itself is not a Java contract.
9. **RustChunk relevance:** AttributeMap/Instance runtime values and effect-driven modifiers.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Attribute-identity, Dirty-cache, Effect-modifiers, Java-map; **Reason:** Preserve observable owner isolation, identity and invalidation; Rc/pointer representation itself is not a Java contract.
11. **Target-version implications:** Verify foreign-catalogue refusal, owner isolation, dirty cache transitions, effect add/remove and queue behaviour.
12. **Follow-up checks:** Target attribute instance store and MobEffect attribute integration.
13. **RustChunk implementation mapping:** Known-value and identity tests including dirty-cache and cross-entity isolation.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0808 — `crates/horizon-world/src/attributes/mod.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `1508becbc73d982ec476d297a6a697eee70c2c6d`
3. **Size:** 14,730 bytes
4. **Coverage:** 1–450 EOF (450 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Modifier operations, attribute bounds, dirty caching, permanent/transient sets, value calculation and packed/apply state.
6. **Dependencies / cross-references:** AttributeModifier operations, modifier collections, observers, IDs and persistence helpers.
7. **Implementation / logic:** Value order is additive, then base multipliers, then total multipliers. Arc identity and observer timing affect behaviour.
8. **Findings:** Math is reusable only after exact 1.20.1 operation order, Java floating-point, identity and persistence parity; newer tooltip/definition fields are not assumed.
9. **RustChunk relevance:** AttributeModifier.Operation, AttributeInstance value calculation and modifier persistence.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Attribute-math, Modifier-order, Numeric-parity, Dirty-cache; **Reason:** Math is reusable only after exact 1.20.1 operation order, Java floating-point, identity and persistence parity; newer tooltip/definition fields are not assumed.
11. **Target-version implications:** Compare result bits, NaN/signed-zero/bounds, transient replacement, pack/apply merge, identity and dirty caching.
12. **Follow-up checks:** Target AttributeInstance and modifier operations/persistence.
13. **RustChunk implementation mapping:** Bitwise numeric fixtures and mutation/observer traces against 1.20.1.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0809 — `crates/horizon-world/src/attributes/operation_map.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `faa15209446efb386de513c75a4b57a84bd95dac`
3. **Size:** 3,133 bytes
4. **Coverage:** 1–104 EOF (104 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Specialized open-addressed modifier map with linear probing, growth/shrink, deletion-cluster repair and clone/replace.
6. **Dependencies / cross-references:** Attribute operation slots, modifier hashes and value-calculation traversal.
7. **Implementation / logic:** Slot traversal is preserved because it changes floating-point summation; hashing, capacity and rehash resemble a Java/FastUtil map.
8. **Findings:** Do not replace by unordered storage unless traversal and result bits are proven identical; a direct target rewrite may be needed.
9. **RustChunk relevance:** AttributeInstance modifier storage and calculation order.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** OpenHashMap, Floating-point-order, Iteration-order; **Reason:** Do not replace by unordered storage unless traversal and result bits are proven identical; a direct target rewrite may be needed.
11. **Target-version implications:** Compare collisions, insert/delete, growth/shrink, clone/replace and final sums bit-for-bit.
12. **Follow-up checks:** Target operation-specific modifier map or proven deterministic equivalent.
13. **RustChunk implementation mapping:** Reference Java collection fixtures and exact floating-point comparisons.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0810 — `crates/horizon-world/src/bin/worldgen_parity.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `eaf585023aaded9e38ae0ab7ab08221f090ea97a`
3. **Size:** 31,491 bytes
4. **Coverage:** 1–915 EOF (915 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** CLI differential parity harness reads JSON scenarios and emits scalar bit patterns and intermediate traces for worldgen algorithms.
6. **Dependencies / cross-references:** Noise/router/density, climate, aquifer, tags, block support, deterministic RNG and JSON CLI.
7. **Implementation / logic:** A diagnostics surface rather than gameplay code or runtime dependency; source tests were read but not executed.
8. **Findings:** Potential inspiration for later QA fixtures, but unnecessary for first-playable Android Vanilla runtime; scenarios are Starling-specific.
9. **RustChunk relevance:** No runtime mapping; optional target-version parity tooling only.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Worldgen-parity, CLI-harness; **Reason:** Potential inspiration for later QA fixtures, but unnecessary for first-playable Android Vanilla runtime; scenarios are Starling-specific.
11. **Target-version implications:** Build a 1.20.1 oracle first; compare scenario schema, random stream, floating bits and trace ordering.
12. **Follow-up checks:** Optional developer-only parity runner, not Android game runtime.
13. **RustChunk implementation mapping:** Known 1.20.1 reference outputs and reproducible trace fixtures.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0811 — `crates/horizon-world/src/block_collision_scan.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4e50194f5564097bca7c3fed02cba69eef6bba9f`
3. **Size:** 19,931 bytes
4. **Coverage:** 1–511 EOF (511 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Lazy cursor scans a padded block volume for collision candidates through section facts and contextual voxel shapes.
6. **Dependencies / cross-references:** Chunk/section lookups, block-state collision shape, entities and world-boundary hooks.
7. **Implementation / logic:** X advances fastest; budget includes skipped cells; empty/non-reaching sections skip; chunk/state data is cached across rows; missing chunks have a distinct path.
8. **Findings:** Architecture seam only, not a drop-in 1.20.1 BlockCollisions implementation; loaded-chunk and shape semantics are critical.
9. **RustChunk relevance:** Entity/block collision iteration, chunk section traversal, suffocation and contextual VoxelShape queries.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Collision, Chunk-availability, Java-iteration-order, Version-specific; **Reason:** Architecture seam only, not a drop-in 1.20.1 BlockCollisions implementation; loaded-chunk and shape semantics are critical.
11. **Target-version implications:** Compare traversal order, missing chunks, section flags/cache lifetime, fast paths, iterator termination and AABB boundaries.
12. **Follow-up checks:** Target BlockCollisions/entity collision iterator.
13. **RustChunk implementation mapping:** 1.20.1 traversal fixtures around chunk borders, fluids and contextual shapes.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0812 — `crates/horizon-world/src/block_entities.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9c836cfd93a5206a904cb176791ed71b6feeccc0`
3. **Size:** 3,830 bytes
4. **Coverage:** 1–99 EOF (99 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Stores pending block-entity NBT and materialized payloads during proto-chunk processing, with position resolution, relocation and save serialization.
6. **Dependencies / cross-references:** ProtoChunk maps, NBT tags, chunk coordinates and active block entity instances.
7. **Implementation / logic:** Position parsing accepts multiple numeric types and floors floats; absent coordinates default; active entries suppress pending duplicates; pending_mut does not re-key automatically.
8. **Findings:** Useful separation of pending and instantiated entities; numeric coercion, defaults and duplicate precedence must match target 1.20.1.
9. **RustChunk relevance:** ProtoChunk pending block entities and NBT load/save.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Proto-chunk, NBT, Block-entity-state; **Reason:** Useful separation of pending and instantiated entities; numeric coercion, defaults and duplicate precedence must match target 1.20.1.
11. **Target-version implications:** Check accepted NBT types, floor vs truncation, missing coordinates, relocation, duplicate precedence, rekey behaviour and save order.
12. **Follow-up checks:** Target ProtoChunk pending block entity storage.
13. **RustChunk implementation mapping:** Malformed/alternate numeric NBT fixtures and save-load target comparisons.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0813 — `crates/horizon-world/src/block_entity_push.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `986d12b6520de647a1c9145c23c8e31b3e0ba768`
3. **Size:** 2,751 bytes
4. **Coverage:** 1–75 EOF (75 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Pushes entities upward when a block transition adds collision volume, using new-only voxel-shape space.
6. **Dependencies / cross-references:** Old/new states and shapes, nearby entity query, live bounding boxes and move hooks.
7. **Implementation / logic:** Reads old then new shape; queries entities in new-only region; re-reads each live bounding box before moving later entities because earlier pushes can move them.
8. **Findings:** Preserve query order and live bounds; otherwise push positions and overlap outcomes change.
9. **RustChunk relevance:** Block update helper for entities intersecting newly occupied shapes.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Collision, Entity-order, Mutation-order; **Reason:** Preserve query order and live bounds; otherwise push positions and overlap outcomes change.
11. **Target-version implications:** Compare shape subtraction, query bounds/order, live box reads, collision offset and movement effects.
12. **Follow-up checks:** Target block-state transition/entity collision response.
13. **RustChunk implementation mapping:** Deterministic multi-entity test scenes against 1.20.1.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0814 — `crates/horizon-world/src/block_landing.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a71c752c5cd54a74edecbf6f1ceba9eabcff78a9`
3. **Size:** 16,614 bytes
4. **Coverage:** 1–474 EOF (474 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Per-block landing/trampling rules for falling blocks and entity step/fall interactions: hay, honey, slime, powder snow, dripstone, farmland and turtle eggs.
6. **Dependencies / cross-references:** Block states/tags, entity damage, sounds/events, RNG, gamerules and spawn protection.
7. **Implementation / logic:** Applies damage, bounce/slide, sounds/events, farmland probabilities and turtle-egg breaks with order-sensitive RNG and early returns.
8. **Findings:** Many mechanics are Vanilla concepts, but 26.3 contains later entries; only blocks, probabilities, exclusions and events in 1.20.1 may be ported.
9. **RustChunk relevance:** FallingBlock landing, entity step/fall, farmland and turtle egg mechanics.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Falling-block, Random-order, Vanilla-rules, Version-specific; **Reason:** Many mechanics are Vanilla concepts, but 26.3 contains later entries; only blocks, probabilities, exclusions and events in 1.20.1 may be ported.
11. **Target-version implications:** Reconcile every rule against 1.20.1 sources/tags; test RNG count, damage rounding, event order, permissions and push-up.
12. **Follow-up checks:** Target landing/trampling dispatcher.
13. **RustChunk implementation mapping:** Version-exact rule table and seeded random/event traces.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0815 — `crates/horizon-world/src/block_placement.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `cb18e55f5fa8fef881e554e00f4ecdcb5d62329a`
3. **Size:** 13,802 bytes
4. **Coverage:** 1–376 EOF (376 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Compiles selected worldgen simple-block placements into state/property transitions for single blocks, double plants and pale moss carpet.
6. **Dependencies / cross-references:** Block properties, fluids, replaceability, neighbour support and RNG.
7. **Implementation / logic:** Double plants check upper replaceability and matching fluid before waterlogged halves; pale moss computes support and random side variations.
8. **Findings:** Double-plant logic is relevant, but pale moss carpet is post-1.20.1 and must be excluded; not a general player-placement implementation.
9. **RustChunk relevance:** Worldgen simple-block placement and double-plant states.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Worldgen-placement, State-transitions, Post-1.20.1-feature; **Reason:** Double-plant logic is relevant, but pale moss carpet is post-1.20.1 and must be excluded; not a general player-placement implementation.
11. **Target-version implications:** Compare target block definitions, fluid equality, replaceability, waterlogging and random side choice; omit pale moss.
12. **Follow-up checks:** Target-version simple block placement rule.
13. **RustChunk implementation mapping:** 1.20.1 registry/tag fixtures and seeded placement parity.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0816 — `crates/horizon-world/src/block_render.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `63efd595f8d56a57b06f970b386c3076b8279121`
3. **Size:** 9,461 bytes
4. **Coverage:** 1–257 EOF (257 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Precomputes face-visibility IDs from collision/occlusion shapes and caches pairwise visibility and side connections.
6. **Dependencies / cross-references:** Block render states, voxel/occlusion shapes, neighbour states and mesher decisions.
7. **Implementation / logic:** Supports same-block, bars, leaves, liquid and roots skip policies; deduplicates by shape identity and resets at 4096 entries.
8. **Findings:** Only a face-culling helper, not a full renderer; fluids/translucency, lighting, shading and updates remain separate.
9. **RustChunk relevance:** Block-model face occlusion and terrain meshing visibility.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Client-rendering, Face-culling, Version-specific; **Reason:** Only a face-culling helper, not a full renderer; fluids/translucency, lighting, shading and updates remain separate.
11. **Target-version implications:** Match 1.20.1 occlusion shapes and skip rules; test cache identity/reset, opposite-face logic, liquids/translucency and Android performance.
12. **Follow-up checks:** Target chunk mesher face visibility query.
13. **RustChunk implementation mapping:** Target shape fixtures and render parity at opaque/translucent boundaries.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0817 — `crates/horizon-world/src/block_support.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `dc855072561fed01094a1e4984828261314e602b`
3. **Size:** 8,337 bytes
4. **Coverage:** 1–219 EOF (219 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Evaluates sturdy Full, Center and Rigid support from cached shape facts or dynamic world checks.
6. **Dependencies / cross-references:** Block states, voxel shapes, block entity context and six-direction support flags.
7. **Implementation / logic:** Imports cached six-direction/three-type flags, keys cache by shape identity and falls back to live checks for uncached or block-entity-dependent states.
8. **Findings:** Core support concept is reusable; cache validity and dynamic fallback order are correctness-critical.
9. **RustChunk relevance:** BlockState.isFaceSturdy and placement/survival support.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Survival-support, Voxel-shapes, Block-entity-dynamics; **Reason:** Core support concept is reusable; cache validity and dynamic fallback order are correctness-critical.
11. **Target-version implications:** Compare support types/directions, face geometry, cached/dynamic states, block entity context and invalidation.
12. **Follow-up checks:** Target block-state sturdy-face evaluator.
13. **RustChunk implementation mapping:** 1.20.1 support fixtures including context-dependent block entities.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0818 — `crates/horizon-world/src/block_survival.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `125308f2c7d3fe5b800e6ee4c50bfd68e6d13d14`
3. **Size:** 53,348 bytes
4. **Coverage:** 1–1,267 EOF (1,267 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Compiles block-state survival requirements into per-state rules and evaluates support, tags, fluids, light, collision and neighbours.
6. **Dependencies / cross-references:** Block-state registry, tags, fluid/light queries, collision shapes, neighbour state and gamerules.
7. **Implementation / logic:** Covers fire, cactus, paths, mushrooms, multiface, vines, snow, kelp, scaffolding, chorus, crops, doors, farmland, cocoa, redstone wire and more; rule order and cached/dynamic queries matter.
8. **Findings:** Many rules are core, but Starling 26.3 includes later blocks/tags such as pitcher crop, hanging moss, pale moss and frogspawn; exclude post-target entries.
9. **RustChunk relevance:** BlockState.canSurvive and block placement/update survival.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Block-survival, Rule-registry, Version-specific, Vanilla-core; **Reason:** Many rules are core, but Starling 26.3 includes later blocks/tags such as pitcher crop, hanging moss, pale moss and frogspawn; exclude post-target entries.
11. **Target-version implications:** Build 1.20.1-only rule list; verify support directions, fluid/light, neighbour ordering, cache dynamics, gamerules and excluded states.
12. **Follow-up checks:** Target block-state survival evaluator.
13. **RustChunk implementation mapping:** Target registry/tag matrix and per-rule survival fixtures.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0819 — `crates/horizon-world/src/blocking_item_damage.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `466532f87ea140c0f2e9abcabb140be00aa09cd5`
3. **Size:** 1,301 bytes
4. **Coverage:** 1–41 EOF (41 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Applies blocking durability damage to player stacks and awards item-used statistics on the server.
6. **Dependencies / cross-references:** Player/entity checks, server/client level state, ItemDamageFunction and durability callbacks.
7. **Implementation / logic:** Non-player sources return; level side is queried before statistic award; then damage function applies; positive damage on server calls hurt-and-break with server-player identity.
8. **Findings:** Statistic, side and durability callback order affect state; target shield contract must be checked.
9. **RustChunk relevance:** ShieldItem blocking damage, item-used stat and break handling.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Shield-blocking, Durability, Callback-order; **Reason:** Statistic, side and durability callback order affect state; target shield contract must be checked.
11. **Target-version implications:** Compare player/client/server branches, damage boundary, item capture, break state and statistic order.
12. **Follow-up checks:** Target shield durability/stat dispatch.
13. **RustChunk implementation mapping:** Server/client callback traces and exact 1.20.1 shield durability cases.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0820 — `crates/horizon-world/src/blocking_rules.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0a9b976a6e7d26e1b9c18a68c5a634d7843a3773`
3. **Size:** 2,648 bytes
4. **Coverage:** 1–96 EOF (96 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Defines angle/type-filtered damage reductions, item damage scaling, blocking delay and disable tick conversions.
6. **Dependencies / cross-references:** Damage type sets, shield rules, angular input and durability configuration.
7. **Implementation / logic:** Angle check precedes type membership; reductions accumulate then clamp; helper preserves NaN/signed-zero; ticks use floor(value+0.5); item damage thresholds then floors.
8. **Findings:** Angle units, floating edges and reduction order can alter combat; reuse only after target shield tables and math match.
9. **RustChunk relevance:** Shield block reduction, cooldown and durability calculation.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Shield-blocking, Floating-point-parity, Damage-rules; **Reason:** Angle units, floating edges and reduction order can alter combat; reuse only after target shield tables and math match.
11. **Target-version implications:** Verify angular threshold, tags, reduction order, NaN/signed-zero, negative damage, half ticks and threshold equality.
12. **Follow-up checks:** Target shield blocking rules and disable timing.
13. **RustChunk implementation mapping:** 1.20.1 source comparisons and numeric fixtures, including float bit patterns.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0821 — `crates/horizon-world/src/bundle_weight.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `cf8715676a1416fc092f3ffae66b9ec7c7d6a896`
3. **Size:** 6,470 bytes
4. **Coverage:** 1–192 EOF (192 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Rational fraction arithmetic and lazy cached aggregation of nested bundle contents, with container/projectile size checks.
6. **Dependencies / cross-references:** Item stack count/max size, nested bundle contents, bee-container state and shared cache.
7. **Implementation / logic:** Checked i32 arithmetic uses gcd and selected i64 intermediates; clones share Rc/OnceCell result; weight depends on nested bundles, bee state or stack size.
8. **Findings:** Bundle content is outside stable 1.20.1 Vanilla baseline; this later subsystem is not needed for first playable.
9. **RustChunk relevance:** No target runtime mapping; optional future bundle subsystem only if scope changes.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Bundle-weight, Rational-arithmetic, Optional-future, Not-in-1.20.1-baseline; **Reason:** Bundle content is outside stable 1.20.1 Vanilla baseline; this later subsystem is not needed for first playable.
11. **Target-version implications:** Exclude bundle item/data from target registries; for future scope test overflow, nested contents, cache invalidation and size rules.
12. **Follow-up checks:** No baseline mapping; optional later bundle implementation.
13. **RustChunk implementation mapping:** Confirm 1.20.1 registry absence; future rational/nesting fixtures.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0822 — `crates/horizon-world/src/carrier/codec.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2b6e587a516b5a5e18b1f585cd39b7158f0d2091`
3. **Size:** 45,071 bytes
4. **Coverage:** 1–1,225 EOF (1,225 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Bounded versioned NBT codec for custom moving-structure Carrier UUID, generation, revision, transform and local cells.
6. **Dependencies / cross-references:** Carrier model, rigid transforms, NBT tags, coordinates, payload budgets and custom mod API design.
7. **Implementation / logic:** Strict schema/key, byte/node/depth limits, canonical transform, duplicate rejection and refusal for malformed or trailing input; round-trip/boundary tests exist as source only.
8. **Findings:** Documented as a pure disabled design slice without gameplay integration; not part of 1.20.1 Vanilla.
9. **RustChunk relevance:** No vanilla mapping; optional Carrier/mod API only with separate approval.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Moving-structures, NBT-codec, Optional-future, Mod-API; **Reason:** Documented as a pure disabled design slice without gameplay integration; not part of 1.20.1 Vanilla.
11. **Target-version implications:** Do not adopt in Vanilla; future review should verify NBT wire format, bounds-before-allocation, schema evolution, UTF and double/quaternion round trips.
12. **Follow-up checks:** No baseline mapping; optional Carrier codec.
13. **RustChunk implementation mapping:** Independent NBT format review and adversarial size/depth/schema tests.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0823 — `crates/horizon-world/src/carrier/contact.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b22659fd1e68466257c232b0347e941ba936f314`
3. **Size:** 75,681 bytes
4. **Coverage:** 1–1,972 EOF (1,972 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Pure rigid-transform/contact kernel for moving structures: canonical quaternions, oriented voxel boxes, swept translation SAT, conservative-advancement rotation, stable contacts and sparse ray clipping.
6. **Dependencies / cross-references:** Carrier geometry, transforms, voxel shapes, obstacles, budgets and contact identity.
7. **Implementation / logic:** Broad phase uses transformed bounds, narrow phase actual voxel boxes; movement is bounded and refuses exhausted budgets; touching can slide; docs say no gameplay wiring.
8. **Findings:** Substantial geometry, but only for experimental moving structures absent from Vanilla 1.20.1; not ordinary block/entity collision.
9. **RustChunk relevance:** No baseline mapping; future moving-structures extension only.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Moving-structures, Collision-kernel, Optional-future, Mod-API; **Reason:** Substantial geometry, but only for experimental moving structures absent from Vanilla 1.20.1; not ordinary block/entity collision.
11. **Target-version implications:** Exclude from baseline; future use needs independent SAT, continuous-rotation, epsilon, numeric-extreme, determinism and mobile-performance tests.
12. **Follow-up checks:** No baseline mapping; optional Carrier collision extension.
13. **RustChunk implementation mapping:** Geometric oracle, swept collision tests, deterministic contacts and mobile performance.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0824 — `crates/horizon-world/src/carrier/mod.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5651bf3658b0f6cab6f620921ef03927b05f72ef`
3. **Size:** 404 bytes
4. **Coverage:** 1–10 EOF (10 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Declares Carrier submodules codec, contact, model and region_strict.
6. **Dependencies / cross-references:** Rust module namespace and Carrier design docs.
7. **Implementation / logic:** Only module docs and public declarations; describes pure disabled components with no gameplay wiring.
8. **Findings:** Adds non-target API; region_strict is not reviewed merely because it is declared.
9. **RustChunk relevance:** No Vanilla baseline mapping; optional future Carrier namespace only.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Moving-structures, Module-wiring, Optional-future; **Reason:** Adds non-target API; region_strict is not reviewed merely because it is declared.
11. **Target-version implications:** Keep out of baseline; if enabled later, review every child separately and isolate from vanilla state.
12. **Follow-up checks:** No baseline mapping; optional future Carrier module namespace.
13. **RustChunk implementation mapping:** Independent child-module review and explicit approval before activation.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

## 0825 — `crates/horizon-world/src/carrier/model.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ad8dbbfe207d9dc55dcfc7ec53b622053e10231c`
3. **Size:** 28,723 bytes
4. **Coverage:** 1–772 EOF (772 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Custom Carrier identity/generation/revision, rigid transform and sorted local block cells with optional block-entity payloads.
6. **Dependencies / cross-references:** Carrier transforms, block IDs/properties, block-entity bytes and custom persistence model.
7. **Implementation / logic:** Limits 4096 cells, i8 local coordinates, 64 KiB per-cell and 16 MiB aggregate; rejects air, malformed state/property tokens, duplicates and noncanonical transforms; docs say no gameplay integration.
8. **Findings:** Not vanilla Level/Chunk/Structure data model; its limits must not leak into normal chunk storage.
9. **RustChunk relevance:** No 1.20.1 Vanilla mapping; optional custom moving-structure API only.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Moving-structures, Data-model, Optional-future, Mod-API; **Reason:** Not vanilla Level/Chunk/Structure data model; its limits must not leak into normal chunk storage.
11. **Target-version implications:** Exclude from baseline; future review should validate limits, local coordinates, registry tokens, payload ownership and NBT compatibility.
12. **Follow-up checks:** No baseline mapping; optional Carrier data model only.
13. **RustChunk implementation mapping:** Adversarial bounds/schema tests and explicit approval for any future moving-structure extension.
14. **Evidence required before adoption:** undefined
15. **Completion state:** COMPLETE_STATIC

