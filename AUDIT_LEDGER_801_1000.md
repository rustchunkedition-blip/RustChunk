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
8. **Findings:** Effect-state mutation, callbacks and client particle RNG share the tick path; newer Starling collection/world hooks are coupled here.
9. **RustChunk relevance:** 1.20.1 LivingEntity active-effect ticking and client effect particles.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, RNG, Client-particles, Java-collection; **Reason:** Effect-state mutation, callbacks and client particle RNG share the tick path; newer Starling collection/world hooks are coupled here.
11. **Target-version implications:** Starling 26.3 effect definitions, IDs, client particle APIs and tick timing may differ from Minecraft 1.20.1.
12. **Follow-up checks:** Compare effect map order/mutation, callback sequence, RNG draw count, duration expiry, periodic update and particle cadence.
13. **RustChunk implementation mapping:** LivingEntity effect ticking plus a client-side effect-particle adapter.
14. **Evidence required before adoption:** Method-by-method target diff, seeded RNG fixtures and callback trace parity.
15. **Completion state:** COMPLETE_STATIC

## 0802 — `crates/horizon-world/src/active_effects.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ca4f194a8a48c00b95fa1b495f99e246088e5ef3`
3. **Size:** 5,768 bytes
4. **Coverage:** 1–173 EOF (173 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Owns active effect entries and dirty state; add, update, force-replace, remove, clear and aggregate blend-factor operations.
6. **Dependencies / cross-references:** Effect instances and registry, lifecycle callbacks, entity side and Java-compatible map semantics.
7. **Implementation / logic:** Several operations mutate before callbacks; errors can leave partial state. Force replacement, remove-without-update and server-only clear are distinct paths.
8. **Findings:** Backing-map mutation can precede callback completion, so failures may leave partially applied lifecycle changes or dirty state.
9. **RustChunk relevance:** 1.20.1 active MobEffect collection and add/update/remove notifications.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Effect-lifecycle, Callback-order, Java-collection; **Reason:** Backing-map mutation can precede callback completion, so failures may leave partially applied lifecycle changes or dirty state.
11. **Target-version implications:** The 1.20.1 MobEffectInstance collection and callback sequence must be established independently.
12. **Follow-up checks:** Exercise add, update, force-add, ordinary remove, no-update remove and clear, including callback failures and iteration order.
13. **RustChunk implementation mapping:** LivingEntity active MobEffect collection and lifecycle notifications.
14. **Evidence required before adoption:** Target callback traces with failure injection and map iteration fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0803 — `crates/horizon-world/src/attribute_health.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d4db63012347104d51b6fe7987aba34d0b5a9da6`
3. **Size:** 5,135 bytes
4. **Coverage:** 1–139 EOF (139 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Connects max-health and max-absorption attributes to shared health operations, observer updates and death state.
6. **Dependencies / cross-references:** Attribute handles, synchronized float storage, LivingEntity/Player hooks and absorption storage.
7. **Implementation / logic:** Health mutation uses observer-backed synced data; absorption follows separate storage because Player synchronization differs.
8. **Findings:** Player absorption synchronization is separate from generic LivingEntity health and uses Starling observer storage.
9. **RustChunk relevance:** LivingEntity health/max-health and Player absorption.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Entity-health, Synced-state, Version-specific; **Reason:** Player absorption synchronization is separate from generic LivingEntity health and uses Starling observer storage.
11. **Target-version implications:** Confirm 1.20.1 attribute defaults and the exact Player-specific absorption synchronized field.
12. **Follow-up checks:** Test max-health clamp, heal, death boundary, absorption trimming and client replication.
13. **RustChunk implementation mapping:** LivingEntity health helpers and Player absorption field/synced data.
14. **Evidence required before adoption:** Target source diff plus server/client synced-data and boundary tests.
15. **Completion state:** COMPLETE_STATIC

## 0804 — `crates/horizon-world/src/attribute_map.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4f8cc457f6e7ce8081ee282fa461ba8f4f0018b8`
3. **Size:** 5,943 bytes
4. **Coverage:** 1–184 EOF (184 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Generic attribute map with supplier prototypes, lazy instance creation, dirty update collection and synchronization queues.
6. **Dependencies / cross-references:** Attribute definitions/suppliers, mutable instances, entity callbacks and attribute packets.
7. **Implementation / logic:** Read-only queries do not instantiate or dirty values; reset touches existing instances; creation is explicit. Modification enters update queue before later sync checks.
8. **Findings:** Reads, lazy creation, reset and modification queues have distinct mutation semantics; callbacks can fail after a queue changes.
9. **RustChunk relevance:** AttributeMap/AttributeInstance and entity attribute updates.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Attribute-cache, Mutation-order, Sync-queues; **Reason:** Reads, lazy creation, reset and modification queues have distinct mutation semantics; callbacks can fail after a queue changes.
11. **Target-version implications:** The concrete 1.20.1 AttributeMap may use different collection and packet ordering.
12. **Follow-up checks:** Test cache miss/read-only paths, instance creation, reset, dirty queue order, sync filters and partial failures.
13. **RustChunk implementation mapping:** Target AttributeMap/AttributeInstance and entity attribute update packet.
14. **Evidence required before adoption:** Trace comparison for creation, modification and callback-failure paths.
15. **Completion state:** COMPLETE_STATIC

## 0805 — `crates/horizon-world/src/attribute_updates.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f97f6477f592b48cb01424d41c6310775686d254`
3. **Size:** 2,310 bytes
4. **Coverage:** 1–57 EOF (57 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Dispatches changes for max health, max absorption, entity scale and server-side waypoint range.
6. **Dependencies / cross-references:** Attribute kinds, LivingEntity/Player mutation hooks, dimension refresh and waypoint manager.
7. **Implementation / logic:** Each branch has ordered world calls; waypoint resolves manager before reading attribute and tracks only positive range.
8. **Findings:** Some dispatch cases include scale/waypoint attributes that may not exist in the 1.20.1 Vanilla registry.
9. **RustChunk relevance:** 1.20.1 attribute-change dispatch for living entities and dimensions.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Entity-attribute-dispatch, Server-only, Version-specific; **Reason:** Some dispatch cases include scale/waypoint attributes that may not exist in the 1.20.1 Vanilla registry.
11. **Target-version implications:** Only target-version attributes and side effects may be retained; later scale/waypoint hooks are not assumed compatible.
12. **Follow-up checks:** Inventory target attributes, then verify max-health/max-absorption handling, dimension refresh and side checks.
13. **RustChunk implementation mapping:** 1.20.1 attribute-change dispatcher for living entities and dimensions.
14. **Evidence required before adoption:** Target registry table and callback traces for each retained attribute.
15. **Completion state:** COMPLETE_STATIC

## 0806 — `crates/horizon-world/src/attributes/entity.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `bde696fba47fcb3c3f0b96d237d620904245546b`
3. **Size:** 31,942 bytes
4. **Coverage:** 1–815 EOF (815 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Attribute catalogue with IDs/default rows, JSON import, data-version metadata, mod-added attributes, template copying, bound widening and lazy entity instances.
6. **Dependencies / cross-references:** Attribute registry, JSON resources, modifier definitions, mod IDs and entity instance storage.
7. **Implementation / logic:** Mod attributes sort after vanilla entries; lazy ensure copies supplier data and queues update/sync; observer edits and reset-existing-only rules affect state.
8. **Findings:** Registry rows include Starling 26.3 data and NeoForge mod extension behaviour; ID ordering/defaults may not match Vanilla 1.20.1.
9. **RustChunk relevance:** 1.20.1 vanilla attribute registry/defaults and entity attribute synchronization.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Registry-data, Mod-extension, Version-specific, Sync-order; **Reason:** Registry rows include Starling 26.3 data and NeoForge mod extension behaviour; ID ordering/defaults may not match Vanilla 1.20.1.
11. **Target-version implications:** Rebuild the target vanilla-only attribute table and IDs; do not carry over mod-added attributes or newer schema fields.
12. **Follow-up checks:** Compare every ID/default/bound, data-version path, template copy, lazy creation and outgoing synchronization order.
13. **RustChunk implementation mapping:** Target-version attribute registry/default table and entity attribute sync.
14. **Evidence required before adoption:** Direct comparison with 1.20.1 registry/source resources and packet fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0807 — `crates/horizon-world/src/attributes/live.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0c4c082404a20cd6b17ba02ff890195957d56cf6`
3. **Size:** 15,165 bytes
4. **Coverage:** 1–461 EOF (461 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Live attribute keys/handles, owner identity, cached/computed values, modifier mutation and update/sync queues.
6. **Dependencies / cross-references:** Shared attribute catalogue, entity-owned instances, modifier identities and effect modifiers.
7. **Implementation / logic:** Key identity uses catalogue pointer plus ID; handles include owner identity/index. Dirty cached reads, recomputation and permanent effect modifier add/remove have distinct effects.
8. **Findings:** Pointer-based key/handle identity and cached values impose owner-isolation and invalidation requirements.
9. **RustChunk relevance:** AttributeMap/Instance runtime values and effect-driven modifiers.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Attribute-identity, Dirty-cache, Effect-modifiers, Java-map; **Reason:** Pointer-based key/handle identity and cached values impose owner-isolation and invalidation requirements.
11. **Target-version implications:** Rust Rc identity is not the target Java contract; preserve observable owner/key semantics while matching 1.20.1 modifier rules.
12. **Follow-up checks:** Test foreign catalogues, cross-entity handles, dirty reads, recomputation, effect modifier add/remove and sync queues.
13. **RustChunk implementation mapping:** Target attribute instance ownership, cached values and MobEffect modifiers.
14. **Evidence required before adoption:** Identity/isolation fixtures plus dirty-state and modifier traces.
15. **Completion state:** COMPLETE_STATIC

## 0808 — `crates/horizon-world/src/attributes/mod.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `1508becbc73d982ec476d297a6a697eee70c2c6d`
3. **Size:** 14,730 bytes
4. **Coverage:** 1–450 EOF (450 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Modifier operations, attribute bounds, dirty caching, permanent/transient sets, value calculation and packed/apply state.
6. **Dependencies / cross-references:** AttributeModifier operations, modifier collections, observers, IDs and persistence helpers.
7. **Implementation / logic:** Value order is additive, then base multipliers, then total multipliers. Arc identity and observer timing affect behaviour.
8. **Findings:** Modifier order, identity and dirty observer timing affect exact computed float results; arbitrary collection replacement is unsafe.
9. **RustChunk relevance:** AttributeModifier.Operation, AttributeInstance value calculation and modifier persistence.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Attribute-math, Modifier-order, Numeric-parity, Dirty-cache; **Reason:** Modifier order, identity and dirty observer timing affect exact computed float results; arbitrary collection replacement is unsafe.
11. **Target-version implications:** Match Java 1.20.1 operation order, numeric edge semantics and persistence format before reuse.
12. **Follow-up checks:** Compare additive/base-multiply/total-multiply phases, NaN/signed zero, bounds, permanent/transient updates and pack/apply.
13. **RustChunk implementation mapping:** Target AttributeInstance value calculation and modifier persistence.
14. **Evidence required before adoption:** Bitwise floating-point fixtures and mutation/observer traces against 1.20.1.
15. **Completion state:** COMPLETE_STATIC

## 0809 — `crates/horizon-world/src/attributes/operation_map.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `faa15209446efb386de513c75a4b57a84bd95dac`
3. **Size:** 3,133 bytes
4. **Coverage:** 1–104 EOF (104 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Specialized open-addressed modifier map with linear probing, growth/shrink, deletion-cluster repair and clone/replace.
6. **Dependencies / cross-references:** Attribute operation slots, modifier hashes and value-calculation traversal.
7. **Implementation / logic:** Slot traversal is preserved because it changes floating-point summation; hashing, capacity and rehash resemble a Java/FastUtil map.
8. **Findings:** Slot traversal is part of the computed result because modifier accumulation is order-sensitive; hashing and resize affect iteration.
9. **RustChunk relevance:** AttributeInstance modifier storage and calculation order.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** OpenHashMap, Floating-point-order, Iteration-order; **Reason:** Slot traversal is part of the computed result because modifier accumulation is order-sensitive; hashing and resize affect iteration.
11. **Target-version implications:** A replacement map must preserve target Java/FastUtil iteration if it contributes to 1.20.1 attribute arithmetic.
12. **Follow-up checks:** Compare collisions, insert/delete, growth, shrink, deletion-cluster repair, clone and replacement.
13. **RustChunk implementation mapping:** Target operation-specific modifier storage or deterministic compatibility map.
14. **Evidence required before adoption:** Reference Java collection fixtures and bitwise attribute sum comparisons.
15. **Completion state:** COMPLETE_STATIC

## 0810 — `crates/horizon-world/src/bin/worldgen_parity.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `eaf585023aaded9e38ae0ab7ab08221f090ea97a`
3. **Size:** 31,491 bytes
4. **Coverage:** 1–915 EOF (915 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** CLI differential parity harness reads JSON scenarios and emits scalar bit patterns and intermediate traces for worldgen algorithms.
6. **Dependencies / cross-references:** Noise/router/density, climate, aquifer, tags, block support, deterministic RNG and JSON CLI.
7. **Implementation / logic:** A diagnostics surface rather than gameplay code or runtime dependency; source tests were read but not executed.
8. **Findings:** This is developer CLI/parity tooling, not a runtime subsystem; its scenario schema and algorithms reflect newer Starling.
9. **RustChunk relevance:** No runtime mapping; optional target-version parity tooling only.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Worldgen-parity, CLI-harness; **Reason:** This is developer CLI/parity tooling, not a runtime subsystem; its scenario schema and algorithms reflect newer Starling.
11. **Target-version implications:** No 1.20.1 gameplay dependency; reuse only after a separate target-version oracle and fixture format exist.
12. **Follow-up checks:** After creating a 1.20.1 oracle, compare JSON schema, RNG stream, floating bits and trace ordering.
13. **RustChunk implementation mapping:** Optional developer-only worldgen parity harness; never Android runtime.
14. **Evidence required before adoption:** Known 1.20.1 Java outputs and reproducible golden fixture files.
15. **Completion state:** COMPLETE_STATIC

## 0811 — `crates/horizon-world/src/block_collision_scan.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4e50194f5564097bca7c3fed02cba69eef6bba9f`
3. **Size:** 19,931 bytes
4. **Coverage:** 1–511 EOF (511 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Lazy cursor scans a padded block volume for collision candidates through section facts and contextual voxel shapes.
6. **Dependencies / cross-references:** Chunk/section lookups, block-state collision shape, entities and world-boundary hooks.
7. **Implementation / logic:** X advances fastest; budget includes skipped cells; empty/non-reaching sections skip; chunk/state data is cached across rows; missing chunks have a distinct path.
8. **Findings:** Traversal budget, missing-chunk handling, section caching and candidate iteration order are observable collision semantics.
9. **RustChunk relevance:** Entity/block collision iteration, chunk section traversal, suffocation and contextual VoxelShape queries.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Collision, Chunk-availability, Java-iteration-order, Version-specific; **Reason:** Traversal budget, missing-chunk handling, section caching and candidate iteration order are observable collision semantics.
11. **Target-version implications:** Starling's newer section/world APIs are not a drop-in 1.20.1 BlockCollisions implementation.
12. **Follow-up checks:** Compare traversal order, unloaded chunks, section flags, cache lifetime, fast paths, exhaustion and AABB boundaries.
13. **RustChunk implementation mapping:** Target BlockCollisions/entity collision iterator and suffocation queries.
14. **Evidence required before adoption:** 1.20.1 reference traversal fixtures around chunk borders and contextual shapes.
15. **Completion state:** COMPLETE_STATIC

## 0812 — `crates/horizon-world/src/block_entities.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9c836cfd93a5206a904cb176791ed71b6feeccc0`
3. **Size:** 3,830 bytes
4. **Coverage:** 1–99 EOF (99 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Stores pending block-entity NBT and materialized payloads during proto-chunk processing, with position resolution, relocation and save serialization.
6. **Dependencies / cross-references:** ProtoChunk maps, NBT tags, chunk coordinates and active block entity instances.
7. **Implementation / logic:** Position parsing accepts multiple numeric types and floors floats; absent coordinates default; active entries suppress pending duplicates; pending_mut does not re-key automatically.
8. **Findings:** Numeric NBT coercion, coordinate flooring, default positions and active-vs-pending precedence may differ from target loading rules.
9. **RustChunk relevance:** ProtoChunk pending block entities and NBT load/save.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Proto-chunk, NBT, Block-entity-state; **Reason:** Numeric NBT coercion, coordinate flooring, default positions and active-vs-pending precedence may differ from target loading rules.
11. **Target-version implications:** Use only target 1.20.1 ProtoChunk and BlockEntity NBT schema; do not assume later coercion rules.
12. **Follow-up checks:** Test each numeric tag type, absent coordinates, floor/truncate, relocation, duplicate precedence and save order.
13. **RustChunk implementation mapping:** Target ProtoChunk pending block-entity storage and load/save path.
14. **Evidence required before adoption:** Malformed and alternate numeric NBT fixtures plus target save/load comparisons.
15. **Completion state:** COMPLETE_STATIC

## 0813 — `crates/horizon-world/src/block_entity_push.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `986d12b6520de647a1c9145c23c8e31b3e0ba768`
3. **Size:** 2,751 bytes
4. **Coverage:** 1–75 EOF (75 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Pushes entities upward when a block transition adds collision volume, using new-only voxel-shape space.
6. **Dependencies / cross-references:** Old/new states and shapes, nearby entity query, live bounding boxes and move hooks.
7. **Implementation / logic:** Reads old then new shape; queries entities in new-only region; re-reads each live bounding box before moving later entities because earlier pushes can move them.
8. **Findings:** Movement results depend on entity query order and re-reading live bounding boxes after each prior push.
9. **RustChunk relevance:** Block update helper for entities intersecting newly occupied shapes.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Collision, Entity-order, Mutation-order; **Reason:** Movement results depend on entity query order and re-reading live bounding boxes after each prior push.
11. **Target-version implications:** Target block-update collision routine may use different shape subtraction and movement order.
12. **Follow-up checks:** Compare old/new shape difference, query bounds/order, live bounding boxes, offsets and movement side effects.
13. **RustChunk implementation mapping:** Target block-state transition and entity push-out helper.
14. **Evidence required before adoption:** Deterministic multi-entity scenes compared with 1.20.1 behaviour.
15. **Completion state:** COMPLETE_STATIC

## 0814 — `crates/horizon-world/src/block_landing.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a71c752c5cd54a74edecbf6f1ceba9eabcff78a9`
3. **Size:** 16,614 bytes
4. **Coverage:** 1–474 EOF (474 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Per-block landing/trampling rules for falling blocks and entity step/fall interactions: hay, honey, slime, powder snow, dripstone, farmland and turtle eggs.
6. **Dependencies / cross-references:** Block states/tags, entity damage, sounds/events, RNG, gamerules and spawn protection.
7. **Implementation / logic:** Applies damage, bounce/slide, sounds/events, farmland probabilities and turtle-egg breaks with order-sensitive RNG and early returns.
8. **Findings:** The rule table includes later-version blocks/interactions; random draw count and event order are significant gameplay contracts.
9. **RustChunk relevance:** FallingBlock landing, entity step/fall, farmland and turtle egg mechanics.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Falling-block, Random-order, Vanilla-rules, Version-specific; **Reason:** The rule table includes later-version blocks/interactions; random draw count and event order are significant gameplay contracts.
11. **Target-version implications:** Only landing/trampling rules and block types present in 1.20.1 may be ported.
12. **Follow-up checks:** Reconcile every rule with target source/tags; test RNG count, damage rounding, sounds/events, permissions and early returns.
13. **RustChunk implementation mapping:** Target falling-block landing and entity step/fall dispatcher.
14. **Evidence required before adoption:** Version-exact rule inventory with seeded random and event-trace fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0815 — `crates/horizon-world/src/block_placement.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `cb18e55f5fa8fef881e554e00f4ecdcb5d62329a`
3. **Size:** 13,802 bytes
4. **Coverage:** 1–376 EOF (376 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Compiles selected worldgen simple-block placements into state/property transitions for single blocks, double plants and pale moss carpet.
6. **Dependencies / cross-references:** Block properties, fluids, replaceability, neighbour support and RNG.
7. **Implementation / logic:** Double plants check upper replaceability and matching fluid before waterlogged halves; pale moss computes support and random side variations.
8. **Findings:** Pale moss carpet is post-1.20.1; this is a narrow worldgen placement compiler, not the complete player placement system.
9. **RustChunk relevance:** Worldgen simple-block placement and double-plant states.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Worldgen-placement, State-transitions, Post-1.20.1-feature; **Reason:** Pale moss carpet is post-1.20.1; this is a narrow worldgen placement compiler, not the complete player placement system.
11. **Target-version implications:** Retain only block definitions and double-plant behaviour present in 1.20.1; exclude pale moss.
12. **Follow-up checks:** Verify target replaceability, fluid equality, waterlogged halves, neighbour support and random side choice.
13. **RustChunk implementation mapping:** Target simple-block worldgen placement and double-plant state transition.
14. **Evidence required before adoption:** Target block registry/tags and seeded placement fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0816 — `crates/horizon-world/src/block_render.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `63efd595f8d56a57b06f970b386c3076b8279121`
3. **Size:** 9,461 bytes
4. **Coverage:** 1–257 EOF (257 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Precomputes face-visibility IDs from collision/occlusion shapes and caches pairwise visibility and side connections.
6. **Dependencies / cross-references:** Block render states, voxel/occlusion shapes, neighbour states and mesher decisions.
7. **Implementation / logic:** Supports same-block, bars, leaves, liquid and roots skip policies; deduplicates by shape identity and resets at 4096 entries.
8. **Findings:** This is only a visibility/culling helper; face identity/cache assumptions cannot replace the full mesher or fluid/translucency pipeline.
9. **RustChunk relevance:** Block-model face occlusion and terrain meshing visibility.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Client-rendering, Face-culling, Version-specific; **Reason:** This is only a visibility/culling helper; face identity/cache assumptions cannot replace the full mesher or fluid/translucency pipeline.
11. **Target-version implications:** Target occlusion shapes, skip rules and render-state APIs need 1.20.1 validation.
12. **Follow-up checks:** Test opposite-face logic, cache identity/reset, translucent/fluid separation and neighbour changes.
13. **RustChunk implementation mapping:** Target block-model face visibility query in the chunk mesher.
14. **Evidence required before adoption:** Target shape fixtures and render comparisons for opaque/translucent boundaries.
15. **Completion state:** COMPLETE_STATIC

## 0817 — `crates/horizon-world/src/block_support.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `dc855072561fed01094a1e4984828261314e602b`
3. **Size:** 8,337 bytes
4. **Coverage:** 1–219 EOF (219 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Evaluates sturdy Full, Center and Rigid support from cached shape facts or dynamic world checks.
6. **Dependencies / cross-references:** Block states, voxel shapes, block entity context and six-direction support flags.
7. **Implementation / logic:** Imports cached six-direction/three-type flags, keys cache by shape identity and falls back to live checks for uncached or block-entity-dependent states.
8. **Findings:** Cached support flags may be stale for contextual blocks; block-entity-aware fallback order is essential.
9. **RustChunk relevance:** BlockState.isFaceSturdy and placement/survival support.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Survival-support, Voxel-shapes, Block-entity-dynamics; **Reason:** Cached support flags may be stale for contextual blocks; block-entity-aware fallback order is essential.
11. **Target-version implications:** Use target support types, shapes and contextual rules; do not treat Starling cache values as authoritative.
12. **Follow-up checks:** Compare all directions/types, dynamic vs cached states, block-entity context and invalidation.
13. **RustChunk implementation mapping:** Target BlockState sturdy-face/support evaluator.
14. **Evidence required before adoption:** 1.20.1 shape and block-entity-dependent support fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0818 — `crates/horizon-world/src/block_survival.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `125308f2c7d3fe5b800e6ee4c50bfd68e6d13d14`
3. **Size:** 53,348 bytes
4. **Coverage:** 1–1,267 EOF (1,267 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Compiles block-state survival requirements into per-state rules and evaluates support, tags, fluids, light, collision and neighbours.
6. **Dependencies / cross-references:** Block-state registry, tags, fluid/light queries, collision shapes, neighbour state and gamerules.
7. **Implementation / logic:** Covers fire, cactus, paths, mushrooms, multiface, vines, snow, kelp, scaffolding, chorus, crops, doors, farmland, cocoa, redstone wire and more; rule order and cached/dynamic queries matter.
8. **Findings:** The registry mixes vanilla rules with post-target blocks/tags including pitcher crop, hanging moss, pale moss and frogspawn.
9. **RustChunk relevance:** BlockState.canSurvive and block placement/update survival.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Block-survival, Rule-registry, Version-specific, Vanilla-core; **Reason:** The registry mixes vanilla rules with post-target blocks/tags including pitcher crop, hanging moss, pale moss and frogspawn.
11. **Target-version implications:** Build a strict 1.20.1-only survival rule set and remove states/tags introduced after that target.
12. **Follow-up checks:** Compare rule inventory, support directions, fluids, light, neighbour order, cached facts and gamerules.
13. **RustChunk implementation mapping:** Target BlockState.canSurvive and block placement/update checks.
14. **Evidence required before adoption:** Target registry/tag matrix and per-rule survival tests for supported 1.20.1 blocks.
15. **Completion state:** COMPLETE_STATIC

## 0819 — `crates/horizon-world/src/blocking_item_damage.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `466532f87ea140c0f2e9abcabb140be00aa09cd5`
3. **Size:** 1,301 bytes
4. **Coverage:** 1–41 EOF (41 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Applies blocking durability damage to player stacks and awards item-used statistics on the server.
6. **Dependencies / cross-references:** Player/entity checks, server/client level state, ItemDamageFunction and durability callbacks.
7. **Implementation / logic:** Non-player sources return; level side is queried before statistic award; then damage function applies; positive damage on server calls hurt-and-break with server-player identity.
8. **Findings:** Statistics, side checks and durability callbacks are ordered; changing order can alter stack and statistic state.
9. **RustChunk relevance:** ShieldItem blocking damage, item-used stat and break handling.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Shield-blocking, Durability, Callback-order; **Reason:** Statistics, side checks and durability callbacks are ordered; changing order can alter stack and statistic state.
11. **Target-version implications:** Target ShieldItem and item-durability hooks must come from 1.20.1, not current Starling abstractions.
12. **Follow-up checks:** Test player/non-player, client/server, zero/negative/positive damage, item capture and break callback.
13. **RustChunk implementation mapping:** Target shield blocking durability/stat dispatch.
14. **Evidence required before adoption:** Server/client callback traces and exact 1.20.1 shield durability cases.
15. **Completion state:** COMPLETE_STATIC

## 0820 — `crates/horizon-world/src/blocking_rules.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0a9b976a6e7d26e1b9c18a68c5a634d7843a3773`
3. **Size:** 2,648 bytes
4. **Coverage:** 1–96 EOF (96 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Defines angle/type-filtered damage reductions, item damage scaling, blocking delay and disable tick conversions.
6. **Dependencies / cross-references:** Damage type sets, shield rules, angular input and durability configuration.
7. **Implementation / logic:** Angle check precedes type membership; reductions accumulate then clamp; helper preserves NaN/signed-zero; ticks use floor(value+0.5); item damage thresholds then floors.
8. **Findings:** Damage-angle conversion, threshold comparison, float edge behaviour and tick rounding affect combat outputs.
9. **RustChunk relevance:** Shield block reduction, cooldown and durability calculation.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Shield-blocking, Floating-point-parity, Damage-rules; **Reason:** Damage-angle conversion, threshold comparison, float edge behaviour and tick rounding affect combat outputs.
11. **Target-version implications:** Use 1.20.1 damage-type tags and shield reduction tables; verify angle conversion and numeric semantics.
12. **Follow-up checks:** Test angular threshold, type membership, reduction order, NaN/signed zero, negative damage, half-tick rounding and threshold equality.
13. **RustChunk implementation mapping:** Target shield block reduction, disable cooldown and item-damage calculation.
14. **Evidence required before adoption:** Target source comparison plus seeded numeric edge fixtures and float-bit assertions.
15. **Completion state:** COMPLETE_STATIC

## 0821 — `crates/horizon-world/src/bundle_weight.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `cf8715676a1416fc092f3ffae66b9ec7c7d6a896`
3. **Size:** 6,470 bytes
4. **Coverage:** 1–192 EOF (192 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Rational fraction arithmetic and lazy cached aggregation of nested bundle contents, with container/projectile size checks.
6. **Dependencies / cross-references:** Item stack count/max size, nested bundle contents, bee-container state and shared cache.
7. **Implementation / logic:** Checked i32 arithmetic uses gcd and selected i64 intermediates; clones share Rc/OnceCell result; weight depends on nested bundles, bee state or stack size.
8. **Findings:** This bundle-weight code belongs to later bundle/container content and uses shared lazy rational-weight caching.
9. **RustChunk relevance:** No target runtime mapping; optional future bundle subsystem only if scope changes.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Bundle-weight, Rational-arithmetic, Optional-future, Not-in-1.20.1-baseline; **Reason:** This bundle-weight code belongs to later bundle/container content and uses shared lazy rational-weight caching.
11. **Target-version implications:** Bundles are outside the stable 1.20.1 Vanilla baseline; do not add its items/components to target registries.
12. **Follow-up checks:** Confirm target registry absence; if scope changes, test overflow, nested bundles, cache invalidation and size validation.
13. **RustChunk implementation mapping:** No baseline mapping; optional later bundle subsystem only if target scope changes.
14. **Evidence required before adoption:** Target item/component registry check; future rational arithmetic and nesting fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0822 — `crates/horizon-world/src/carrier/codec.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2b6e587a516b5a5e18b1f585cd39b7158f0d2091`
3. **Size:** 45,071 bytes
4. **Coverage:** 1–1,225 EOF (1,225 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Bounded versioned NBT codec for custom moving-structure Carrier UUID, generation, revision, transform and local cells.
6. **Dependencies / cross-references:** Carrier model, rigid transforms, NBT tags, coordinates, payload budgets and custom mod API design.
7. **Implementation / logic:** Strict schema/key, byte/node/depth limits, canonical transform, duplicate rejection and refusal for malformed or trailing input; round-trip/boundary tests exist as source only.
8. **Findings:** The Carrier codec documents itself as a disabled pure design slice with no gameplay integration; it defines a custom schema outside Vanilla.
9. **RustChunk relevance:** No vanilla mapping; optional Carrier/mod API only with separate approval.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Moving-structures, NBT-codec, Optional-future, Mod-API; **Reason:** The Carrier codec documents itself as a disabled pure design slice with no gameplay integration; it defines a custom schema outside Vanilla.
11. **Target-version implications:** No 1.20.1 Vanilla mapping; enabling it requires a separately approved custom moving-structure/mod scope.
12. **Follow-up checks:** Do not adopt in baseline; future review should verify NBT schema, size limits before allocation, versioning, UTF and transform round trips.
13. **RustChunk implementation mapping:** No baseline mapping; optional Carrier codec only after separate approval.
14. **Evidence required before adoption:** Independent NBT wire-format review and adversarial limits/schema tests.
15. **Completion state:** COMPLETE_STATIC

## 0823 — `crates/horizon-world/src/carrier/contact.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b22659fd1e68466257c232b0347e941ba936f314`
3. **Size:** 75,681 bytes
4. **Coverage:** 1–1,972 EOF (1,972 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Pure rigid-transform/contact kernel for moving structures: canonical quaternions, oriented voxel boxes, swept translation SAT, conservative-advancement rotation, stable contacts and sparse ray clipping.
6. **Dependencies / cross-references:** Carrier geometry, transforms, voxel shapes, obstacles, budgets and contact identity.
7. **Implementation / logic:** Broad phase uses transformed bounds, narrow phase actual voxel boxes; movement is bounded and refuses exhausted budgets; touching can slide; docs say no gameplay wiring.
8. **Findings:** The collision kernel only serves the experimental Carrier moving-structure model and explicitly has no gameplay wiring.
9. **RustChunk relevance:** No baseline mapping; future moving-structures extension only.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Moving-structures, Collision-kernel, Optional-future, Mod-API; **Reason:** The collision kernel only serves the experimental Carrier moving-structure model and explicitly has no gameplay wiring.
11. **Target-version implications:** It is not Vanilla entity/block collision and has no target 1.20.1 baseline role.
12. **Follow-up checks:** Exclude from baseline; future use needs independent SAT, continuous rotation, epsilon, numeric-extreme and deterministic-contact validation.
13. **RustChunk implementation mapping:** No baseline mapping; optional Carrier collision extension.
14. **Evidence required before adoption:** Geometric oracle, swept collision tests, deterministic contacts and mobile performance evidence.
15. **Completion state:** COMPLETE_STATIC

## 0824 — `crates/horizon-world/src/carrier/mod.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5651bf3658b0f6cab6f620921ef03927b05f72ef`
3. **Size:** 404 bytes
4. **Coverage:** 1–10 EOF (10 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Declares Carrier submodules codec, contact, model and region_strict.
6. **Dependencies / cross-references:** Rust module namespace and Carrier design docs.
7. **Implementation / logic:** Only module docs and public declarations; describes pure disabled components with no gameplay wiring.
8. **Findings:** This module exposes only disabled Carrier submodules; declaration does not mean children are reviewed or enabled.
9. **RustChunk relevance:** No Vanilla baseline mapping; optional future Carrier namespace only.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Moving-structures, Module-wiring, Optional-future; **Reason:** This module exposes only disabled Carrier submodules; declaration does not mean children are reviewed or enabled.
11. **Target-version implications:** No 1.20.1 Vanilla mapping; this namespace is an optional custom extension only.
12. **Follow-up checks:** Keep out of baseline; independently audit every child module before future activation.
13. **RustChunk implementation mapping:** No baseline mapping; optional Carrier module namespace.
14. **Evidence required before adoption:** Separate review of each child source and explicit approval before enabling.
15. **Completion state:** COMPLETE_STATIC

## 0825 — `crates/horizon-world/src/carrier/model.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ad8dbbfe207d9dc55dcfc7ec53b622053e10231c`
3. **Size:** 28,723 bytes
4. **Coverage:** 1–772 EOF (772 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Custom Carrier identity/generation/revision, rigid transform and sorted local block cells with optional block-entity payloads.
6. **Dependencies / cross-references:** Carrier transforms, block IDs/properties, block-entity bytes and custom persistence model.
7. **Implementation / logic:** Limits 4096 cells, i8 local coordinates, 64 KiB per-cell and 16 MiB aggregate; rejects air, malformed state/property tokens, duplicates and noncanonical transforms; docs say no gameplay integration.
8. **Findings:** The model is a custom Carrier persistence model, not Vanilla Level/Chunk/Structure storage; its limits must not leak into chunk data.
9. **RustChunk relevance:** No 1.20.1 Vanilla mapping; optional custom moving-structure API only.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Moving-structures, Data-model, Optional-future, Mod-API; **Reason:** The model is a custom Carrier persistence model, not Vanilla Level/Chunk/Structure storage; its limits must not leak into chunk data.
11. **Target-version implications:** No 1.20.1 Vanilla mapping; reconsider only under a separately approved moving-structures extension.
12. **Follow-up checks:** If scope changes, validate bounds, local coordinates, identifier/property grammar, payload ownership and NBT compatibility.
13. **RustChunk implementation mapping:** No baseline mapping; optional Carrier data model.
14. **Evidence required before adoption:** Adversarial bounds/schema tests and explicit approval for any future moving-structure extension.
15. **Completion state:** COMPLETE_STATIC

