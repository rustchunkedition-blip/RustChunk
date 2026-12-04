<!-- 200-ID audit window 0801–1000; completed 0801–0900 Exceptional grant plus active Ordinary 50-file grant 0901–1000. -->

# RustChunk — Starling Source Audit Ledger (0801–1000)

Source repository/ref: `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`  
Pinned recursive tree: `6acb102d50d80693b093ea955441659e2e438a09`  
RustChunk repository/branch: `rustchunkedition-blip/RustChunk` / `audit/initial-review`

This is the single cumulative Ledger for the full 200-ID window 0801–1000. IDs 0801–0950 are complete: 0801–0900 under the prior Exceptional grant and 0901–0950 under the previous Ordinary 50-file grant, both checkpointed and QA-verified. IDs 0951–1000 are authorized under a new Ordinary 50-file grant, with checkpoints 0951–0975 and 0976–1000.

At the original freeze, IDs 0801–0900 were selected in the Master Register as `UNREVIEWED`. **Current content status (2026-12-04):** IDs 0801–0900 have 100 `COMPLETE_STATIC` records and all four checkpoints PASS. IDs 0901–0950 have 50 additional `COMPLETE_STATIC` records and both checkpoints independently passed read-back QA. IDs 0951–1000 have 50 `COMPLETE_STATIC` records across two checkpoints, both independently read-back QA-verified. The cumulative Ledger contains 200 sequential records 0801–1000. The records below preserve pinned source identity, exact byte size, full EOF coverage, the 15-field schema and target-version findings.

The filename identifies the complete 200-ID window, not the current number of records. Maximum capacity: 200 records. The 0951–1000 authorization is closed; do not inspect IDs after 1000 without a separate explicit grant.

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

## 0826 — `crates/horizon-world/src/carrier/region_strict.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8ffc05f70303c86eb017691b918965ac1ab8fba9`
3. **Size:** 6,439 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Strict low-level reader for a region chunk, distinguishing a well-formed absent entry from corrupt region data and refusing to fabricate missing content.
6. **Dependencies / cross-references:** Region file header/sector tables, compression decoder, external MCC payloads, bounded NBT parser and chunk positions.
7. **Implementation / logic:** Validates the full 8 KiB header, sector bounds, payload length, supported compression, external file size, decompression and exact NBT consumption; missing/corrupt states have separate typed outcomes.
8. **Findings:** This is for the disabled custom Carrier recovery path and explicitly bypasses the normal chunk loader; the 64 MiB external-stream cap and error policy are not baseline gameplay features.
9. **RustChunk relevance:** Not needed for a first playable Vanilla 1.20.1 world; retain only if a separately approved strict Carrier/recovery feature is added.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Carrier-recovery, Strict-region-read, Optional-future; **Reason:** This is for the disabled custom Carrier recovery path and explicitly bypasses the normal chunk loader; the 64 MiB external-stream cap and error policy are not baseline gameplay features.
11. **Target-version implications:** Do not connect this path to normal chunk absence/generation. A future recovery implementation must compare Anvil region semantics and external .mcc rules with 1.20.1.
12. **Follow-up checks:** Compare header edge cases, overlapping/short sectors, compression IDs, external MCC naming/limits, NBT trailing bytes, missing vs corrupt distinction and safe refusal.
13. **RustChunk implementation mapping:** No baseline mapping; optional strict region-recovery tool for a future custom moving-structure system.
14. **Evidence required before adoption:** Independent Anvil/MCC fixtures from 1.20.1, corrupt-region corpus, bounded decompression and proof that normal chunk loading is unaffected.
15. **Completion state:** COMPLETE_STATIC

## 0827 — `crates/horizon-world/src/climbing.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9bee4309463297fc45ea716ff307e1ffe367546d`
3. **Size:** 16,864 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Implements climbable block/entity checks and the movement restrictions/adjustments applied while an entity climbs.
6. **Dependencies / cross-references:** Block tags and state properties for ladder/vines/scaffolding, entity movement flags, collision and water state, world callbacks.
7. **Implementation / logic:** Selects climbable conditions and clamps/adjusts vertical/horizontal movement through ordered entity/world queries; special cases rely on block tags and entity state.
8. **Findings:** Core ladder/vine climbing is Vanilla behaviour, but the pinned registry contains later block types and its provider/API order belongs to Starling 26.3.
9. **RustChunk relevance:** Port the 1.20.1 ladder/vine/scaffolding rules only; filter every later block/tag and preserve target movement order.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Movement-state, Collision-context, Version-specific; **Reason:** Core ladder/vine climbing is Vanilla behaviour, but the pinned registry contains later block types and its provider/API order belongs to Starling 26.3.
11. **Target-version implications:** Compare all climbable tags/states, block placement orientation, water and crouch/sprint interaction, movement clamps, collision edges and client/server parity.
12. **Follow-up checks:** Entity movement's climbable-state predicate and collision/motion adjustment.
13. **RustChunk implementation mapping:** Target 1.20.1 source/tag inventory, deterministic movement vectors and edge cases for ladders, vines, scaffolding and world boundaries.
14. **Evidence required before adoption:** Compare the mapped implementation (Target 1.20.1 source/tag inventory, deterministic movement vectors and edge cases for ladders, vines, scaffolding and world boundaries.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Entity movement's climbable-state predicate and collision/motion adjustment.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0828 — `crates/horizon-world/src/collision.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e4e566a83c3b0a308125eabf16cd9e87e9fccc41`
3. **Size:** 17,436 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Builds and stores collision/outline shape data bound to block-state registry entries, including canonical shape identities and cached lookups.
6. **Dependencies / cross-references:** Block registry/state IDs, NBT/serialized shape data, voxel geometry and collision/interaction consumers.
7. **Implementation / logic:** Decodes shape tables against the registry, preserves canonical alias identity, and exposes cached shape access rather than rebuilding geometry on hot paths.
8. **Findings:** Shape identity and registry binding are important, but the source is pinned to 26.3 blocks/properties and cannot be treated as a target-version collision table.
9. **RustChunk relevance:** Reuse the registry-bound cache architecture after replacing all state IDs, shapes, defaults and state counts with 1.20.1 exports.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Voxel-shape, Registry-cache, Identity-order, Version-specific; **Reason:** Shape identity and registry binding are important, but the source is pinned to 26.3 blocks/properties and cannot be treated as a target-version collision table.
11. **Target-version implications:** Compare every 1.20.1 block-state collision/outline shape, alias identity, cache completeness, malformed table refusal and reload lifetime.
12. **Follow-up checks:** Target BlockState collision/outline shape registry and block-collision scan.
13. **RustChunk implementation mapping:** Full target-version state/shape export, canonical alias tests, corrupt-table tests and registry identity checks.
14. **Evidence required before adoption:** Compare the mapped implementation (Full target-version state/shape export, canonical alias tests, corrupt-table tests and registry identity checks.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Target BlockState collision/outline shape registry and block-collision scan.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0829 — `crates/horizon-world/src/collision_context.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `da57b2c53cbc3d298b1007c5a3c0eb6c2d86e12f`
3. **Size:** 6,247 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Represents the entity/item/placement context used when a block computes contextual collision or support shapes.
6. **Dependencies / cross-references:** Entity kind and pose, held item/hand, dimensions, descending state, placement context, world fluid/block queries.
7. **Implementation / logic:** Captures the native context flags and exposes context-dependent properties through callbacks; living-entity fluid-standing checks are distinct from placement and empty contexts.
8. **Findings:** Context is essential for dynamic shapes, but later block/entity types and callback signatures must be filtered against 1.20.1.
9. **RustChunk relevance:** Port the context contract with only 1.20.1 entity kinds, item predicates and shape rules.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Entity-context, Item-context, Fluid-interaction, Version-specific; **Reason:** Context is essential for dynamic shapes, but later block/entity types and callback signatures must be filtered against 1.20.1.
11. **Target-version implications:** Verify null/entity contexts, placement context, held item identity, crouching/descending flags, fluid surface tests and query ordering.
12. **Follow-up checks:** BlockState.getCollisionShape/getShape and placement-support context.
13. **RustChunk implementation mapping:** Target Java source traces for every context branch and geometry parity fixtures for fences, gates, scaffolding and fluid-edge cases.
14. **Evidence required before adoption:** Compare the mapped implementation (Target Java source traces for every context branch and geometry parity fixtures for fences, gates, scaffolding and fluid-edge cases.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: BlockState.getCollisionShape/getShape and placement-support context.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0830 — `crates/horizon-world/src/collision_exclusions.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `55475c24b49e32d5a519c18966176cb2cfc16ea0`
3. **Size:** 12,759 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Defines explicit exclusion regions/objects used by a custom collision bypass layer rather than ordinary block/entity collision.
6. **Dependencies / cross-references:** Custom region IDs, block/entity collision hooks and bounded exclusion descriptors.
7. **Implementation / logic:** Parses/validates the custom exclusion collection, enforces finite geometry and capacity limits, and keeps this policy separate from entity/world-border collision.
8. **Findings:** Feature-specific custom/portal-style collision exclusions are not part of Vanilla 1.20.1's base collision contract; importing it would introduce an unrequested extension.
9. **RustChunk relevance:** Exclude from the Vanilla baseline. Revisit only if a separately approved mod/portal API needs this custom policy.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Custom-collision-exclusions, Mod-extension, Bounded-list; **Reason:** Feature-specific custom/portal-style collision exclusions are not part of Vanilla 1.20.1's base collision contract; importing it would introduce an unrequested extension.
11. **Target-version implications:** Ensure the normal world-border, entity and block collision paths remain independent; if ever enabled, validate bounds and non-overlap semantics.
12. **Follow-up checks:** No baseline mapping; optional custom mod collision-exclusion service.
13. **RustChunk implementation mapping:** Explicit feature approval, target API contract and adversarial geometry/budget tests.
14. **Evidence required before adoption:** Compare the mapped implementation (Explicit feature approval, target API contract and adversarial geometry/budget tests.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline mapping; optional custom mod collision-exclusion service.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0831 — `crates/horizon-world/src/combat_rules.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b6baa708cb29b0be19d611251c50758b0ab156b7`
3. **Size:** 1,691 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Applies armor/toughness and protection-damage formulas used by combat resolution.
6. **Dependencies / cross-references:** Armor attribute, toughness, damage amount, protection enchantments and entity/world callbacks.
7. **Implementation / logic:** Separates post-armor and post-magic calculations; uses the target-style damage formula with floating-point ordering and special numeric handling.
8. **Findings:** Combat mathematics is Vanilla-like, but exact source call order, float conversion and effect/enchantment providers must match 1.20.1.
9. **RustChunk relevance:** Use as a calculation reference; rebuild the 1.20.1 combat dispatch and preserve Java float precision/ordering.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Armor-math, Floating-point-order, Version-specific; **Reason:** Combat mathematics is Vanilla-like, but exact source call order, float conversion and effect/enchantment providers must match 1.20.1.
11. **Target-version implications:** Compare armor/toughness bounds, zero/negative/NaN damage, protection levels, bypass tags, stat award ordering and rounding.
12. **Follow-up checks:** LivingEntity hurt pipeline: armor reduction, resistance and enchantment protection.
13. **RustChunk implementation mapping:** Bitwise numeric fixtures and callback traces against Minecraft 1.20.1 source behaviour.
14. **Evidence required before adoption:** Compare the mapped implementation (Bitwise numeric fixtures and callback traces against Minecraft 1.20.1 source behaviour.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: LivingEntity hurt pipeline: armor reduction, resistance and enchantment protection.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0832 — `crates/horizon-world/src/component_durability.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5bf576c08b8f8314af11652899bcf078a8e8f7d5`
3. **Size:** 5,855 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Implements durability through the modern item data-component model, including component-based item properties and damage handling.
6. **Dependencies / cross-references:** DataComponent item stacks, component patch/update APIs, item registries and durability callbacks.
7. **Implementation / logic:** Reads/writes durability through component values and coordinates break/repair transitions with the modern stack representation.
8. **Findings:** Minecraft 1.20.1 uses the legacy ItemStack/NBT model rather than the 1.20.5 data-component baseline; this implementation is version-incompatible without a rewrite.
9. **RustChunk relevance:** Do not port this component layer into the 1.20.1 Vanilla baseline. Implement legacy Damage tag and ItemStack durability rules from the target source.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Data-components, Post-1.20.1, Item-system; **Reason:** Minecraft 1.20.1 uses the legacy ItemStack/NBT model rather than the 1.20.5 data-component baseline; this implementation is version-incompatible without a rewrite.
11. **Target-version implications:** Compare target legacy damage NBT, max-damage defaults, unbreakable handling, break callback, creative exemption and item damage statistics.
12. **Follow-up checks:** No baseline mapping; later-version item-component implementation only.
13. **RustChunk implementation mapping:** Target 1.20.1 ItemStack/Item durability source and NBT fixtures; demonstrate no data-component IDs leak into the target.
14. **Evidence required before adoption:** Compare the mapped implementation (Target 1.20.1 ItemStack/Item durability source and NBT fixtures; demonstrate no data-component IDs leak into the target.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline mapping; later-version item-component implementation only.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0833 — `crates/horizon-world/src/component_patch.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `675ddce1dc384c602b0022bfe2dc7f84d84cec08`
3. **Size:** 6,731 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Provides immutable item-component patches/updates, sharing values until a mutation requires a new representation.
6. **Dependencies / cross-references:** Modern item component maps, Arc-backed values, patch application and item stack synchronization.
7. **Implementation / logic:** Applies/removes/replaces component values with copy-on-write semantics and immutable snapshots for readers.
8. **Findings:** The data model depends on the post-1.20.1 component architecture; the copy-on-write idea is generic but the source API/data model is not a Vanilla 1.20.1 requirement.
9. **RustChunk relevance:** Exclude from the target runtime implementation; use ordinary ItemStack/NBT semantics unless a generic cache concept proves useful later.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Component-patch, Post-1.20.1, Copy-on-write; **Reason:** The data model depends on the post-1.20.1 component architecture; the copy-on-write idea is generic but the source API/data model is not a Vanilla 1.20.1 requirement.
11. **Target-version implications:** Check whether any shared immutability/performance problem exists in the target design before adopting a new abstraction; preserve legacy NBT serialization.
12. **Follow-up checks:** No baseline mapping; optional later-version item component infrastructure.
13. **RustChunk implementation mapping:** An independently justified target-version requirement and tests proving equivalent legacy stack/NBT semantics.
14. **Evidence required before adoption:** Compare the mapped implementation (An independently justified target-version requirement and tests proving equivalent legacy stack/NBT semantics.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline mapping; optional later-version item component infrastructure.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0834 — `crates/horizon-world/src/compression.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `060b8a4779a6fff6be8dd4f2432668c35e0f784d`
3. **Size:** 21,597 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Provides compression/decompression implementations for region and chunk payloads, including gzip/zlib/none and an LZ4 path.
6. **Dependencies / cross-references:** Region file headers, Java-compatible compression streams, bounded decompression, thread-local/reused codec state and I/O error mapping.
7. **Implementation / logic:** Maps native compression identifiers, streams bounded payloads and reuses codec state; LZ4 framing is implemented as a distinct compatibility path.
8. **Findings:** Gzip/zlib/none are central Anvil interoperability concerns; LZ4 is a later/custom extension and must not be assumed accepted by 1.20.1 vanilla.
9. **RustChunk relevance:** Retain only target-supported compression IDs and exact Java framing; gate or omit the LZ4 extension for the vanilla baseline.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Region-codecs, LZ4-extension, Resource-bounds, Version-specific; **Reason:** Gzip/zlib/none are central Anvil interoperability concerns; LZ4 is a later/custom extension and must not be assumed accepted by 1.20.1 vanilla.
11. **Target-version implications:** Compare compression byte IDs, gzip/zlib streams, truncated data, output-size limits, external MCC payloads, reuse/thread-safety and 1.20.1 LZ4 absence.
12. **Follow-up checks:** RegionFile/Chunk compression and bounded NBT chunk loading/saving.
13. **RustChunk implementation mapping:** Round-trip region fixtures produced by Java 1.20.1, unknown ID refusal, decompression bombs, stream truncation and concurrency tests.
14. **Evidence required before adoption:** Compare the mapped implementation (Round-trip region fixtures produced by Java 1.20.1, unknown ID refusal, decompression bombs, stream truncation and concurrency tests.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: RegionFile/Chunk compression and bounded NBT chunk loading/saving.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0835 — `crates/horizon-world/src/condition_log_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `7bd8703a70d629cc129289b97827b546216527ec`
3. **Size:** 3,524 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Tests diagnostics for unknown NeoForge load conditions, including unknown nodes below true/false combinators and duplicate reporting.
6. **Dependencies / cross-references:** Conditions evaluator, logger capture, resource paths and mod namespace ownership.
7. **Implementation / logic:** Installs a thread-local log capture and asserts a foreign unknown condition excludes a file and is logged once; includes a no-registration fallback case.
8. **Findings:** Test-only source and its subject (NeoForge load conditions) is outside the Vanilla 1.20.1 target; source tests were inspected but not executed.
9. **RustChunk relevance:** Do not include in the game runtime. Keep as reference only if a separately approved mod-load-condition subsystem is implemented.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, NeoForge-conditions, Logging; **Reason:** Test-only source and its subject (NeoForge load conditions) is outside the Vanilla 1.20.1 target; source tests were inspected but not executed.
11. **Target-version implications:** Should an optional mod condition engine be approved, verify fail-closed nested unknown semantics and one-time log capture.
12. **Follow-up checks:** No baseline runtime mapping; optional test fixture for a future mod loader.
13. **RustChunk implementation mapping:** Targeted unit tests under an approved mod subsystem; none were run during this static audit.
14. **Evidence required before adoption:** Compare the mapped implementation (Targeted unit tests under an approved mod subsystem; none were run during this static audit.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline runtime mapping; optional test fixture for a future mod loader.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0836 — `crates/horizon-world/src/condition_registry_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a9a6c924af51ec1006618daed2a22f5f251e208b`
3. **Size:** 6,556 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Tests registered/foreign condition handling, per-entry caching, reload invalidation, concurrency and namespace ownership.
6. **Dependencies / cross-references:** LoadConditions registry, lookup callbacks, mod inventory snapshots, concurrent readers and diagnostic caches.
7. **Implementation / logic:** Exercises nested `and/or/not`, unknown condition failures, cache identity, reload generations and reader sharing.
8. **Findings:** Test-only and explicitly tied to NeoForge's mod condition registry; not needed by the Vanilla 1.20.1 core.
9. **RustChunk relevance:** Exclude from baseline; these tests become relevant only if a mod loader's resource conditions are deliberately supported.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, NeoForge-conditions, Concurrency; **Reason:** Test-only and explicitly tied to NeoForge's mod condition registry; not needed by the Vanilla 1.20.1 core.
11. **Target-version implications:** Future mod-loader implementation should preserve cache invalidation, side-specific inventory and concurrent read semantics.
12. **Follow-up checks:** No baseline mapping; test evidence for optional NeoForge-like condition support.
13. **RustChunk implementation mapping:** Explicit mod-loader scope plus executable concurrency/reload tests; not run in this audit.
14. **Evidence required before adoption:** Compare the mapped implementation (Explicit mod-loader scope plus executable concurrency/reload tests; not run in this audit.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline mapping; test evidence for optional NeoForge-like condition support.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0837 — `crates/horizon-world/src/conditions.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `1846641464ea62364ae9c75875857ef544039a1f`
3. **Size:** 23,376 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Evaluates `neoforge:conditions` for resource files, including built-in boolean operators, mod_loaded and registered condition handlers.
6. **Dependencies / cross-references:** Resource pack selection, mod inventory, registered lookup, per-candidate caches and diagnostics.
7. **Implementation / logic:** Evaluates nested trees without allowing unknown conditions to become true through `not`; captures inventory snapshots, caches answers and scopes errors by resource folder.
8. **Findings:** NeoForge-specific resource loading is absent from the Vanilla 1.20.1 baseline; adopting it would change pack selection and introduce a mod API.
9. **RustChunk relevance:** Do not port to the Vanilla baseline. Treat it as optional mod integration only if explicitly added later.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** NeoForge, Mod-resource-conditions, Cache; **Reason:** NeoForge-specific resource loading is absent from the Vanilla 1.20.1 baseline; adopting it would change pack selection and introduce a mod API.
11. **Target-version implications:** Check the target resource reload model and registry lifecycle before considering any plugin; do not make mod conditions a default assumption.
12. **Follow-up checks:** No baseline mapping; optional resource-loader extension.
13. **RustChunk implementation mapping:** Separately approved mod loader, exact target API and fail-closed/cache/reload unit tests.
14. **Evidence required before adoption:** Compare the mapped implementation (Separately approved mod loader, exact target API and fail-closed/cache/reload unit tests.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline mapping; optional resource-loader extension.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0838 — `crates/horizon-world/src/consumable.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4cf9d05cb91399982b60656324029b1905239ab9`
3. **Size:** 6,918 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Implements the modern Consumable item component, including timed use, consume conditions, particle/sound emission and listener callbacks.
6. **Dependencies / cross-references:** Component-backed ItemStack, FoodProperties, random sources, effects, server-player statistics and item consumption callbacks.
7. **Implementation / logic:** Separates immediate vs timed consume, queries food eligibility, emits ordered particles/sounds, awards server criteria, applies effects and shrinks the stack subject to infinite materials.
8. **Findings:** The component model and hook surface are from the post-1.20.1 item system; the 1.20.1 food/use path is implemented through legacy item classes and NBT.
9. **RustChunk relevance:** Exclude this component implementation; port the 1.20.1 item-use/food behaviour from target sources instead.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Data-components, 1.20.5+, Item-use; **Reason:** The component model and hook surface are from the post-1.20.1 item system; the 1.20.1 food/use path is implemented through legacy item classes and NBT.
11. **Target-version implications:** Compare consume duration, RNG draw count, sound pitch, event ordering, effects, stack shrink and player statistics to the target legacy implementation.
12. **Follow-up checks:** No baseline mapping; later Data Components consumable path.
13. **RustChunk implementation mapping:** Target 1.20.1 item use/food source traces and deterministic RNG/callback fixtures.
14. **Evidence required before adoption:** Compare the mapped implementation (Target 1.20.1 item use/food source traces and deterministic RNG/callback fixtures.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline mapping; later Data Components consumable path.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0839 — `crates/horizon-world/src/consume_effect.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8f0bdd4a794a278d6c2a222686d2b2776a29695b`
3. **Size:** 3,944 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Defines modern consumable effects for applying/removing status effects, clearing all effects and playing a sound.
6. **Dependencies / cross-references:** Component-driven effect lists/tags, EffectInstance copies, random source, level, block position and sound category.
7. **Implementation / logic:** Applies status effects with probability, resolves tag sets when execution begins, removes matching effects or all effects, and dispatches sound.
8. **Findings:** This is tied to the newer consumable component contract; 1.20.1 item-use effects have a different legacy representation and callback path.
9. **RustChunk relevance:** Do not adopt the component schema; map target consumable effect behaviours from 1.20.1 item classes/NBT.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Data-components, 1.20.5+, Status-effects; **Reason:** This is tied to the newer consumable component contract; 1.20.1 item-use effects have a different legacy representation and callback path.
11. **Target-version implications:** Compare effect probability RNG, copy semantics, tag rebinding, server/client side and sound source/position.
12. **Follow-up checks:** No baseline mapping; optional later-version consumable effect component.
13. **RustChunk implementation mapping:** Target 1.20.1 potion/food effect fixtures and source-level callback comparison.
14. **Evidence required before adoption:** Compare the mapped implementation (Target 1.20.1 potion/food effect fixtures and source-level callback comparison.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline mapping; optional later-version consumable effect component.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0840 — `crates/horizon-world/src/damage_immunity.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `7826e3ed725075322318f8251c8ac58ad5dfb3bd`
3. **Size:** 3,035 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Models Entity/LivingEntity/Player damage-immunity predicates, including invulnerability bypass, fire/fall, drowning/freezing and dimension transitions.
6. **Dependencies / cross-references:** Damage-type tags, entity flags, enchantment immunity, player game mode, server/client state and world rules.
7. **Implementation / logic:** Preserves short-circuit order: removed/invulnerable/fire/fall checks for base, enchantment immunity for living, then player-specific damage rules, pearl and client-loaded checks.
8. **Findings:** Core damage immunity is Vanilla behaviour but this source is a factored provider model; tag names and exact query order must be validated against 1.20.1.
9. **RustChunk relevance:** Use as a reference for the target damage source/immunity path, rebuilding 1.20.1 damage tags and conditions.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Damage-immunity, Predicate-order, Version-specific; **Reason:** Core damage immunity is Vanilla behaviour but this source is a factored provider model; tag names and exact query order must be validated against 1.20.1.
11. **Target-version implications:** Test each predicate short-circuit, bypass tag, creative source, enchantment protection, special player damage rules, dimension change and client load.
12. **Follow-up checks:** Entity.isInvulnerableTo, LivingEntity.isInvulnerableTo and Player/ServerPlayer damage overrides.
13. **RustChunk implementation mapping:** Target 1.20.1 source traces and truth-table tests over all source tags and player state combinations.
14. **Evidence required before adoption:** Compare the mapped implementation (Target 1.20.1 source traces and truth-table tests over all source tags and player state combinations.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Entity.isInvulnerableTo, LivingEntity.isInvulnerableTo and Player/ServerPlayer damage overrides.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0841 — `crates/horizon-world/src/damage_reduction.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `14dbd5f083b12baa42aa930b4b096405f5e8087c`
3. **Size:** 3,807 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Applies armor, resistance and enchantment-protection reductions and the associated server-player statistics.
6. **Dependencies / cross-references:** Armor attributes, damage bypass tags, resistance amplifier, server level, protection enchantments and attacker/victim player state.
7. **Implementation / logic:** Runs armor first, then resistance and protection; records the resisted damage on victim or attacker based on server-player identity and preserves early exits for bypass/zero damage.
8. **Findings:** Reduction order and statistics are gameplay-visible; the helper abstraction is useful but damage formulas, stat rules and tags are target-version contracts.
9. **RustChunk relevance:** Rebuild under 1.20.1 DamageSource/CombatRules; preserve exact float operations and server-side stat dispatch.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Damage-reduction, Armor-resistance, Stat-callback-order; **Reason:** Reduction order and statistics are gameplay-visible; the helper abstraction is useful but damage formulas, stat rules and tags are target-version contracts.
11. **Target-version implications:** Compare bypass combinations, resistance levels, negative/NaN/zero damage, protection enchantments, stat thresholds and repeated player lookups.
12. **Follow-up checks:** LivingEntity armor reduction, magic absorption and protection enchantment flow.
13. **RustChunk implementation mapping:** Bitwise damage cases plus server/client/stat callback traces from the 1.20.1 target.
14. **Evidence required before adoption:** Compare the mapped implementation (Bitwise damage cases plus server/client/stat callback traces from the 1.20.1 target.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: LivingEntity armor reduction, magic absorption and protection enchantment flow.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0842 — `crates/horizon-world/src/damage_source.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9d3980740b2dfcae893892cf97d52f8251a29438`
3. **Size:** 10,272 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Loads a typed damage definition catalog and tag sets, and exposes DamageSource identity, direct/causing entity, weapon, position and difficulty-scaling queries.
6. **Dependencies / cross-references:** Damage type JSON/resources, frozen registry IDs, damage tags, world pack overlays and entity/weapon callbacks.
7. **Implementation / logic:** Validates canonical names and version, builds stable local definitions and resolved tags, snapshots data-pack changes and distinguishes local IDs from synchronized wire IDs.
8. **Findings:** DamageSource and damage-type tags are central to Vanilla, but the pinned registry/data version and definitions are 26.3 rather than 1.20.1.
9. **RustChunk relevance:** Reuse the immutable catalog/identity boundaries only after importing exact 1.20.1 damage types, tags and wire registry mapping.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Damage-type-registry, Tag-snapshots, Version-specific; **Reason:** DamageSource and damage-type tags are central to Vanilla, but the pinned registry/data version and definitions are 26.3 rather than 1.20.1.
11. **Target-version implications:** Check definition order, tag replacement/required entries, pack reload, direct vs causing entity, weapon/position fallbacks, difficulty scaling and creative-source dispatch.
12. **Follow-up checks:** Target DamageSource, DamageType registry, damage message/scaling/exhaustion and bypass tags.
13. **RustChunk implementation mapping:** Complete target damage registry export, Java 1.20.1 tag fixtures, data-pack overlay tests and packet ID parity.
14. **Evidence required before adoption:** Compare the mapped implementation (Complete target damage registry export, Java 1.20.1 tag fixtures, data-pack overlay tests and packet ID parity.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Target DamageSource, DamageType registry, damage message/scaling/exhaustion and bypass tags.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0843 — `crates/horizon-world/src/damage_source/resources.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0514a63c461a347228b0d2a839af24668f9bc221`
3. **Size:** 9,928 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Reads damage-type and damage-tag resources from the root and enabled pack layers, with ordered application and typed codec conversion.
6. **Dependencies / cross-references:** Resource directories, horizon-data prepared assets, PackOverlay precedence, tag references and registry lookups.
7. **Implementation / logic:** Orders resources by identifier file path/namespace, applies tag versions, resolves required/optional refs, and reloads tags separately from frozen definitions.
8. **Findings:** The resource/tag overlay model is general, but this uses current Starling pack/condition hooks and may include NeoForge conditions absent in Vanilla 1.20.1.
9. **RustChunk relevance:** Use only after adapting resource-stack ordering and damage tag loading to the 1.20.1 pack/registry APIs; omit NeoForge condition semantics.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Resource-overlays, TagLoader, Registry-order; **Reason:** The resource/tag overlay model is general, but this uses current Starling pack/condition hooks and may include NeoForge conditions absent in Vanilla 1.20.1.
11. **Target-version implications:** Compare layer precedence, replace/remove operations, tag cycles, optional/missing required entries, resource order and registry reload snapshot.
12. **Follow-up checks:** Damage-type and DamageSource tag resource loading.
13. **RustChunk implementation mapping:** Target 1.20.1 resource pack fixtures and direct comparison with Java TagLoader ordering/error semantics.
14. **Evidence required before adoption:** Compare the mapped implementation (Target 1.20.1 resource pack fixtures and direct comparison with Java TagLoader ordering/error semantics.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Damage-type and DamageSource tag resource loading.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0844 — `crates/horizon-world/src/damage_source/resources/tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `59cfd5ef769d52d5387c8ae6f6ed349ac660a44d`
3. **Size:** 9,803 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Tests damage catalog loading, data-pack overrides, tag reload behaviour, optional/required entries, resource conditions and immutable base snapshots.
6. **Dependencies / cross-references:** DamageSource Catalog, PackOverlay, temporary resource files, tag resolution and condition filtering.
7. **Implementation / logic:** Builds independent temporary worlds and tests overlay ordering, frozen IDs across reload, optional refs, corrupt definitions and rejected overrides.
8. **Findings:** Test-only; it provides evidence about current Starling resource contracts but does not execute or prove 1.20.1 parity.
9. **RustChunk relevance:** Keep as a design reference only; build target-specific tests after the 1.20.1 resource stack is implemented.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Resource-overlays, Damage-registry; **Reason:** Test-only; it provides evidence about current Starling resource contracts but does not execute or prove 1.20.1 parity.
11. **Target-version implications:** Reproduce relevant scenarios using target pack stack rules; deliberately exclude NeoForge-condition expectations from Vanilla.
12. **Follow-up checks:** No runtime mapping; test fixture patterns for damage registry/resource reload.
13. **RustChunk implementation mapping:** Executable 1.20.1 fixtures for registry stability and tag overlays; source tests were read only and not run.
14. **Evidence required before adoption:** Compare the mapped implementation (Executable 1.20.1 fixtures for registry stability and tag overlays; source tests were read only and not run.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No runtime mapping; test fixture patterns for damage registry/resource reload.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0845 — `crates/horizon-world/src/datafix/block_state_data.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `dca48ad82a654c1d2290c160d1cc4b0ebddd4cf0`
3. **Size:** 7,139 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Maps numeric 1.12 block IDs/data values and old state tags to flattened 1.13 block states using Vanilla registration-order tables.
6. **Dependencies / cross-references:** Prepared game-jar lookup data, old block-state tags, 4096 numeric ID slots, registry defaults and DataFixer schema.
7. **Implementation / logic:** Loads `register`-ordered mappings, preserves per-registration state identity, defaults unregistered data values by block ID and upgrades known legacy names/properties.
8. **Findings:** Essential only when importing pre-flattening worlds; a fresh 1.20.1 world never uses numeric block-state IDs in this representation.
9. **RustChunk relevance:** Exclude from first-playable 1.20.1 path unless explicit legacy-world compatibility is required.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Legacy-world-migration, 1.12-to-1.13, Exported-tables; **Reason:** Essential only when importing pre-flattening worlds; a fresh 1.20.1 world never uses numeric block-state IDs in this representation.
11. **Target-version implications:** Validate exporter output, block-state alias identity, missing/default IDs, and exact 1.12 state conversion before any old-world migration.
12. **Follow-up checks:** No baseline runtime mapping; optional pre-1.13 DataFixer legacy table.
13. **RustChunk implementation mapping:** Prepared 1.12/1.13 Vanilla table export and golden legacy chunk fixtures.
14. **Evidence required before adoption:** Compare the mapped implementation (Prepared 1.12/1.13 Vanilla table export and golden legacy chunk fixtures.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline runtime mapping; optional pre-1.13 DataFixer legacy table.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0846 — `crates/horizon-world/src/datafix/chunk_flatten.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `83c43c9c0782ae1426b02afdf55ce6ba5076dbf6`
3. **Size:** 26,719 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Converts pre-flattening chunk palettes and numeric block IDs/data into flattened block-state palettes.
6. **Dependencies / cross-references:** BlockStateData table, DataFixer dynamic traversal, chunk section palette/packed storage and old chunk NBT fields.
7. **Implementation / logic:** Walks legacy section block states, upgrades numeric/name/property tuples, handles palettes and packed data, and updates chunk structures according to the historical flattening fix.
8. **Findings:** Targets old saves from before 1.13. It is not part of reading or creating a modern 1.20.1 chunk.
9. **RustChunk relevance:** Keep outside initial runtime; only include in a deliberately scoped legacy-world importer.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Legacy-world-migration, Flattening, 1.12-to-1.13; **Reason:** Targets old saves from before 1.13. It is not part of reading or creating a modern 1.20.1 chunk.
11. **Target-version implications:** Compare old palette bit packing, registry mappings, missing IDs, section traversal and DataVersion gates using original Java 1.12 saves.
12. **Follow-up checks:** No 1.20.1 fresh-world mapping; optional historical chunk conversion module.
13. **RustChunk implementation mapping:** Golden 1.12 chunk samples, exact block ID tables, palette round-trip and Java DataFixer output comparison.
14. **Evidence required before adoption:** Compare the mapped implementation (Golden 1.12 chunk samples, exact block ID tables, palette round-trip and Java DataFixer output comparison.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No 1.20.1 fresh-world mapping; optional historical chunk conversion module.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0847 — `crates/horizon-world/src/datafix/chunk_leaves.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `dc8c10a291d5f81ecf5d9e3f61a1210592d0c188`
3. **Size:** 15,895 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Applies historical leaf distance/persistence recalculation and trapped-chest migration to chunks in the old DataFixer pipeline.
6. **Dependencies / cross-references:** Block state tags, section palettes, chunk positions, neighbour leaves, old block entity identifiers and ordered Java-style collections.
7. **Implementation / logic:** Traverses sections and palettes, updates leaf distance/persistent properties and performs the trapped-chest state conversion using ordered position/state handling.
8. **Findings:** These are old data fixes that should already be represented in valid 1.20.1 world data; they are not runtime tick or placement mechanics.
9. **RustChunk relevance:** Exclude from fresh 1.20.1 startup; optional only for migrating saves whose DataVersion predates these fixes.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Legacy-world-migration, Leaves, Trapped-chest; **Reason:** These are old data fixes that should already be represented in valid 1.20.1 world data; they are not runtime tick or placement mechanics.
11. **Target-version implications:** Check exact cutoff DataVersions, leaf neighbourhood boundaries, missing chunks, trapped chest coordinate conversion and Java iteration order.
12. **Follow-up checks:** No baseline runtime mapping; optional DataFixer migration steps.
13. **RustChunk implementation mapping:** Pre/post-fix Java world samples and boundary tests for chunk edges and leaf-distance propagation.
14. **Evidence required before adoption:** Compare the mapped implementation (Pre/post-fix Java world samples and boundary tests for chunk edges and leaf-distance propagation.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline runtime mapping; optional DataFixer migration steps.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0848 — `crates/horizon-world/src/datafix/dynamic.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `467bec7621c68e19f94ed77d34a487e45e0e3550`
3. **Size:** 8,320 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Provides dynamic NBT/JSON helper operations for DataFixer transformations, including Java-style numeric conversion, rename/set/remove and recursive mapping.
6. **Dependencies / cross-references:** NBT tags, typed schema walkers, DataFix functions, Java numeric narrowing and JSON conversion.
7. **Implementation / logic:** Centralizes conversions and mutation helpers so fix implementations preserve tag types, integer narrowing, truncation/floor and null/missing behaviour.
8. **Findings:** These helpers encode important Java compatibility semantics, but they serve a migration framework and may contain Starling-specific schema assumptions.
9. **RustChunk relevance:** Consider as a reusable semantic reference if DataFixer is required; implement against RustChunk's 1.20.1 NBT and Java conversion contracts.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Java-semantics, NBT-dynamic, DataFixer; **Reason:** These helpers encode important Java compatibility semantics, but they serve a migration framework and may contain Starling-specific schema assumptions.
11. **Target-version implications:** Compare numeric tag types, overflow/narrowing, negative float conversion, absent fields, list/map behaviour, recursive mutation and UTF/JSON handling.
12. **Follow-up checks:** Target NBT/DataFixer dynamic conversion helpers.
13. **RustChunk implementation mapping:** Reference Java NBT values across all numeric tag types and 1.20.1 DataFixer before/after fixtures.
14. **Evidence required before adoption:** Compare the mapped implementation (Reference Java NBT values across all numeric tag types and 1.20.1 DataFixer before/after fixtures.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Target NBT/DataFixer dynamic conversion helpers.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0849 — `crates/horizon-world/src/datafix/files.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4406e40d5c4b8c57ce66659fdf7d358acdcaeaeb`
3. **Size:** 50,235 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Implements file-level conversion of older world layouts and data files, coordinating migration of level data, player files, dimensions, region folders and legacy structures.
6. **Dependencies / cross-references:** DataFixer schemas/fixes, world directory layout, region/POI/entity folders, saved data, staged `.datafix` files and level metadata.
7. **Implementation / logic:** Builds a migration plan from source DataVersion, transforms file families, stages changed files before replacement and only stamps the target DataVersion on successful completion.
8. **Findings:** Transactional staging and file-family separation are valuable, but the current path upgrades to Starling 26.3 and includes later world layout/schema rules.
9. **RustChunk relevance:** Reuse the migration safety architecture only with the DataVersion ceiling and file types for 1.20.1; do not run the 26.3 conversion pipeline against the target.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** World-file-upgrade, Transactional-staging, Version-specific; **Reason:** Transactional staging and file-family separation are valuable, but the current path upgrades to Starling 26.3 and includes later world layout/schema rules.
11. **Target-version implications:** Test cancellation/failure during staged writes, atomic replace, backup/recovery, corrupt file refusal, directory traversal, duplicate dimensions and DataVersion stamping.
12. **Follow-up checks:** Optional old-world importer and 1.20.1 world-save upgrade path.
13. **RustChunk implementation mapping:** Fault-injection filesystem tests, pre/post 1.20.1 world fixtures and proof that incomplete conversion never stamps success.
14. **Evidence required before adoption:** Compare the mapped implementation (Fault-injection filesystem tests, pre/post 1.20.1 world fixtures and proof that incomplete conversion never stamps success.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Optional old-world importer and 1.20.1 world-save upgrade path.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0850 — `crates/horizon-world/src/datafix/fixes_a.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `629981a744af05fe040bd94a9df37fb1ec61b76c`
3. **Size:** 36,451 bytes
4. **Coverage:** Complete source blob read through EOF; the exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Registers and applies migration steps keyed to DataVersions from Minecraft 1.20.2 through 1.20.6.
6. **Dependencies / cross-references:** Typed DataFixer schemas for signs, effects, projectiles, entities, block entities, items, attributes, banners, potions and new data components.
7. **Implementation / logic:** Includes sign text migration, random sequence/scoreboard changes, effect ID conversions, TNT/projectile item changes, block/entity renames, horse/wolf changes, position formats, bee/banner/potion/component updates and trial-spawner config migration.
8. **Findings:** The file header explicitly identifies fixes from 1.20.2 to 1.20.6 (keys 3564–3833); those transformations are later than the approved 1.20.1 target.
9. **RustChunk relevance:** Do not run these fixes in the 1.20.1 baseline. A target upgrader must stop before 1.20.2 and must never stamp a later schema version.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** DataFixer, 1.20.2-to-1.20.6, Post-target; **Reason:** The file header explicitly identifies fixes from 1.20.2 to 1.20.6 (keys 3564–3833); those transformations are later than the approved 1.20.1 target.
11. **Target-version implications:** Verify source DataVersion cutoffs and migration registration ordering; keep later component/trial-spawner data out of 1.20.1.
12. **Follow-up checks:** No baseline mapping; later-version world-upgrade chain only.
13. **RustChunk implementation mapping:** DataVersion-specific Java 1.20.2–1.20.6 fixtures, proving this module is excluded from a 1.20.1 ceiling.
14. **Evidence required before adoption:** Compare the mapped implementation (DataVersion-specific Java 1.20.2–1.20.6 fixtures, proving this module is excluded from a 1.20.1 ceiling.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline mapping; later-version world-upgrade chain only.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0851 — `crates/horizon-world/src/datafix/fixes_b.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `00424b976bb84d01b622cf8dcc1699a72289f0e5`
3. **Size:** 55,437 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Registers a later tranche of DataFixer transformations for world, entity, item, block-entity and resource data.
6. **Dependencies / cross-references:** DataFixer schemas, typed entity/item/block-entity walkers, NBT/JSON conversion helpers, data-version keys and registry renames.
7. **Implementation / logic:** Applies version-keyed transformations over saved structures; includes later schema changes across items, entities, block entities and world data.
8. **Findings:** Later-version migration chain, not the 1.20.1 baseline; applying it may introduce post-target fields and registry state.
9. **RustChunk relevance:** Exclude from the 1.20.1 DataFixer; keep later migration keys outside the target upgrader ceiling.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** DataFixer, Post-1.20.1, Versioned-migrations; **Reason:** Later-version migration chain, not the 1.20.1 baseline; applying it may introduce post-target fields and registry state.
11. **Target-version implications:** Confirm all registered keys are above the target ceiling; no later item components, registry entries or field renames may run.
12. **Follow-up checks:** Optional later-version world migration only; no baseline mapping.
13. **RustChunk implementation mapping:** Java 1.20.1 DataFixer registration and golden NBT fixtures proving later keys are excluded.
14. **Evidence required before adoption:** Compare the mapped implementation (Java 1.20.1 DataFixer registration and golden NBT fixtures proving later keys are excluded.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Optional later-version world migration only; no baseline mapping.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0852 — `crates/horizon-world/src/datafix/fixes_c.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c5f04d09b5636bc951ce9a9231cc462d9e93f93d`
3. **Size:** 34,546 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Registers newer world and entity migration steps for later Minecraft DataVersions.
6. **Dependencies / cross-references:** Dynamic NBT transformations, registry names, dimension/world metadata and versioned DataFixer schema definitions.
7. **Implementation / logic:** Provides additional version-keyed migrations for changes in later world data, registries and saved entity/block data.
8. **Findings:** These migrations postdate the approved target and can alter data contracts not present in 1.20.1.
9. **RustChunk relevance:** Do not include in the 1.20.1 migration chain; use only if the target version is deliberately advanced.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** DataFixer, 1.21+, Later-world-schema; **Reason:** These migrations postdate the approved target and can alter data contracts not present in 1.20.1.
11. **Target-version implications:** Audit every key and data-version threshold; prove 1.20.1 output is not transformed by later fixes.
12. **Follow-up checks:** No baseline mapping; later-world migration table.
13. **RustChunk implementation mapping:** Target DataFixer key inventory and tests clamping migration at DataVersion 1.20.1.
14. **Evidence required before adoption:** Compare the mapped implementation (Target DataFixer key inventory and tests clamping migration at DataVersion 1.20.1.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline mapping; later-world migration table.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0853 — `crates/horizon-world/src/datafix/fixes_cliffs.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `81b7a218406a6e690c29425be003f4ddba5a8ef2`
3. **Size:** 57,639 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Contains Caves & Cliffs era migration steps for older chunk, biome, height and world-generation data.
6. **Dependencies / cross-references:** Chunk NBT, biome/height fields, old worldgen settings, DataFixer dynamic helpers and versioned schemas.
7. **Implementation / logic:** Transforms legacy world/chunk representations through 1.17/1.18-era format changes using version gates and nested NBT rewrites.
8. **Findings:** Relevant only when opening worlds whose DataVersion predates those releases; modern 1.20.1 saves should already include these migrations.
9. **RustChunk relevance:** Keep as optional legacy-save support; execute only missing earlier steps and cap the target at 1.20.1.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Historical-migration, Caves-and-Cliffs, DataVersion-gates; **Reason:** Relevant only when opening worlds whose DataVersion predates those releases; modern 1.20.1 saves should already include these migrations.
11. **Target-version implications:** Use representative 1.16/1.17 saves; compare biome/height/chunk outputs and skip already-upgraded worlds.
12. **Follow-up checks:** Optional DataFixer chain for old world saves; not fresh-world path.
13. **RustChunk implementation mapping:** Java 1.17/1.18 reference saves and exact target DataVersion cutoff tests.
14. **Evidence required before adoption:** Compare the mapped implementation (Java 1.17/1.18 reference saves and exact target DataVersion cutoff tests.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Optional DataFixer chain for old world saves; not fresh-world path.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0854 — `crates/horizon-world/src/datafix/fixes_flat.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `815cd2f634ceab5bd5d97a50bc45950442a934bf`
3. **Size:** 42,583 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Registers flattening-era fixes replacing numeric block/item representations with named registry identifiers and properties.
6. **Dependencies / cross-references:** Old block IDs/data values, chunk palettes, block states, item stacks, entity/block-entity NBT and flattening lookup tables.
7. **Implementation / logic:** Maps pre-flattening block states and associated saved data to the flattened namespace/property model through versioned DataFix functions.
8. **Findings:** Required only for importing sufficiently old worlds; modern 1.20.1 chunks already use flattened states.
9. **RustChunk relevance:** Retain only in an explicitly supported legacy-world importer; not in normal chunk reads.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Historical-migration, 1.12.2-to-1.13.2, Block-flattening; **Reason:** Required only for importing sufficiently old worlds; modern 1.20.1 chunks already use flattened states.
11. **Target-version implications:** Compare full block/item ID tables, palette conversion, metadata variants, unknown IDs and DataVersion gates using original Java saves.
12. **Follow-up checks:** Optional legacy chunk/item conversion before the 1.13 flattened format.
13. **RustChunk implementation mapping:** Golden 1.12.2 world/chunk samples and Java DataFixer output parity.
14. **Evidence required before adoption:** Compare the mapped implementation (Golden 1.12.2 world/chunk samples and Java DataFixer output parity.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Optional legacy chunk/item conversion before the 1.13 flattened format.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0855 — `crates/horizon-world/src/datafix/fixes_legacy.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5b0a0bcd9ff02bba2e67ed8bbfcac827d9524d42`
3. **Size:** 28,213 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Registers earliest migration steps for 1.8-era through 1.12 world/entity/item structures.
6. **Dependencies / cross-references:** Legacy entity identifiers, UUID/owner fields, item/equipment data, spawner and block-entity NBT, schema/type references.
7. **Implementation / logic:** Rewrites older named fields, entity/item layouts and legacy identifiers into the schema expected by subsequent DataFix stages.
8. **Findings:** Needed only for very old worlds; these transformations must not run against ordinary 1.20.1 saves.
9. **RustChunk relevance:** Keep behind an explicit legacy-save import path and DataVersion gate; exclude from fresh world creation and standard load.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Historical-migration, 1.8-to-1.12, Legacy-entity-data; **Reason:** Needed only for very old worlds; these transformations must not run against ordinary 1.20.1 saves.
11. **Target-version implications:** Use 1.8–1.12 fixtures; test chained upgrades, unknown entity preservation and no double-application.
12. **Follow-up checks:** Optional earliest historical DataFixer stages.
13. **RustChunk implementation mapping:** Golden old-save corpus and Java reference outputs through each version boundary.
14. **Evidence required before adoption:** Compare the mapped implementation (Golden old-save corpus and Java reference outputs through each version boundary.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Optional earliest historical DataFixer stages.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0856 — `crates/horizon-world/src/datafix/fixes_mid.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a398049621ad79fa799128fe443c99f55add6ce0`
3. **Size:** 62,399 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Registers DataFix transformations associated with Minecraft 1.15 and 1.16 changes.
6. **Dependencies / cross-references:** Entity/block-entity NBT, POI, world-generation fields, chunk data, UUIDs, schema/type graph and dynamic fix helpers.
7. **Implementation / logic:** Adds version-keyed transformations for 1.15/1.16 world/entity structure migrations and registry/data normalization.
8. **Findings:** Relevant only when upgrading worlds from older DataVersions; must not rewrite a 1.20.1 save on load.
9. **RustChunk relevance:** Retain as historical migration support only when pre-1.16 worlds are supported; enforce target ceiling 1.20.1.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Historical-migration, 1.15/1.16, World-and-entity-fixes; **Reason:** Relevant only when upgrading worlds from older DataVersions; must not rewrite a 1.20.1 save on load.
11. **Target-version implications:** Verify registration keys, exact DataVersion transitions, region/chunk traversal, entity UUID conversion and idempotence.
12. **Follow-up checks:** Optional DataFixer stages for pre-1.16 world import.
13. **RustChunk implementation mapping:** Java 1.15/1.16 before/after worlds and precise version-gate tests.
14. **Evidence required before adoption:** Compare the mapped implementation (Java 1.15/1.16 before/after worlds and precise version-gate tests.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Optional DataFixer stages for pre-1.16 world import.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0857 — `crates/horizon-world/src/datafix/fixes_old.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f69e6bb9fb9191884a26cffc716075eafa791616`
3. **Size:** 24,308 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Registers an older segment of the DataFixer chain between legacy schemas and modern world data.
6. **Dependencies / cross-references:** Typed schemas, dynamic NBT helpers, entity/item/block-entity conversions and DataVersion-keyed fix registrations.
7. **Implementation / logic:** Applies registered transformations to legacy entity and saved-data layouts so subsequent migration stages consume normalized structures.
8. **Findings:** The migration architecture is reusable, but individual keys must be selected by source and target DataVersion; current Starling registration cannot be copied blindly.
9. **RustChunk relevance:** Keep as an optional migration-chain segment and include only steps required to advance a source save to the 1.20.1 schema.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Historical-migration, Versioned-fixes, Legacy-save-chain; **Reason:** The migration architecture is reusable, but individual keys must be selected by source and target DataVersion; current Starling registration cannot be copied blindly.
11. **Target-version implications:** Audit each key range; test saves immediately before and after each key and omit every step newer than 1.20.1.
12. **Follow-up checks:** Optional historical world-save DataFixer segment.
13. **RustChunk implementation mapping:** Java DataFixer registry and pre/post fixtures proving every included key is target-compatible.
14. **Evidence required before adoption:** Compare the mapped implementation (Java DataFixer registry and pre/post fixtures proving every included key is target-compatible.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Optional historical world-save DataFixer segment.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0858 — `crates/horizon-world/src/datafix/items.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `91490c03b9da895bec2b9d51815e65fcaef250e9`
3. **Size:** 46,587 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Provides item-stack migration helpers, including conversions between legacy item NBT and newer component-oriented item representations.
6. **Dependencies / cross-references:** Item registry, item-stack schema, component maps, legacy tag fields, potion/enchantment/name/profile data and DataFixer walkers.
7. **Implementation / logic:** Handles item naming, components, potion/effect payloads and legacy item-tag transforms across multiple DataVersion boundaries.
8. **Findings:** Many helpers are tied to the 1.20.5+ component format; they must not run in a 1.20.1 Vanilla target.
9. **RustChunk relevance:** Use only portions whose keys and destination schema are at or before 1.20.1; exclude componentization and post-target conversions.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Item-migration, Data-components, Legacy-item-tags; **Reason:** Many helpers are tied to the 1.20.5+ component format; they must not run in a 1.20.1 Vanilla target.
11. **Target-version implications:** Check ItemStack NBT, enchantment/potion/name fields at the 1.20.1 boundary; prove no component map is created.
12. **Follow-up checks:** Optional target-version item DataFix helpers after key filtering.
13. **RustChunk implementation mapping:** Java 1.20.1 item-save fixtures and explicit DataVersion tests for every retained fix.
14. **Evidence required before adoption:** Compare the mapped implementation (Java 1.20.1 item-save fixtures and explicit DataVersion tests for every retained fix.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Optional target-version item DataFix helpers after key filtering.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0859 — `crates/horizon-world/src/datafix/json.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `7586a24474c13146eeae0c44804a93e6756604d2`
3. **Size:** 21,751 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Converts between JSON and NBT while preserving Java/Gson-like numeric, string and text-component semantics.
6. **Dependencies / cross-references:** NBT Tag values, JSON parser/stringifier, Java UTF-16 strings, number conversions and text component serialization.
7. **Implementation / logic:** Implements strict/lenient JSON parsing and conversion helpers, including Java string and numeric edge cases used by data migration.
8. **Findings:** These semantics may be reused beyond DataFixer, but exact JSON/NBT conversion and text-component behaviour must match Java 1.20.1.
9. **RustChunk relevance:** Consider as a reusable compatibility module after isolating it from later schema assumptions.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Java-compatibility, JSON-NBT, Text-components; **Reason:** These semantics may be reused beyond DataFixer, but exact JSON/NBT conversion and text-component behaviour must match Java 1.20.1.
11. **Target-version implications:** Compare JSON number forms, UTF-16/surrogate handling, malformed text components, SNBT/JSON distinctions and Java parser edge cases.
12. **Follow-up checks:** Target NBT/JSON and chat text-component compatibility helpers.
13. **RustChunk implementation mapping:** Java 1.20.1 JSON/NBT differential fixtures including malformed input and numeric boundaries.
14. **Evidence required before adoption:** Compare the mapped implementation (Java 1.20.1 JSON/NBT differential fixtures including malformed input and numeric boundaries.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Target NBT/JSON and chat text-component compatibility helpers.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0860 — `crates/horizon-world/src/datafix/mod.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f70dbcc93455df52de22413f611eb1bcc04b36b0`
3. **Size:** 15,380 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Provides the DataFixer driver: schema lookup, fix registration, migration ordering and application from source DataVersion to configured target.
6. **Dependencies / cross-references:** Schema graph, version/type keys, typed and dynamic fix functions, NBT roots and current/oldest supported DataVersion constants.
7. **Implementation / logic:** Selects source/target schemas, orders fixes by version key, applies transformations to typed structures and writes using the destination schema.
8. **Findings:** The architecture is reusable but the pinned code targets Starling 26.3 and a broader schema horizon than Minecraft 1.20.1.
9. **RustChunk relevance:** Rebuild around a fixed 1.20.1 target DataVersion and only schemas/fixes up to that release.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** DataFixer-core, Schema-graph, Version-ceiling; **Reason:** The architecture is reusable but the pinned code targets Starling 26.3 and a broader schema horizon than Minecraft 1.20.1.
11. **Target-version implications:** Verify source/target selection, equal-version no-op, malformed tags, fix ordering, missing schema fallback and no future-version stamping.
12. **Follow-up checks:** Target 1.20.1 DataFixer execution core.
13. **RustChunk implementation mapping:** Java 1.20.1 before/after fixtures spanning every supported DataVersion; assert exact output version.
14. **Evidence required before adoption:** Compare the mapped implementation (Java 1.20.1 before/after fixtures spanning every supported DataVersion; assert exact output version.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Target 1.20.1 DataFixer execution core.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0861 — `crates/horizon-world/src/datafix/progress.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `de254d8c3e43cbc9cba7c5824362ecd516744118`
3. **Size:** 9,344 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Tracks progress and completion state for long-running data migrations and world-upgrade tasks.
6. **Dependencies / cross-references:** World upgrader workers, file/chunk counters, cancellation state, synchronization primitives and progress reporting.
7. **Implementation / logic:** Aggregates region/file completion and exposes snapshots for progress display, cancellation and status reporting.
8. **Findings:** Not part of game simulation or first-playable path; current worker/UI contract is Starling-specific.
9. **RustChunk relevance:** Do not port into initial Vanilla runtime; reconsider only when a user-facing legacy world-upgrade tool is implemented.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Progress-reporting, Background-upgrade, UI-support; **Reason:** Not part of game simulation or first-playable path; current worker/UI contract is Starling-specific.
11. **Target-version implications:** If approved, check cancellation races, monotonic counters and thread safety.
12. **Follow-up checks:** No baseline runtime mapping; optional migration-progress UI.
13. **RustChunk implementation mapping:** Concurrency/cancellation tests for a separately approved upgrader; no tests run here.
14. **Evidence required before adoption:** Compare the mapped implementation (Concurrency/cancellation tests for a separately approved upgrader; no tests run here.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline runtime mapping; optional migration-progress UI.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0862 — `crates/horizon-world/src/datafix/schema.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `53d58f181183277ddd75ca6566665515628b1425`
3. **Size:** 37,567 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Defines typed schema structures and entity/block-entity/item type references used by the DataFixer.
6. **Dependencies / cross-references:** DataFixer core, type templates, entity/block-entity/item IDs, schema inheritance and dynamic NBT.
7. **Implementation / logic:** Builds schema versions and typed references controlling which nested fields a fix can access and how output is shaped.
8. **Findings:** Current Starling 26.3 definitions cannot be used directly as the 1.20.1 target schema.
9. **RustChunk relevance:** Retain the schema-building pattern, but reconstruct the source/target schema graph capped at 1.20.1.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** DataFixer-schema, Entity-types, Version-specific; **Reason:** Current Starling 26.3 definitions cannot be used directly as the 1.20.1 target schema.
11. **Target-version implications:** Compare entity, block entity, item and saved-data types against Java 1.20.1; check schema inheritance and renamed IDs.
12. **Follow-up checks:** Target DataFixer schema registry and typed NBT access.
13. **RustChunk implementation mapping:** Java 1.20.1 schema graph export plus representative typed migration fixtures.
14. **Evidence required before adoption:** Compare the mapped implementation (Java 1.20.1 schema graph export plus representative typed migration fixtures.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Target DataFixer schema registry and typed NBT access.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0863 — `crates/horizon-world/src/datafix/schema_flat.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `37043fc9931d2231efaddb8d9763319397372874`
3. **Size:** 20,101 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Defines legacy/flattened schema mappings used when the DataFixer crosses older block/item representations.
6. **Dependencies / cross-references:** Schema graph, old block-state IDs/names, legacy item/entity type templates and flattening migrations.
7. **Implementation / logic:** Provides schema templates and identifier/type mapping for older saved-data formats so later stages operate on typed structures.
8. **Findings:** Useful only when supporting saves from before flattened registries; not required for fresh 1.20.1 worlds.
9. **RustChunk relevance:** Keep in legacy migration if old-world import is required; omit from first-playable path.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Legacy-schema, Flattened-state, Pre-1.14; **Reason:** Useful only when supporting saves from before flattened registries; not required for fresh 1.20.1 worlds.
11. **Target-version implications:** Check legacy state-name/property mappings, template inheritance and interaction with the 1.12/1.13 flattening cutoff.
12. **Follow-up checks:** Optional legacy DataFixer schema templates.
13. **RustChunk implementation mapping:** Java old-save schema fixtures and exact flattening migration outputs.
14. **Evidence required before adoption:** Compare the mapped implementation (Java old-save schema fixtures and exact flattening migration outputs.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Optional legacy DataFixer schema templates.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0864 — `crates/horizon-world/src/datafix/single.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `de4feee3ba746d8602e9667279b4b79ebbaa4608`
3. **Size:** 8,189 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Provides a path for applying DataFixer transformations to individual typed NBT values rather than full worlds.
6. **Dependencies / cross-references:** DataFixer schema lookup, type identifiers, dynamic operations, NBT Tag values and fix functions.
7. **Implementation / logic:** Wraps a selected typed value in migration context, applies version-keyed transformations and extracts the result.
8. **Findings:** Generic migration utility, but correctness depends on selected 1.20.1 schema and version ceiling.
9. **RustChunk relevance:** Reuse only if a 1.20.1 migration tool needs item/entity/block-entity single-value upgrades.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** DataFixer-utility, Single-tag, Schema-application; **Reason:** Generic migration utility, but correctness depends on selected 1.20.1 schema and version ceiling.
11. **Target-version implications:** Check missing type IDs, null/invalid values, schema versions and equivalence with Java single-value update.
12. **Follow-up checks:** Optional utility for target-version item/entity NBT migration.
13. **RustChunk implementation mapping:** Java single-tag DataFixer fixtures for each supported type and version boundary.
14. **Evidence required before adoption:** Compare the mapped implementation (Java single-tag DataFixer fixtures for each supported type and version boundary.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Optional utility for target-version item/entity NBT migration.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0865 — `crates/horizon-world/src/datafix/tables.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `6647c57335912a0a10538481445f680b5ac99932`
3. **Size:** 9,639 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Provides exported mapping tables consumed by older chunk/block-state migration routines.
6. **Dependencies / cross-references:** Prepared game-jar resources, legacy block states, item/biome/registry names and DataFixer lookup tables.
7. **Implementation / logic:** Loads fixed prepared table data for historical conversions rather than deriving mappings from the live target registry.
8. **Findings:** Historical exported tables do not contribute to fresh 1.20.1 world simulation; required mappings apply only to old-save migration.
9. **RustChunk relevance:** Exclude from first-playable baseline; include only if a legacy importer needs the exact historical tables.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Exported-legacy-tables, Prepared-data, Version-specific; **Reason:** Historical exported tables do not contribute to fresh 1.20.1 world simulation; required mappings apply only to old-save migration.
11. **Target-version implications:** Validate table provenance, ordering, duplicates, unknown IDs and resource version if legacy import is enabled.
12. **Follow-up checks:** No baseline mapping; optional old-world mapping assets.
13. **RustChunk implementation mapping:** Version-pinned original Java tables and golden conversions for supported legacy save versions.
14. **Evidence required before adoption:** Compare the mapped implementation (Version-pinned original Java tables and golden conversions for supported legacy save versions.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline mapping; optional old-world mapping assets.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0866 — `crates/horizon-world/src/datafix/tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `bcbf383b6177d1e8ebc499fafacb118d4d146d3f`
3. **Size:** 14,451 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Contains source-level tests for DataFixer helper functions and migration behaviour.
6. **Dependencies / cross-references:** DataFixer modules, NBT structures, JSON values and fixture assertions.
7. **Implementation / logic:** Exercises transformation helpers and migration cases as tests; not part of game runtime.
8. **Findings:** Tests were inspected but not executed; expectations belong to current Starling schema.
9. **RustChunk relevance:** Do not include in runtime; write new target-specific 1.20.1 tests when migration is implemented.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, DataFixer; **Reason:** Tests were inspected but not executed; expectations belong to current Starling schema.
11. **Target-version implications:** Separate stable Java semantics from later-schema expectations and rebuild fixtures under 1.20.1.
12. **Follow-up checks:** No baseline runtime mapping; optional test patterns only.
13. **RustChunk implementation mapping:** Executable Java 1.20.1 DataFixer tests; none were run during this static audit.
14. **Evidence required before adoption:** Compare the mapped implementation (Executable Java 1.20.1 DataFixer tests; none were run during this static audit.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline runtime mapping; optional test patterns only.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0867 — `crates/horizon-world/src/datafix/text.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0caca6d83306bd973f41d41b783038a713e0e93f`
3. **Size:** 8,056 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Provides transformations for saved text components and their JSON/NBT representation during data migration.
6. **Dependencies / cross-references:** JSON text components, NBT strings/compounds, sign/book/entity fields and dynamic data fixes.
7. **Implementation / logic:** Normalizes or rewrites stored text component payloads using JSON compatibility helpers and field-specific migration callbacks.
8. **Findings:** Text component migration remains relevant to old saves, but fields and transformation keys depend on target 1.20.1.
9. **RustChunk relevance:** Reuse only transformations required before or at 1.20.1; preserve exact component JSON and legacy sign/book behaviour.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Text-component, NBT-JSON, DataFixer; **Reason:** Text component migration remains relevant to old saves, but fields and transformation keys depend on target 1.20.1.
11. **Target-version implications:** Compare sign/book/custom-name fields, filtered text, malformed JSON and JSON/NBT round-trips with Java 1.20.1.
12. **Follow-up checks:** Target saved text components in signs, books, names and related NBT.
13. **RustChunk implementation mapping:** Golden sign/book/entity NBT fixtures from supported pre-1.20.1 worlds and Java text conversion.
14. **Evidence required before adoption:** Compare the mapped implementation (Golden sign/book/entity NBT fixtures from supported pre-1.20.1 worlds and Java text conversion.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Target saved text components in signs, books, names and related NBT.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0868 — `crates/horizon-world/src/datafix/world_upgrader.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `facd2b5869ee14bc0f86dc66906d94278c13df82`
3. **Size:** 23,726 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Coordinates a full-world DataFixer upgrade over region files and saved world data, including workers, progress, cancellation and staged output.
6. **Dependencies / cross-references:** DataFixer core, RegionFile reader/writer, file migration helpers, worker pool, temporary folders and level DataVersion.
7. **Implementation / logic:** Scans world folders, processes eligible files/regions, stages migrated outputs, propagates cancellation/errors and promotes completed files only after successful work.
8. **Findings:** Migration safety/staging are useful, but current implementation targets Starling 26.3 and cannot stamp schemas newer than 1.20.1.
9. **RustChunk relevance:** Reuse transaction/cancellation architecture only with a 1.20.1-capped DataFixer and validated region I/O.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** World-upgrade, Region-files, Cancellation, Transactional-safety; **Reason:** Migration safety/staging are useful, but current implementation targets Starling 26.3 and cannot stamp schemas newer than 1.20.1.
11. **Target-version implications:** Inject failures/cancellation at every stage; verify untouched originals, atomic replacement, corruption refusal, progress and DataVersion stamping.
12. **Follow-up checks:** Optional legacy-world upgrade utility; not required for fresh world generation.
13. **RustChunk implementation mapping:** Fault-injection filesystem suite, Java 1.20.1 before/after worlds and proof failed upgrades never stamp success.
14. **Evidence required before adoption:** Compare the mapped implementation (Fault-injection filesystem suite, Java 1.20.1 before/after worlds and proof failed upgrades never stamp success.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Optional legacy-world upgrade utility; not required for fresh world generation.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0869 — `crates/horizon-world/src/datafix/world_upgrader_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d370f360001598f6d41a43b0a76f9d61245d55aa`
3. **Size:** 17,342 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Tests region processing, cancellation, progress and multi-worker results of the world upgrader.
6. **Dependencies / cross-references:** WorldUpgrader, temporary world fixtures, region files, thread pool and progress counters.
7. **Implementation / logic:** Exercises upgrade success/failure, worker parity, cancellation and file-staging behaviour.
8. **Findings:** Test-only; fixtures/target schema are newer Starling. Source was read but no test was executed.
9. **RustChunk relevance:** Keep out of runtime; use as a pattern for 1.20.1 target tests after migration is approved.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, World-upgrader, Concurrency; **Reason:** Test-only; fixtures/target schema are newer Starling. Source was read but no test was executed.
11. **Target-version implications:** Rebuild with target region files and deterministic failure injection if world upgrade is included.
12. **Follow-up checks:** No baseline mapping; optional tests for old-world migration.
13. **RustChunk implementation mapping:** Runnable 1.20.1 world-upgrade tests; none executed in this static audit.
14. **Evidence required before adoption:** Compare the mapped implementation (Runnable 1.20.1 world-upgrade tests; none executed in this static audit.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline mapping; optional tests for old-world migration.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0870 — `crates/horizon-world/src/dimension_type.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `fe76506a881425161f981b9c664036cd6fc4a2be`
3. **Size:** 30,007 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Represents dimension type definitions and their world properties, including height, coordinate scale, skylight and environment settings.
6. **Dependencies / cross-references:** Dimension type JSON/registry, world effects, beds/respawn anchors, portal rules, environment attributes and biome/world queries.
7. **Implementation / logic:** Parses registered dimension definitions and exposes properties consumed by world, portal, spawn and environment systems.
8. **Findings:** Core dimension fields are Vanilla concepts, but the pinned implementation includes later environment attributes and rules absent in 1.20.1.
9. **RustChunk relevance:** Rebuild dimension type set and exact fields from 1.20.1; keep environment attribute extensions out of baseline.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Dimension-registry, Version-specific, Environment-attributes; **Reason:** Core dimension fields are Vanilla concepts, but the pinned implementation includes later environment attributes and rules absent in 1.20.1.
11. **Target-version implications:** Compare overworld/nether/end defaults, minY/height, coordinate scale, skylight, ceiling, beds, respawn anchor and portal behaviour.
12. **Follow-up checks:** Target DimensionType registry, Level dimension effects and portal/respawn logic.
13. **RustChunk implementation mapping:** Complete 1.20.1 dimension registry fixtures and Java source comparisons.
14. **Evidence required before adoption:** Compare the mapped implementation (Complete 1.20.1 dimension registry fixtures and Java source comparisons.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Target DimensionType registry, Level dimension effects and portal/respawn logic.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0871 — `crates/horizon-world/src/dynamic_support.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `3c37b0db77bee8b9c4c777faf8a6fcb6ec598474`
3. **Size:** 10,088 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Computes contextual support and shape changes for blocks whose geometry depends on neighbours, block entities or world state.
6. **Dependencies / cross-references:** Block states/tags, collision/outline shapes, block entities, neighbours and support predicates.
7. **Implementation / logic:** Uses dynamic callbacks for context-sensitive block shapes rather than trusting static precomputed support values.
8. **Findings:** Some cases are core Vanilla, but later block families such as sulfur spike must be excluded from a 1.20.1 port.
9. **RustChunk relevance:** Retain target-present rules only; keep callback boundaries for dynamic support and shape recomputation.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Voxel-shape, Dynamic-support, Later-block-filter; **Reason:** Some cases are core Vanilla, but later block families such as sulfur spike must be excluded from a 1.20.1 port.
11. **Target-version implications:** Compare each rule/support face to 1.20.1; test neighbour updates, block-entity state, cached/static fallback and invalidation.
12. **Follow-up checks:** BlockState dynamic support/shape evaluation for placement and survival.
13. **RustChunk implementation mapping:** Target block registry/tag matrix and context-specific shape/support fixtures.
14. **Evidence required before adoption:** Compare the mapped implementation (Target block registry/tag matrix and context-specific shape/support fixtures.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: BlockState dynamic support/shape evaluation for placement and survival.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0872 — `crates/horizon-world/src/edge_backoff.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4303b2d7436977993c53c24b884f060a45d633ee`
3. **Size:** 3,609 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Implements horizontal movement reduction to prevent eligible entities walking off unsupported edges.
6. **Dependencies / cross-references:** Entity pose/flags, mover type, collision/support probes and block/world lookup.
7. **Implementation / logic:** Reduces X/Z movement in small increments while destination footprint lacks support, preserving movement and collision query order.
8. **Findings:** Core Vanilla sneaking/edge-backoff behaviour; exact query order and decrement sizes affect movement parity.
9. **RustChunk relevance:** Port to target Entity movement after matching 1.20.1 mover/pose and support rules.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Entity-movement, Sneaking-edge, Collision-order; **Reason:** Core Vanilla sneaking/edge-backoff behaviour; exact query order and decrement sizes affect movement parity.
11. **Target-version implications:** Compare per-axis backoff, step decrement, corner cases, special mover exclusions and support detection around chunk/world edges.
12. **Follow-up checks:** Entity movement edge-backoff/sneaking restriction.
13. **RustChunk implementation mapping:** Deterministic movement vectors and support-query traces against Minecraft 1.20.1.
14. **Evidence required before adoption:** Compare the mapped implementation (Deterministic movement vectors and support-query traces against Minecraft 1.20.1.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Entity movement edge-backoff/sneaking restriction.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0873 — `crates/horizon-world/src/effect_attribute_modifiers.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `53aaac1629f0a72ddda2734b4fdb020480728162`
3. **Size:** 4,740 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Applies and removes the attribute modifiers contributed by active status effects.
6. **Dependencies / cross-references:** Effect registry, attribute keys/instances, modifier identifiers, entity attributes and effect amplifier/duration.
7. **Implementation / logic:** Traverses effect-provided modifier definitions and adds/removes corresponding attribute modifiers as effects are added, updated or removed.
8. **Findings:** Status-effect attribute modifiers are core Vanilla; key IDs, operation order and replacement semantics must match 1.20.1.
9. **RustChunk relevance:** Use as a reference for LivingEntity effect modifier application; reconstruct target effect registry and exact modifiers.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Status-effects, Attribute-modifiers, Iteration-order; **Reason:** Status-effect attribute modifiers are core Vanilla; key IDs, operation order and replacement semantics must match 1.20.1.
11. **Target-version implications:** Compare modifier ID/UUID, amplifier scaling, add/remove replacement, permanent/transient distinction and iteration order.
12. **Follow-up checks:** MobEffect attribute modifiers and LivingEntity attribute instance updates.
13. **RustChunk implementation mapping:** 1.20.1 effect registry fixtures, known attribute sums and add/remove lifecycle traces.
14. **Evidence required before adoption:** Compare the mapped implementation (1.20.1 effect registry fixtures, known attribute sums and add/remove lifecycle traces.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: MobEffect attribute modifiers and LivingEntity attribute instance updates.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0874 — `crates/horizon-world/src/effect_notifications.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `7b4559d97200df9d971d1eb2fea316ce0bf2cd1c`
3. **Size:** 8,818 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Coordinates status-effect lifecycle notifications to entities and clients when effects are added, updated or removed.
6. **Dependencies / cross-references:** Effect instances, living entity state, passengers, attribute modifiers, entity events and synchronization packets.
7. **Implementation / logic:** Separates effect lifecycle transitions from outgoing notifications and sends state/event updates in a defined order.
8. **Findings:** Client-visible packet/event order is observable and must match 1.20.1; later Starling hooks are not automatically target-compatible.
9. **RustChunk relevance:** Rebuild the 1.20.1 effect update/removal notification path, preserving server-only and passenger-specific behaviour.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Status-effects, Entity-events, Packet-order; **Reason:** Client-visible packet/event order is observable and must match 1.20.1; later Starling hooks are not automatically target-compatible.
11. **Target-version implications:** Compare add/update/remove/hidden transitions, attribute refresh, event IDs and packet ordering.
12. **Follow-up checks:** LivingEntity effect change callbacks and ClientboundUpdateMobEffect/RemoveMobEffect packets.
13. **RustChunk implementation mapping:** Packet/reference traces and entity state tests against 1.20.1.
14. **Evidence required before adoption:** Compare the mapped implementation (Packet/reference traces and entity state tests against 1.20.1.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: LivingEntity effect change callbacks and ClientboundUpdateMobEffect/RemoveMobEffect packets.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0875 — `crates/horizon-world/src/effect_particles.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a6c39689d698346cf0dcbef93ca39d9219c66a2d`
3. **Size:** 4,560 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Resolves and emits status-effect-related particles through registered particle definitions.
6. **Dependencies / cross-references:** Particle registry, effect visibility flags, random source, entity position and client particle sink.
7. **Implementation / logic:** Looks up particle definitions by registry identity and emits particles with configured distribution and visibility flags.
8. **Findings:** Particle IDs and available types are version-specific; pinned export is Starling 26.3 and may contain post-1.20.1 particles.
9. **RustChunk relevance:** Reuse emitter pattern only with exact 1.20.1 particle registry and client hooks.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Particles, Registry-IDs, Version-specific; **Reason:** Particle IDs and available types are version-specific; pinned export is Starling 26.3 and may contain post-1.20.1 particles.
11. **Target-version implications:** Compare target particle IDs/types, spawn offsets, RNG draw count, visibility flags and client-side execution.
12. **Follow-up checks:** Client status-effect ambient/visible particle spawning.
13. **RustChunk implementation mapping:** Target 1.20.1 particle registry and seeded particle-emission traces.
14. **Evidence required before adoption:** Compare the mapped implementation (Target 1.20.1 particle registry and seeded particle-emission traces.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Client status-effect ambient/visible particle spawning.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0876 — `crates/horizon-world/src/effect_sync.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `6b56efa028b6ea706c502722010927039647ffbd`
3. **Size:** 6,748 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Synchronizes active status-effect flags and visual state, including invisibility/glowing-related client-visible behaviour.
6. **Dependencies / cross-references:** Effect instances, living entity flags, particle visibility, entity metadata and clientbound effect packets.
7. **Implementation / logic:** Derives synchronized flags from active effects and emits state updates when effect membership or visibility changes.
8. **Findings:** The effect lifecycle is Vanilla, but metadata flags and packet/update ordering must match the 1.20.1 protocol and entity data contract.
9. **RustChunk relevance:** Rebuild effect-derived flags and synchronization on the 1.20.1 metadata/packet model.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Status-effects, Client-sync, Version-specific; **Reason:** The effect lifecycle is Vanilla, but metadata flags and packet/update ordering must match the 1.20.1 protocol and entity data contract.
11. **Target-version implications:** Compare hidden/visible transitions, invisibility, glowing, update/remove order, metadata dirty state and client packet sequence.
12. **Follow-up checks:** LivingEntity effect-derived metadata and ClientboundUpdateMobEffect/RemoveMobEffect synchronization.
13. **RustChunk implementation mapping:** 1.20.1 Java source and packet capture for effect add/update/remove and metadata transitions.
14. **Evidence required before adoption:** Compare the mapped implementation (1.20.1 Java source and packet capture for effect add/update/remove and metadata transitions.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: LivingEntity effect-derived metadata and ClientboundUpdateMobEffect/RemoveMobEffect synchronization.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0877 — `crates/horizon-world/src/entity_collision.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8ef42b648946f81a2f12d086a2fb38b09786560f`
3. **Size:** 2,694 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Evaluates entity/entity collision candidates and the predicate that decides whether an entity pair can physically interact.
6. **Dependencies / cross-references:** Entity dimensions, collision flags, spectator/passenger/root-vehicle relationships and world entity query hooks.
7. **Implementation / logic:** Filters candidate entities by removal, identity, riding hierarchy and collision eligibility before invoking collision response.
8. **Findings:** Collision eligibility and root-vehicle exclusions are core Vanilla rules, but candidate and callback ordering must match 1.20.1.
9. **RustChunk relevance:** Port the predicate and candidate flow into the 1.20.1 entity collision path.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Entity-collision, Query-order, Version-specific; **Reason:** Collision eligibility and root-vehicle exclusions are core Vanilla rules, but candidate and callback ordering must match 1.20.1.
11. **Target-version implications:** Test self/root/passenger pairs, spectators, removed entities, pushable flags, query order and client/server differences.
12. **Follow-up checks:** Entity collision checks and Entity.pushEntities behavior.
13. **RustChunk implementation mapping:** Deterministic entity-pair matrix and query trace against 1.20.1.
14. **Evidence required before adoption:** Compare the mapped implementation (Deterministic entity-pair matrix and query trace against 1.20.1.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Entity collision checks and Entity.pushEntities behavior.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0878 — `crates/horizon-world/src/entity_fluid.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a4c64e357070dcf09f8aa52abf8f91da38444932`
3. **Size:** 16,671 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Tracks entity immersion in registered fluids and accumulates the current vector/height information used by movement and environmental effects.
6. **Dependencies / cross-references:** Fluid registry/state, entity AABB and eye position, block sections, chunk availability, fluid heights and current vector hooks.
7. **Implementation / logic:** Scans intersecting sections/cells, determines fluid contact and eye immersion, and combines directional current contributions under bounded query rules.
8. **Findings:** Immersion and current behaviour are core; scan order, unloaded chunk handling, fluid tags and current math must match target 1.20.1.
9. **RustChunk relevance:** Adapt the scanner to the target fluid registry and entity/chunk APIs without carrying later mod-fluid semantics into Vanilla.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Fluid-immersion, Chunk-scan, Query-budget; **Reason:** Immersion and current behaviour are core; scan order, unloaded chunk handling, fluid tags and current math must match target 1.20.1.
11. **Target-version implications:** Compare AABB bounds, section order, eye-fluid threshold, source/flowing fluid handling, chunk-unavailable rules, current normalization and budget exhaustion.
12. **Follow-up checks:** Entity.updateFluidHeightAndDoFluidPushing and eye-in-fluid checks.
13. **RustChunk implementation mapping:** Seeded world/section fixtures at chunk and fluid-surface boundaries compared with Java 1.20.1.
14. **Evidence required before adoption:** Compare the mapped implementation (Seeded world/section fixtures at chunk and fluid-surface boundaries compared with Java 1.20.1.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Entity.updateFluidHeightAndDoFluidPushing and eye-in-fluid checks.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0879 — `crates/horizon-world/src/entity_fluid_tick.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `22e6fd4d26ce3c67acab376b993aa8104b43f6fb`
3. **Size:** 2,383 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Handles entity transitions into water and the per-tick effects associated with fluid contact.
6. **Dependencies / cross-references:** Entity previous/current fluid flags, fall distance, velocity, splash sounds/particles and world callbacks.
7. **Implementation / logic:** Detects entry transitions, resets/updates fall state and dispatches splash/current-related callbacks in a specific order.
8. **Findings:** Water-entry and fall-reset rules are Vanilla behaviour; exact callback and particle/sound order is version-sensitive.
9. **RustChunk relevance:** Port to target Entity tick after matching 1.20.1 fluid and event hooks.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Fluid-entry, Tick-order, Random-events; **Reason:** Water-entry and fall-reset rules are Vanilla behaviour; exact callback and particle/sound order is version-sensitive.
11. **Target-version implications:** Compare first-entry vs continued immersion, fall reset, splash conditions, random consumption and server/client event order.
12. **Follow-up checks:** Entity water-state transition and splash event dispatch.
13. **RustChunk implementation mapping:** Deterministic water-entry scenarios and callback/RNG traces against 1.20.1.
14. **Evidence required before adoption:** Compare the mapped implementation (Deterministic water-entry scenarios and callback/RNG traces against 1.20.1.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Entity water-state transition and splash event dispatch.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0880 — `crates/horizon-world/src/entity_move.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c28bc36353fc174b4f10cda7169b4925dd875024`
3. **Size:** 8,489 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Coordinates the main entity movement sequence, including collision clipping and updates to movement/ground/collision state.
6. **Dependencies / cross-references:** Entity bounding box and motion, collision scan, piston limits, stuck multipliers, edge backoff, support lookup, fall damage and movement callbacks.
7. **Implementation / logic:** Orders movement restrictions, collision resolution, position updates, collision flags, ground/support checks, fall handling and post-move effects.
8. **Findings:** Movement is among the most order-sensitive Vanilla paths: changing the sequence alters collision, fall distance, ground flags and movement callbacks.
9. **RustChunk relevance:** Use as a structural reference; rebuild exact 1.20.1 Entity.move order and Java numeric behaviour.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Entity-movement, Mutation-order, Collision; **Reason:** Movement is among the most order-sensitive Vanilla paths: changing the sequence alters collision, fall distance, ground flags and movement callbacks.
11. **Target-version implications:** Compare piston movement limits, stuck multipliers, axis clipping, stepping, position mutation, support, fall reset/damage, friction and callback short-circuiting.
12. **Follow-up checks:** Entity.move and its ground/collision/fall state updates.
13. **RustChunk implementation mapping:** Scripted movement traces for walls, corners, pistons, fluids, slopes, stepping and failed world queries against 1.20.1.
14. **Evidence required before adoption:** Compare the mapped implementation (Scripted movement traces for walls, corners, pistons, fluids, slopes, stepping and failed world queries against 1.20.1.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Entity.move and its ground/collision/fall state updates.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0881 — `crates/horizon-world/src/entity_obstruction.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `aac2306b65193e71be487eb7d6cad57bd27cdea5`
3. **Size:** 2,524 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Checks whether an entity is obstructed by block shapes or other entity/world conditions during placement or movement transitions.
6. **Dependencies / cross-references:** Entity type/pose, spectator/vehicle/root entity state, collision context and block collision scanner.
7. **Implementation / logic:** Builds obstruction predicates and checks collision volume under entity/root-vehicle rules.
8. **Findings:** The concept is core, but special entity and vehicle checks and shape query semantics require target source comparison.
9. **RustChunk relevance:** Port only 1.20.1 entity kinds and obstruction predicates; do not inherit later entity types.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Entity-obstruction, Vehicle-hierarchy, World-collision; **Reason:** The concept is core, but special entity and vehicle checks and shape query semantics require target source comparison.
11. **Target-version implications:** Test player/entity placement, root vehicle, spectator, no-physics, block collision context and boundary touching.
12. **Follow-up checks:** Entity obstruction/free-space and spawn/placement collision checks.
13. **RustChunk implementation mapping:** 1.20.1 predicate matrix plus exact voxel-shape collision fixtures.
14. **Evidence required before adoption:** Compare the mapped implementation (1.20.1 predicate matrix plus exact voxel-shape collision fixtures.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Entity obstruction/free-space and spawn/placement collision checks.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0882 — `crates/horizon-world/src/environment_attributes.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8f2712fd86ceca23ff4871298a55dc274b142750`
3. **Size:** 31,428 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Defines the newer Environment Attributes registry and typed values/modifiers used to describe world/environment properties.
6. **Dependencies / cross-references:** Environment attribute IDs/types, dimension/biome context, modifier sources, codecs and environment lookup.
7. **Implementation / logic:** Declares typed boolean/float/color-style attributes and applies ordered modifier definitions to resolve environment values.
8. **Findings:** This registry is a later-version architecture, not part of the Vanilla 1.20.1 baseline; adopting it would add non-target APIs and fields.
9. **RustChunk relevance:** Exclude the registry and its newer attribute IDs from the 1.20.1 runtime.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Post-1.20.1, Environment-attributes, Registry-extension; **Reason:** This registry is a later-version architecture, not part of the Vanilla 1.20.1 baseline; adopting it would add non-target APIs and fields.
11. **Target-version implications:** If later target scope changes, map each attribute to the older 1.20.1 world/biome/weather fields and prove no behavior is silently lost.
12. **Follow-up checks:** No 1.20.1 baseline mapping; optional later environment API only.
13. **RustChunk implementation mapping:** Version comparison against Java 1.20.1 registries and world/biome/weather sources.
14. **Evidence required before adoption:** Compare the mapped implementation (Version comparison against Java 1.20.1 registries and world/biome/weather sources.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No 1.20.1 baseline mapping; optional later environment API only.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0883 — `crates/horizon-world/src/environment_system.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `7daa9b066dba17c3259942aef58c0f521a03ac8e`
3. **Size:** 15,665 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Combines biome/dimension/weather/timeline layers through the modern Environment Attributes system.
6. **Dependencies / cross-references:** Environment attributes registry, biome and dimension context, weather layers, timeline values and world state.
7. **Implementation / logic:** Builds layered environmental values and resolves modifier priority from static, biome, dimension and time/weather sources.
8. **Findings:** The layer engine depends on later Environment Attributes and is not part of Vanilla 1.20.1's environment model.
9. **RustChunk relevance:** Keep out of the 1.20.1 baseline; implement target weather, biome and dimension behavior directly from target sources.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Post-1.20.1, Environment-layers, Weather; **Reason:** The layer engine depends on later Environment Attributes and is not part of Vanilla 1.20.1's environment model.
11. **Target-version implications:** Compare actual target weather/biome fog/sky/light behavior independently; don't import post-target environment registries.
12. **Follow-up checks:** No baseline mapping; optional later environment-layer system.
13. **RustChunk implementation mapping:** Java 1.20.1 biome/dimension/weather reference behavior and explicit target registry comparison.
14. **Evidence required before adoption:** Compare the mapped implementation (Java 1.20.1 biome/dimension/weather reference behavior and explicit target registry comparison.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline mapping; optional later environment-layer system.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0884 — `crates/horizon-world/src/environment_timeline.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `519d5da979732ba6382f9bfba3f38fcdf9446502`
3. **Size:** 19,288 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Defines time-based environmental timelines and easing/interpolation rules for the newer environment system.
6. **Dependencies / cross-references:** Timeline registries, keyframes, easing functions, game/day time and environment attributes.
7. **Implementation / logic:** Evaluates time/keyframe tracks and interpolates attribute values using configured easing functions.
8. **Findings:** Timeline-driven environment attributes are outside the 1.20.1 Vanilla baseline and must not become a required dependency.
9. **RustChunk relevance:** Exclude from baseline; retain only if the target version is deliberately advanced or a separate custom feature is approved.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Post-1.20.1, Timeline, Easing-curves; **Reason:** Timeline-driven environment attributes are outside the 1.20.1 Vanilla baseline and must not become a required dependency.
11. **Target-version implications:** For any future use, compare time domains, wraparound, interpolation precision, invalid keyframes and tick ordering.
12. **Follow-up checks:** No 1.20.1 mapping; optional custom/later environment animation layer.
13. **RustChunk implementation mapping:** Target version registry proof and deterministic time-series interpolation fixtures.
14. **Evidence required before adoption:** Compare the mapped implementation (Target version registry proof and deterministic time-series interpolation fixtures.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No 1.20.1 mapping; optional custom/later environment animation layer.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0885 — `crates/horizon-world/src/extra_items.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `69c2f04927ffa7492d9e87d54416ab54e75db4e7`
3. **Size:** 925 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Provides an extra-item output hook associated with the modern consumable/component path.
6. **Dependencies / cross-references:** Component consumable execution, item stack creation, entity inventory/drop callbacks and world side.
7. **Implementation / logic:** Dispatches additional item results after a consume/interaction event through the modern item hook model.
8. **Findings:** This is coupled to post-1.20.1 consumable/data-component behavior; not required for Vanilla 1.20.1 item use.
9. **RustChunk relevance:** Exclude from the target baseline and use target ItemStack/interaction code for any required item return behavior.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Data-components, Post-1.20.1, Item-use; **Reason:** This is coupled to post-1.20.1 consumable/data-component behavior; not required for Vanilla 1.20.1 item use.
11. **Target-version implications:** Verify 1.20.1 consumable results and stack transformations from legacy item classes rather than this hook.
12. **Follow-up checks:** No baseline mapping; later component consumable extension.
13. **RustChunk implementation mapping:** Target 1.20.1 item-use source and inventory/drop fixtures.
14. **Evidence required before adoption:** Compare the mapped implementation (Target 1.20.1 item-use source and inventory/drop fixtures.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No baseline mapping; later component consumable extension.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0886 — `crates/horizon-world/src/fall_damage.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d3a1dca4265ec7ea9c60a293759a8d0b12d4d4a2`
3. **Size:** 1,826 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Tracks fall-distance accumulation and dispatches the damage/landing callback when an entity lands.
6. **Dependencies / cross-references:** Entity vertical movement, on-ground transition, fall distance, block landing and damage source callbacks.
7. **Implementation / logic:** Accumulates vertical fall distance and resolves landing damage/reset through ordered world callbacks.
8. **Findings:** Fall distance and landing damage are core Vanilla behavior; exact reset and callback order must match 1.20.1.
9. **RustChunk relevance:** Use as a direct reference for the target Entity fall-distance path.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Fall-damage, Entity-state, Callback-order; **Reason:** Fall distance and landing damage are core Vanilla behavior; exact reset and callback order must match 1.20.1.
11. **Target-version implications:** Compare downward-only accumulation, water/ladder/climbable resets, landing block multipliers, fall source, damage rounding and no-ground transitions.
12. **Follow-up checks:** Entity causeFallDamage/onLand handling.
13. **RustChunk implementation mapping:** Seeded landing fixtures across water, hay, slime, honey, powder snow and normal blocks compared with 1.20.1.
14. **Evidence required before adoption:** Compare the mapped implementation (Seeded landing fixtures across water, hay, slime, honey, powder snow and normal blocks compared with 1.20.1.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Entity causeFallDamage/onLand handling.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0887 — `crates/horizon-world/src/fluid.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ccdf6da4e40fe0dab4a6ff3524f8a392ab369d06`
3. **Size:** 27,011 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Defines fluid kinds/states, source and flowing variants, amounts/falling state, fluid properties and optional mod-fluid registration.
6. **Dependencies / cross-references:** Fluid registry, block state/property maps, tick IDs, height rules, tags and collision/flow queries.
7. **Implementation / logic:** Maps block states to fluid state, calculates amount/falling/height and keeps distinct fluid identity/families; includes a bounded registration path for custom fluids.
8. **Findings:** Water/lava state semantics are core; custom mod-fluid registration and extra registries are outside strict Vanilla 1.20.1 scope.
9. **RustChunk relevance:** Port only target water/lava definitions and exact state/height/tick semantics; omit custom fluid registration from baseline.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Fluid-state, Mod-fluid-extension, Registry-identity; **Reason:** Water/lava state semantics are core; custom mod-fluid registration and extra registries are outside strict Vanilla 1.20.1 scope.
11. **Target-version implications:** Compare source/flowing conversion, amount levels, falling state, family/tag membership, tick IDs, height and shape-cache identity.
12. **Follow-up checks:** FluidState/FlowingFluid/WaterFluid/LavaFluid target implementation.
13. **RustChunk implementation mapping:** Java 1.20.1 fluid state tables and exact height/tick/flow fixtures.
14. **Evidence required before adoption:** Compare the mapped implementation (Java 1.20.1 fluid state tables and exact height/tick/flow fixtures.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: FluidState/FlowingFluid/WaterFluid/LavaFluid target implementation.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0888 — `crates/horizon-world/src/fluid_box.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5632b652988680dba02ee25632fba22571765608`
3. **Size:** 3,808 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Scans the entity bounding volume for fluids and computes the waterline/occupancy information used by entities and boats.
6. **Dependencies / cross-references:** Entity AABB, fluid state lookup, world block queries, vehicle/boat dimensions and fluid surface heights.
7. **Implementation / logic:** Iterates the relevant block positions and resolves fluid presence/height against entity and vehicle bounds.
8. **Findings:** Fluid immersion and boat waterline are core Vanilla; exact inclusive/exclusive bounds and query order matter.
9. **RustChunk relevance:** Adapt to target AABB and FluidState APIs, keeping the 1.20.1 fluid surface rules.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Fluid-query, Entity-bounds, Boat-waterline; **Reason:** Fluid immersion and boat waterline are core Vanilla; exact inclusive/exclusive bounds and query order matter.
11. **Target-version implications:** Test AABB touching boundaries, partial immersion, boat passenger dimensions, fluid heights and unloaded/chunk-edge queries.
12. **Follow-up checks:** Entity fluid interaction and boat waterline/underwater checks.
13. **RustChunk implementation mapping:** Reference Java 1.20.1 fluid scan fixtures over fractional entity bounds.
14. **Evidence required before adoption:** Compare the mapped implementation (Reference Java 1.20.1 fluid scan fixtures over fractional entity bounds.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Entity fluid interaction and boat waterline/underwater checks.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0889 — `crates/horizon-world/src/fluid_definitions.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b1ef89eafd9e99ee7f88b59b8f0d22e6bf37049e`
3. **Size:** 6,485 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Loads and validates the exported fluid definitions used to construct the pinned fluid registry.
6. **Dependencies / cross-references:** Prepared data resources, identifiers, source/flowing fluid pairs and property/default tables.
7. **Implementation / logic:** Parses the exported definition table, checks uniqueness and source/flowing relationships, and creates stable registry entries.
8. **Findings:** The registry loader pattern is useful, but the exported list and identifiers are version-specific and include non-target definitions.
9. **RustChunk relevance:** Rebuild the definition export from Java 1.20.1 and include only its Vanilla fluids.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Fluid-registry, Prepared-data, Version-specific; **Reason:** The registry loader pattern is useful, but the exported list and identifiers are version-specific and include non-target definitions.
11. **Target-version implications:** Compare IDs, source/flowing pairs, default states, tick IDs and tag membership to the target registry.
12. **Follow-up checks:** Target Water/Lava fluid registry/bootstrap.
13. **RustChunk implementation mapping:** Complete 1.20.1 registry dump and duplicate/missing-pair validation fixtures.
14. **Evidence required before adoption:** Compare the mapped implementation (Complete 1.20.1 registry dump and duplicate/missing-pair validation fixtures.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Target Water/Lava fluid registry/bootstrap.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0890 — `crates/horizon-world/src/fluid_flow.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `272a51dae2831a85d29f6d16b44ad5fe5b05adc7`
3. **Size:** 3,743 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Calculates horizontal fluid flow vectors and wall/solid-neighbour deflection for flowing fluids.
6. **Dependencies / cross-references:** Fluid level/height, neighbouring fluid states, block collision/face sturdiness and random/world query hooks.
7. **Implementation / logic:** Accumulates directional flow from neighbouring levels, adjusts for falling/source cases and wall effects, then normalizes the vector.
8. **Findings:** Water/lava flow is central Vanilla simulation; neighbour order and float operations affect exact movement.
9. **RustChunk relevance:** Port the calculation only after comparing the complete 1.20.1 FluidState/FlowingFluid rules.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Fluid-flow, Floating-point-order, Neighbor-query; **Reason:** Water/lava flow is central Vanilla simulation; neighbour order and float operations affect exact movement.
11. **Target-version implications:** Check source vs flowing, level gradients, falling columns, wall deflection, normalization, zero vector and query order.
12. **Follow-up checks:** FlowingFluid.getFlow and fluid entity current direction.
13. **RustChunk implementation mapping:** Seeded neighbour-grid fixtures and bitwise vector comparisons against Java 1.20.1.
14. **Evidence required before adoption:** Compare the mapped implementation (Seeded neighbour-grid fixtures and bitwise vector comparisons against Java 1.20.1.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: FlowingFluid.getFlow and fluid entity current direction.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0891 — `crates/horizon-world/src/fluid_occupancy.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4432eca3b3337aed1935ce4a2918eeaf14adff45`
3. **Size:** 5,690 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Determines whether an AABB/region contains any fluid by scanning resident block sections and using a precomputed registry-presence table.
6. **Dependencies / cross-references:** Block registry/state IDs, block sections, chunk access, world height and AABB bounds.
7. **Implementation / logic:** Floors inclusive AABB endpoints, scans intersecting chunks/sections/cells in a defined order and enforces a finite query budget.
8. **Findings:** The algorithm is useful for collision/free-space checks, but query boundaries, loaded-chunk semantics and budget behavior must match the target.
9. **RustChunk relevance:** Adapt to 1.20.1 chunk/section APIs and fluid registry; preserve explicit refusal on budget exhaustion.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Fluid-occupancy, Chunk-sections, Query-budget; **Reason:** The algorithm is useful for collision/free-space checks, but query boundaries, loaded-chunk semantics and budget behavior must match the target.
11. **Target-version implications:** Compare inclusive boundaries, negative coordinates, height clipping, empty palettes, section registry identity and unloaded chunks.
12. **Follow-up checks:** Entity fluid occupancy/containsAnyLiquid queries.
13. **RustChunk implementation mapping:** Boundary tests around chunk/section edges and negative coordinates using Java 1.20.1 reference results.
14. **Evidence required before adoption:** Compare the mapped implementation (Boundary tests around chunk/section edges and negative coordinates using Java 1.20.1 reference results.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Entity fluid occupancy/containsAnyLiquid queries.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0892 — `crates/horizon-world/src/fluid_shape.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `68f6cb8cd20f7d942c5a7189e4e27cf519b476f3`
3. **Size:** 1,860 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Builds cached voxel shapes for fluid collision/ray queries based on fluid identity, falling state and amount.
6. **Dependencies / cross-references:** Fluid registry/tick ID, FluidState height calculation and voxel-shape geometry/cache.
7. **Implementation / logic:** Computes the fluid surface height and caches per-state shapes, preserving registry-entry identity and amount/falling distinctions.
8. **Findings:** Fluid shape geometry is Vanilla-relevant; the cache key layout and supported states must match the target registry.
9. **RustChunk relevance:** Rebuild cache keys for the 1.20.1 water/lava state space and preserve target shape semantics.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Fluid-shapes, Cache-identity, Voxel-geometry; **Reason:** Fluid shape geometry is Vanilla-relevant; the cache key layout and supported states must match the target registry.
11. **Target-version implications:** Compare all amount/falling combinations, source state, above-fluid height, cache reuse and shape bounds.
12. **Follow-up checks:** FluidState.getShape and fluid ray/collision shape cache.
13. **RustChunk implementation mapping:** Enumerated Java 1.20.1 fluid-state shape fixtures and identity/cache tests.
14. **Evidence required before adoption:** Compare the mapped implementation (Enumerated Java 1.20.1 fluid-state shape fixtures and identity/cache tests.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: FluidState.getShape and fluid ray/collision shape cache.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0893 — `crates/horizon-world/src/food.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `77c931d6f0ef710c78517d9901286ee586529e79`
3. **Size:** 4,590 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Implements hunger, saturation, exhaustion, natural regeneration and starvation timers.
6. **Dependencies / cross-references:** Player FoodData, difficulty, game rules, health callbacks and starvation damage source.
7. **Implementation / logic:** Updates exhaustion/saturation and food levels, runs fast/slow regeneration timers, applies starvation thresholds and resets timer state.
8. **Findings:** This is core Vanilla gameplay; exact float edge handling, timer increments, difficulty checks and callback ordering are significant.
9. **RustChunk relevance:** Use as the direct model for 1.20.1 FoodData after checking each constant and Java float operation.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** FoodData, Hunger, Float-order; **Reason:** This is core Vanilla gameplay; exact float edge handling, timer increments, difficulty checks and callback ordering are significant.
11. **Target-version implications:** Compare exhaustion threshold, saturation clamp, 10/80 tick timers, peaceful/easy/normal/hard starvation, natural regeneration and NaN/signed-zero behavior.
12. **Follow-up checks:** Player FoodData tick/eat/addExhaustion implementation.
13. **RustChunk implementation mapping:** Deterministic 1.20.1 food state traces for all difficulties and regeneration cases.
14. **Evidence required before adoption:** Compare the mapped implementation (Deterministic 1.20.1 food state traces for all difficulties and regeneration cases.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Player FoodData tick/eat/addExhaustion implementation.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0894 — `crates/horizon-world/src/food_properties.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `284179237984d44a6e065fd6d766f54b104e368d`
3. **Size:** 2,866 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Implements food properties and consume listener/sound behavior through the modern item-component model.
6. **Dependencies / cross-references:** Consumable/Food component values, item stack, random source, level sound API and player FoodData.
7. **Implementation / logic:** Plays consume sound, updates player food, computes burp pitch and dispatches sound using component callbacks.
8. **Findings:** The component/listener contract is post-1.20.1; target food uses legacy item classes and NBT rather than this component API.
9. **RustChunk relevance:** Exclude component event wiring; port only behaviour independently confirmed in 1.20.1 food/item classes.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Data-components, Post-1.20.1, Consume-listeners; **Reason:** The component/listener contract is post-1.20.1; target food uses legacy item classes and NBT rather than this component API.
11. **Target-version implications:** Compare target sound/RNG order and food mutation, but do not add modern component identifiers or listeners.
12. **Follow-up checks:** No direct baseline component mapping; optional modern food component only.
13. **RustChunk implementation mapping:** Java 1.20.1 item-consumption and food fixtures proving legacy storage/event behavior.
14. **Evidence required before adoption:** Compare the mapped implementation (Java 1.20.1 item-consumption and food fixtures proving legacy storage/event behavior.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: No direct baseline component mapping; optional modern food component only.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0895 — `crates/horizon-world/src/food_storage.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4301e65b4f72eb6b0130ad5657d6636e7327d97a`
3. **Size:** 2,004 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Reads and writes FoodData fields in the vanilla player NBT compound.
6. **Dependencies / cross-references:** NBT numeric tags, player save data and FoodData state.
7. **Implementation / logic:** Reads food level/timer/saturation/exhaustion with Java-like numeric conversions/defaults and writes the four canonical fields while preserving other player data.
8. **Findings:** The storage fields are part of Vanilla player persistence; coercion/default rules must match 1.20.1.
9. **RustChunk relevance:** Use as a direct reference for Player food NBT in the target version.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Player-NBT, FoodData, Persistence; **Reason:** The storage fields are part of Vanilla player persistence; coercion/default rules must match 1.20.1.
11. **Target-version implications:** Test all numeric NBT tag types, missing/invalid values, negative/fractional conversion, signed zero and preservation of unrelated fields.
12. **Follow-up checks:** Player save/load FoodData fields.
13. **RustChunk implementation mapping:** Java 1.20.1 player.dat golden fixtures and round-trip tests.
14. **Evidence required before adoption:** Compare the mapped implementation (Java 1.20.1 player.dat golden fixtures and round-trip tests.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Player save/load FoodData fields.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0896 — `crates/horizon-world/src/free_space.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0d0b48d0fdc7255eb37245f255312f77a8f305fd`
3. **Size:** 1,495 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Determines whether a moved entity bounding box is free of world collision and fluid occupancy.
6. **Dependencies / cross-references:** Block collision scan, entity movement collision context, fluid registry/presence and AABB offset.
7. **Implementation / logic:** Offsets the collision request, checks world collision first, then performs bounded liquid occupancy testing.
8. **Findings:** The free-space predicate is core; collision-first short-circuit and fluid occupancy order are observable.
9. **RustChunk relevance:** Port the composition into target Entity.isFree while matching target collision and fluid APIs.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Entity-collision, Fluid-occupancy, Query-budget; **Reason:** The free-space predicate is core; collision-first short-circuit and fluid occupancy order are observable.
11. **Target-version implications:** Compare offset sign, no-collision short-circuit, fluid inclusion, bounds and error/budget behavior.
12. **Follow-up checks:** Entity.isFree and movement clearance checks.
13. **RustChunk implementation mapping:** Reference tests for free/blocked/wet AABBs and target query ordering.
14. **Evidence required before adoption:** Compare the mapped implementation (Reference tests for free/blocked/wet AABBs and target query ordering.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Entity.isFree and movement clearance checks.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0897 — `crates/horizon-world/src/ground_support.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e3d761d2d5088cea4bca7694022cbefe9e02de29`
3. **Size:** 3,583 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Finds the supporting block under an entity and updates on-ground/supporting-block state after movement.
6. **Dependencies / cross-references:** Block collision scan, collision context, entity position/bounds and movement vector.
7. **Implementation / logic:** Selects the nearest support candidate using distance and deterministic tie-break ordering; updates ground flags and may retry at the pre-horizontal movement footprint.
8. **Findings:** Ground state affects fall damage and movement; signed position comparison, tie-break order and partial mutations must match 1.20.1.
9. **RustChunk relevance:** Use as a reference for Entity ground/support state update, with exact target query order.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Ground-state, Supporting-block, Collision-order; **Reason:** Ground state affects fall damage and movement; signed position comparison, tie-break order and partial mutations must match 1.20.1.
11. **Target-version implications:** Compare foot epsilon, Y/Z/X tie-break, retry footprint, on_ground_no_blocks and failure side effects.
12. **Follow-up checks:** Entity.setOnGroundWithMovement and supporting-block state.
13. **RustChunk implementation mapping:** Deterministic support grids, tie cases and movement callback traces against 1.20.1.
14. **Evidence required before adoption:** Compare the mapped implementation (Deterministic support grids, tie cases and movement callback traces against 1.20.1.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Entity.setOnGroundWithMovement and supporting-block state.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0898 — `crates/horizon-world/src/heightmap.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `517902dbbb8759b9972a03eafb5956b16ee9f46e`
3. **Size:** 9,321 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Implements packed per-column heightmaps and the six Vanilla heightmap predicates used by chunk/world generation and surface queries.
6. **Dependencies / cross-references:** PackedStorage, block-state air/fluid/motion-blocking facts, chunk section access and world height bounds.
7. **Implementation / logic:** Maintains first-available heights, handles block updates and primes maps by scanning columns in stable X/Z/descending-Y order.
8. **Findings:** Heightmaps are essential world/chunk data, but predicate definitions, range validation and packed bits must match Java 1.20.1 exactly.
9. **RustChunk relevance:** Adopt the core with the exact six target heightmap types and exported 1.20.1 block-state predicates.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Heightmap, Packed-storage, Worldgen; **Reason:** Heightmaps are essential world/chunk data, but predicate definitions, range validation and packed bits must match Java 1.20.1 exactly.
11. **Target-version implications:** Compare all six predicates, air-vs-cave-air, fluid handling, packed bit width, update/prime scan order and raw-data length fallback.
12. **Follow-up checks:** Chunk Heightmap storage, block updates and worldgen surface queries.
13. **RustChunk implementation mapping:** Java 1.20.1 chunk heightmap fixtures and bit-for-bit packed-storage comparison.
14. **Evidence required before adoption:** Compare the mapped implementation (Java 1.20.1 chunk heightmap fixtures and bit-for-bit packed-storage comparison.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: Chunk Heightmap storage, block updates and worldgen surface queries.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0899 — `crates/horizon-world/src/holder_set.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `48079e2c983abbca11770e6fbd5d3f89e60091d7`
3. **Size:** 8,795 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Resolves registry holder sets expressed as a direct ID, tag, list or nested boolean composition.
6. **Dependencies / cross-references:** Registry entry/tag lookup, complete registry enumeration and resource JSON decoding.
7. **Implementation / logic:** Preserves unique member order for ID/tag/list; also supports NeoForge any/and/or/not objects as nested extension forms.
8. **Findings:** Direct ID/tag/list forms are Vanilla-relevant; NeoForge boolean object types are not part of strict Vanilla 1.20.1 holder-set codecs.
9. **RustChunk relevance:** Retain Vanilla codec forms only for baseline; exclude `neoforge:*` composite types unless mod support is separately approved.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Registry-holder-set, NeoForge-extension, Ordering; **Reason:** Direct ID/tag/list forms are Vanilla-relevant; NeoForge boolean object types are not part of strict Vanilla 1.20.1 holder-set codecs.
11. **Target-version implications:** Compare duplicate removal order, tag expansion, empty list, unknown IDs, unavailable full registry, cycles and extension refusal.
12. **Follow-up checks:** HolderSetCodec and tag-backed registry fields (biome, block, item and other registries).
13. **RustChunk implementation mapping:** Java 1.20.1 HolderSetCodec fixtures for all Vanilla forms and explicit rejection tests for NeoForge extensions.
14. **Evidence required before adoption:** Compare the mapped implementation (Java 1.20.1 HolderSetCodec fixtures for all Vanilla forms and explicit rejection tests for NeoForge extensions.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: HolderSetCodec and tag-backed registry fields (biome, block, item and other registries).. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0900 — `crates/horizon-world/src/interaction_shapes.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `21123738bc63cb7c0762a87de92fbd8e76f12a03`
3. **Size:** 2,395 bytes
4. **Coverage:** Complete source blob read through EOF; exact path, SHA and byte size match the frozen Master Register and pinned source tree.
5. **Purpose:** Loads per-block-state interaction voxel shapes and applies ray-hit face overrides where interaction shapes are closer than outline shapes.
6. **Dependencies / cross-references:** Block registry/state IDs, cached collision-shape table, voxel clipping and ray start/end positions.
7. **Implementation / logic:** Requires a canonical shape for every registry state; clips outline first, then replaces only the hit face when an earlier interaction shape is found.
8. **Findings:** Interaction override is a Vanilla concept, but static shape data and canonical state identities must come from the 1.20.1 registry.
9. **RustChunk relevance:** Port with a complete target registry-bound interaction shape table; do not import 26.3 state IDs/shapes.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Interaction-shapes, Ray-clipping, Registry-identity; **Reason:** Interaction override is a Vanilla concept, but static shape data and canonical state identities must come from the 1.20.1 registry.
11. **Target-version implications:** Compare full state coverage, canonical alias identity, ray misses, inside flags, closest-hit face replacement and tied-distance behavior.
12. **Follow-up checks:** BlockGetter.clipWithInteractionOverride and interaction/outline shape lookup.
13. **RustChunk implementation mapping:** Target 1.20.1 interaction-shape export, malformed/incomplete table refusal and ray-hit fixture comparisons.
14. **Evidence required before adoption:** Compare the mapped implementation (Target 1.20.1 interaction-shape export, malformed/incomplete table refusal and ray-hit fixture comparisons.) against exact Minecraft 1.20.1 source/API and preserve golden reference outputs for these checks: BlockGetter.clipWithInteractionOverride and interaction/outline shape lookup.. Required executable tests were not run during this static audit.
15. **Completion state:** COMPLETE_STATIC

## 0901 — `crates/horizon-world/src/inventory_pickup.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8d9545cd339628cf724cdf3eeb854c7c7ba20db9`
3. **Size:** 5,167 bytes
4. **Coverage:** 1–159 EOF (159 logical lines); full source read.
5. **Purpose:** Handles player inventory pickup, compatible-stack merging, destination selection and inventory/equipment callbacks.
6. **Dependencies / cross-references:** PlayerInventory; equipment-slot mapping; ItemStack/StackRef storage; stackability and item/component equality; inventory observers.
7. **Implementation / logic:** Merges compatible stacks in a defined hand/equipment/ordinary-slot order, then inserts any remainder into an empty slot. The damaged-stack route copies and clears before calling the non-equipment setter; pickup timing and callbacks follow the mutation path.
8. **Findings:** Slot priority, merge predicate, copy/clear order and callback timing are observable. Count operations use wrapping arithmetic; this is not equivalent to generic first-free-slot insertion.
9. **RustChunk relevance:** Core player inventory and pickup behavior needed for playable Minecraft.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** Rebuild with 1.20.1 ItemStack/NBT and compare exact destination ordering, equality and callback semantics.
12. **Follow-up checks:** Compare selected/offhand/36-slot order, partial insertion, damaged-stack behavior, invalid slot handling, callbacks and count limits against the 1.20.1 implementation.
13. **RustChunk implementation mapping:** Candidate Inventory/ItemStack insertion path; retain behavior only after target-specific implementation.
14. **Evidence required before adoption:** 1.20.1 parity tests for slot priority, partial insertion, damage, invalid indices, callbacks and count boundaries; clear license before copying/adapting.
15. **Completion state:** COMPLETE_STATIC

## 0902 — `crates/horizon-world/src/inventory_tick.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a7d38cb157d15a3a368d71b33ecf7c09a301296c`
3. **Size:** 2,671 bytes
4. **Coverage:** 1–87 EOF (87 logical lines); full source read.
5. **Purpose:** Ticks inventory/equipment stacks and decrements item pop-time.
6. **Dependencies / cross-references:** Player inventory slots; EquipmentSlot enumeration; StackRef; item inventory-tick dispatch; server-level query.
7. **Implementation / logic:** Visits ordinary slots 0–35 before equipment; selected slot is classified MainHand. Item ticking is gated by a server-level check. Equipment slots are read when reached rather than snapshotted before callbacks.
8. **Findings:** Slot order and side gate matter; an earlier callback can change a later slot's observed value. Avoid eager snapshotting without parity evidence.
9. **RustChunk relevance:** Held-item ticking is part of player simulation.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** Confirm 1.20.1 player/item tick call sites and client/server conditions; do not assume the 26.3 gate is correct.
12. **Follow-up checks:** Compare Player.tickInventory/Item.inventoryTick, selected-hand assignment, equipment enumeration, mutation visibility and pop-time boundaries.
13. **RustChunk implementation mapping:** Candidate player-inventory tick dispatcher.
14. **Evidence required before adoption:** Target call-site trace and tests for order, side, mutation visibility, empty stacks and timer boundaries; license review.
15. **Completion state:** COMPLETE_STATIC

## 0903 — `crates/horizon-world/src/inventory_use.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4ef3a14bfee311408709bb0aa51db225a94718e0`
3. **Size:** 15,036 bytes
4. **Coverage:** 1–400, 401–488 EOF; consecutive non-overlapping chunks, no more than 400 logical lines each.
5. **Purpose:** Connects generic item-use lifecycle to player inventory, stable stack handles and synchronized using/offhand flags.
6. **Dependencies / cross-references:** item_use_lifecycle.rs; item_use_start.rs; item_after_use.rs; item_stack_refs.rs; player inventory; synced flags; item-use services.
7. **Implementation / logic:** InventoryUse and UseView reborrow inventory/flags; service traits provide duration, finish/release, vibration and equipment callbacks. Reborrow boundaries avoid holding RefCell borrows across callbacks.
8. **Findings:** Callback order, active-stack replacement and sync observations are visible. Full coverage is 1–400 and 401–488, with no gap.
9. **RustChunk relevance:** A useful adapter pattern for item-use/inventory integration.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** Rebuild against 1.20.1 hand state, inventory and synchronized entity data; component-era item metadata is not a direct match.
12. **Follow-up checks:** Sequence and reentrancy checks for begin/tick/release/finish/stop, hand swaps, active-stack replacement, sync flags and borrow safety.
13. **RustChunk implementation mapping:** Candidate PlayerInventory-to-ItemUse adapter, after stack/use primitives exist.
14. **Evidence required before adoption:** Target-version sequence tests for lifecycle transitions, hand swaps, sync and callback reentrancy; license review.
15. **Completion state:** COMPLETE_STATIC

## 0904 — `crates/horizon-world/src/item_after_use.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `01b4d84df7e95e93b339adeb0cf0dd9f88a5b22c`
3. **Size:** 2,548 bytes
4. **Coverage:** 1–69 EOF (69 logical lines); full source read.
5. **Purpose:** Handles post-use stack transformation, returned remainder and cooldown application.
6. **Dependencies / cross-references:** ItemStack copy/template behavior; finish callback; item cooldown manager; hand replacement.
7. **Implementation / logic:** Copies the original stack before finish; remainder and cooldown derive from the saved original even if finish replaces the live hand item.
8. **Findings:** The original pre-finish stack and returned live stack are distinct; copy timing, remainder source and cooldown target must remain ordered.
9. **RustChunk relevance:** Food and container-remainder behavior is common Vanilla gameplay.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** Compare Item.finishUsingItem and remainder/cooldown rules in 1.20.1.
12. **Follow-up checks:** Test empty/non-empty remainder, transformation, count changes, creative use, cooldown target and hand replacement.
13. **RustChunk implementation mapping:** Candidate item-use completion and remainder resolver.
14. **Evidence required before adoption:** Target-version behavior tests for remainder/transformation/cooldown and compatible-license review.
15. **Completion state:** COMPLETE_STATIC

## 0905 — `crates/horizon-world/src/item_blocking.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `22acf744fd58eadf062e2c186b2ffe5ce81ee430`
3. **Size:** 3,062 bytes
4. **Coverage:** 1–84 EOF (84 logical lines); full source read.
5. **Purpose:** Determines whether a held item blocks an attack and applies durability/callback effects.
6. **Dependencies / cross-references:** Damage and projectile data; blocking metadata; item durability; entity look/use state; level hooks.
7. **Implementation / logic:** Checks bypass and piercing, evaluates directional blocking, computes blocked damage, damages the blocking item and invokes the blocking callback when conditions permit.
8. **Findings:** Angle, projectile piercing, blocked amount, durability mutation and callback order interact. The source uses modern component-era blocking data.
9. **RustChunk relevance:** Shield blocking and projectile interaction are core combat behavior.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** 1.20.1 predates blocks_attacks component; rebuild shield conditions and damage logic against the target version.
12. **Follow-up checks:** Parity cases for front/side/back, melee/projectile, bypass/piercing, blocked amount, shield durability and callback order.
13. **RustChunk implementation mapping:** Candidate combat damage resolver and shield-use subsystem.
14. **Evidence required before adoption:** 1.20.1 parity tests for blocking geometry/damage/callbacks; license review before reuse.
15. **Completion state:** COMPLETE_STATIC

## 0906 — `crates/horizon-world/src/item_cooldowns.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `11e840471c1994113c4b251744dfdda8126e51e8`
3. **Size:** 4,395 bytes
4. **Coverage:** 1–136 EOF (136 logical lines); full source read.
5. **Purpose:** Stores cooldown groups/ticks, computes progress, expires entries and notifies observers.
6. **Dependencies / cross-references:** JavaHashMap cursor semantics; item identifier/cooldown metadata; player classification; cooldown observers.
7. **Implementation / logic:** Uses wrapping end ticks, computes percentage from start/end, walks a Java-compatible cursor and removes entries before end callbacks. Group resolution evaluates item_identifier before fallback; seconds convert at 20 ticks per second.
8. **Findings:** Iteration/removal/callback visibility, tick wrap, float conversion and lookup order are observable. Modern cooldown-group metadata is version-specific.
9. **RustChunk relevance:** Cooldowns affect repeated item use and HUD progress.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** Compare 1.20.1 ItemCooldowns keying, expiry comparison and tick semantics.
12. **Follow-up checks:** Golden cases for add/replace/remove/expiry, wrap boundaries, fractional seconds, item/group fallback and observer reentrancy.
13. **RustChunk implementation mapping:** Candidate ItemCooldowns service and progress projection.
14. **Evidence required before adoption:** Target-version tests for cooldown timing/map mutation and observer order; license review.
15. **Completion state:** COMPLETE_STATIC

## 0907 — `crates/horizon-world/src/item_defaults.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `fa828ba83d17136817fa3aa04ddff6fb0d480118`
3. **Size:** 13,779 bytes
4. **Coverage:** 1–368 EOF (368 logical lines); full source read.
5. **Purpose:** Loads immutable default item-component snapshots for a resource root and coordinates concurrent loads.
6. **Dependencies / cross-references:** Native load hooks; items.json; serde_json; Arc/Weak; Mutex/Condvar/OnceLock; item prototypes.
7. **Implementation / logic:** Weak root-keyed cache shares snapshots; an in-flight gate elects one loader while others wait. Hooks run once and the immutable snapshot is published. Max-stack values are bounded then sanitized.
8. **Findings:** Single-flight caching is separable; component schema and NeoForge modification hook postdate 1.20.1. Numeric conversion through f64 requires strict codec parity checks.
9. **RustChunk relevance:** Item defaults/resource loading matter, but this schema is not the target's source of truth.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** This modern component-based schema/API cannot be ported directly to 1.20.1; only independently verified concepts are reusable.
11. **Target-version implications:** 1.20.1 uses pre-component item definitions. Recreate defaults from target registries/classes, not this modern component table.
12. **Follow-up checks:** Check 1.20.1 defaults/codecs, reload lifetime, concurrent load failure, hook semantics and fractional numeric inputs.
13. **RustChunk implementation mapping:** Candidate resource-loader cache design only; do not import the item-component schema.
14. **Evidence required before adoption:** Target 1.20.1 defaults export, strict codec tests, reload/concurrency/failure tests, A22 memory profile and license review.
15. **Completion state:** COMPLETE_STATIC

## 0908 — `crates/horizon-world/src/item_durability.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9f48955fcc71e159e0c1f1cb9d1b2543e42e967c`
3. **Size:** 5,777 bytes
4. **Coverage:** 1–191 EOF (191 logical lines); full source read.
5. **Purpose:** Projects durability and applies damage, break and non-breaking mutation paths.
6. **Dependencies / cross-references:** ItemStack damage/max-damage; unbreakable state; enchantment processing; creative checks; break callbacks.
7. **Implementation / logic:** Clamps damage; positive damage passes through enchantment processing. Server notification precedes the write; on break it copies the stack, shrinks the original, then invokes the break callback. Non-breaking damage caps at maxDamage−1.
8. **Findings:** Notification/write/copy/shrink/callback order is observable; the underlying storage projection is component-based.
9. **RustChunk relevance:** Tool, armor and shield durability are core mechanics.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** Translate storage to 1.20.1 ItemStack/NBT and item-class properties; do not import modern durability components.
12. **Follow-up checks:** Test zero/negative/positive damage, unbreakable/creative items, enchantment reduction, break-copy contents and callback order.
13. **RustChunk implementation mapping:** Candidate ItemStack durability kernel and player damage service.
14. **Evidence required before adoption:** Target tests for damage values, enchantments, creative handling and break callback sequence; license review.
15. **Completion state:** COMPLETE_STATIC

## 0909 — `crates/horizon-world/src/item_particles.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `70a9e0f6bb36d1fac0f0e0693e2a251fffd77bd1`
3. **Size:** 2,672 bytes
4. **Coverage:** 1–73 EOF (73 logical lines); full source read.
5. **Purpose:** Spawns item-eating particles using a held-stack visual snapshot, actor position and orientation.
6. **Dependencies / cross-references:** Item template; actor RNG; pitch/yaw; eye position; level access; particle sink; vector transforms.
7. **Implementation / logic:** Creates one item template before the loop; samples random velocity/offset values, rotates by pitch/yaw, offsets from eye position and emits particles.
8. **Findings:** Random draw count/order and single snapshot are observable; template backing is modern component infrastructure.
9. **RustChunk relevance:** Eating particles are visible client behavior for later parity.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** Compare 1.20.1 particle payload, eye position, rotation convention and RNG sequence.
12. **Follow-up checks:** Seeded traces for draw order, rotations, offsets, particle count and empty-stack handling.
13. **RustChunk implementation mapping:** Candidate client eating-particle effect.
14. **Evidence required before adoption:** Target-version seeded particle tests; mobile render test after renderer exists; license review.
15. **Completion state:** COMPLETE_STATIC

## 0910 — `crates/horizon-world/src/item_stack_refs.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a516c93d661e37669aca5b0a6481c0d7d9d743d8`
3. **Size:** 2,518 bytes
4. **Coverage:** 1–72 EOF (72 logical lines); full source read.
5. **Purpose:** Provides shared identity handles for mutable stacks and explicit value copies.
6. **Dependencies / cross-references:** item_stack_storage.rs; component prototype; Rc<RefCell>; inventory callbacks; simulation-thread ownership.
7. **Implementation / logic:** Cloning shares Rc identity; equality is pointer identity. ItemStacks::copy creates an independent value; split mutates original and returns another handle.
8. **Findings:** Identity differs from value equality; Rc<RefCell> is single-thread-oriented and borrows must not cross callbacks.
9. **RustChunk relevance:** Could simplify inventory mutation semantics, but is an architectural choice.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** Verify 1.20.1 ItemStack copy/EMPTY/equality semantics and worker-thread boundaries.
12. **Follow-up checks:** Decide identity-versus-value requirements; test clone identity, deep copy, split, canonical empty, reentrant borrow and thread ownership.
13. **RustChunk implementation mapping:** Candidate simulation-thread StackHandle abstraction, separate from data storage.
14. **Evidence required before adoption:** Architecture decision and tests for identity, copy, split, EMPTY, reentrancy and thread safety; license review.
15. **Completion state:** COMPLETE_STATIC

## 0911 — `crates/horizon-world/src/item_stack_storage.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8b5092a62929481df783377c0816837d945eff10`
3. **Size:** 4,190 bytes
4. **Coverage:** 1–142 EOF (142 logical lines); full source read.
5. **Purpose:** Implements stack value storage, emptiness, count changes, component patches, copy/split and consumption.
6. **Dependencies / cross-references:** ComponentMap/Patch/Prototype; StackRef; item registry; infinite-material callback.
7. **Implementation / logic:** Stores item/air/count/pop-time/component map. Copy, split, consume and transmute-copy manipulate component patches; item/component equality differs from count equality.
8. **Findings:** Negative/zero counts, wrapping arithmetic, copy-and-clear and callback order matter; component-patch schema is not 1.20.1.
9. **RustChunk relevance:** A core ItemStack abstraction is essential, but this representation is incompatible with target.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** This modern component-based schema/API cannot be ported directly to 1.20.1; only independently verified concepts are reusable.
11. **Target-version implications:** Recreate 1.20.1 pre-component tag/data and EMPTY/count semantics.
12. **Follow-up checks:** Compare 1.20.1 copy/copyWithCount/split/consume/isEmpty/sameItem/sameItemSameTags and malformed counts/tags.
13. **RustChunk implementation mapping:** Candidate core ItemStack value type redesigned for target version.
14. **Evidence required before adoption:** Target source parity and tests for empty/count/tag/copy/split/remainder/creative consume and integer edges; license.
15. **Completion state:** COMPLETE_STATIC

## 0912 — `crates/horizon-world/src/item_template.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `41a795e1b8369395bb9ea6b4652e37721975f984`
3. **Size:** 6,907 bytes
4. **Coverage:** 1–204 EOF (204 logical lines); full source read.
5. **Purpose:** Defines immutable item templates and validates damageability, stackability, contents and max count.
6. **Dependencies / cross-references:** Component Patch/Prototype; StackRef/storage; contents schema; max-stack metadata.
7. **Implementation / logic:** Template patch overrides base patch; validation checks damageability/stackability, contents then max count. apply_validated restores raw patch on error; constructors distinguish zero and negative counts.
8. **Findings:** Rollback/validation order are deliberate. new rejects air and zero but allows negative; non-empty constructors reject non-positive; contents validation is immediate-only.
9. **RustChunk relevance:** Template factories can inform stack creation but not with this component representation.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** This modern component-based schema/API cannot be ported directly to 1.20.1; only independently verified concepts are reusable.
11. **Target-version implications:** Rebuild around 1.20.1 tags and item properties; later container/bundle rules are not baseline.
12. **Follow-up checks:** Test invalid templates, raw patch rollback, stack limits, damageable stack constraints and contained items.
13. **RustChunk implementation mapping:** Candidate ItemStack factory/validation layer redesigned for 1.20.1.
14. **Evidence required before adoption:** Target tests for invalid templates, rollback, stack-size and item-content rules; license review.
15. **Completion state:** COMPLETE_STATIC

## 0913 — `crates/horizon-world/src/item_use.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2ffef560f35fe0a89274e671f94cd24742c87a16`
3. **Size:** 2,148 bytes
4. **Coverage:** 1–62 EOF (62 logical lines); full source read.
5. **Purpose:** Computes active blocking state and elapsed item-use ticks.
6. **Dependencies / cross-references:** Use state; blocking-delay metadata; held item; virtual duration and remaining-tick queries.
7. **Implementation / logic:** Checks active use and delay, resolves held item/duration and compares elapsed ticks. A separate elapsed-time helper invokes a virtual remaining-tick query and interpolates partial ticks.
8. **Findings:** Ordinary and virtual remaining-tick paths differ; held item is reread around virtual calls and subtraction wraps.
9. **RustChunk relevance:** Elapsed use and blocking feed combat and animation.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** Map blocking delay to 1.20.1 shield/item classes; modern blocks_attacks component is absent.
12. **Follow-up checks:** Test active/ended use, hand changes during virtual calls, duration overrides, delay boundary and interpolation.
13. **RustChunk implementation mapping:** Candidate LivingEntity item-use query helpers.
14. **Evidence required before adoption:** Target tests for state changes, duration, delay and interpolation; license review.
15. **Completion state:** COMPLETE_STATIC

## 0914 — `crates/horizon-world/src/item_use_catalog.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `943099692feff6e9e0947a9c5f7ec6eb72329de8`
3. **Size:** 8,701 bytes
4. **Coverage:** 1–239 EOF (239 logical lines); full source read.
5. **Purpose:** Loads a DataVersion-pinned item catalog and maps modern components to typed use metadata.
6. **Dependencies / cross-references:** DataVersion/schema; item IDs/names; serde_json; durability helpers; component keys.
7. **Implementation / logic:** Requires schema/DataVersion, contiguous IDs, unique canonical names and air index zero; maps consumable, blocks_attacks, kinetic_weapon and instrument metadata.
8. **Findings:** Catalog describes pinned 26.3 and modern component keys. Successful parse would not prove 1.20.1 compatibility.
9. **RustChunk relevance:** Generated registry metadata could help; this concrete catalog cannot be used.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Version-specific, Reference; **Reason:** This modern component-based schema/API cannot be ported directly to 1.20.1; only independently verified concepts are reusable.
11. **Target-version implications:** Generate a fresh 1.20.1 catalog; never import 26.3 IDs or component values.
12. **Follow-up checks:** Create target-generated manifest and verify registry IDs, names, use durations and target codec.
13. **RustChunk implementation mapping:** Candidate generated ItemRegistry metadata export rebuilt from 1.20.1.
14. **Evidence required before adoption:** Immutable 1.20.1 catalog and parser rejection/parity tests for versions, IDs, names and item behavior.
15. **Completion state:** COMPLETE_STATIC

## 0915 — `crates/horizon-world/src/item_use_lifecycle.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f0f15096faff8db2c5cc6d06f97a60787f5f9943`
3. **Size:** 5,520 bytes
4. **Coverage:** 1–172 EOF (172 logical lines); full source read.
5. **Purpose:** Implements begin/tick/complete/release/stop transitions for living-entity item use.
6. **Dependencies / cross-references:** UseState; inventory/hand callbacks; item duration/release/finish; side query; sync flags; vibration hooks.
7. **Implementation / logic:** Tick refreshes stack and calls item tick; completion validates the used hand; release invokes item callback and may tick again; stop clears server state then resets timer/item.
8. **Findings:** Transition ordering and side-specific branches matter; repeated hand/level reads and finish replacement are observable.
9. **RustChunk relevance:** Foundational for food, bows, shields and other held-use interactions.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** Rebuild around 1.20.1 LivingEntity use state; exclude later kinetic/vibration hooks absent a target equivalent.
12. **Follow-up checks:** Test all transitions, item swaps, use-on-release, client prediction, callback failure and finish replacement.
13. **RustChunk implementation mapping:** Generic ItemUse state machine with target-version services.
14. **Evidence required before adoption:** Target transition tests for start/tick/complete/release/stop and callback order; license review.
15. **Completion state:** COMPLETE_STATIC

## 0916 — `crates/horizon-world/src/item_use_start.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `376b1d25707982e4f77ac1eca3095d88f097b5e2`
3. **Size:** 1,748 bytes
4. **Coverage:** 1–54 EOF (54 logical lines); full source read.
5. **Purpose:** Starts item use by saving hand/stack/duration and applying server-side synchronization.
6. **Dependencies / cross-references:** item_use_lifecycle.rs; hand inventory; side query; equipment sync; using/offhand flags; vibration callbacks.
7. **Implementation / logic:** Returns for empty/already-using; otherwise stores item and duration. Server path synchronizes equipment, sets flags, starts vibration and optionally clears kinetic history.
8. **Findings:** Equipment sync precedes flag setting; level is queried more than once; later vibration/kinetic hooks may not exist in target.
9. **RustChunk relevance:** Starting use coordinates client prediction and server state.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** Compare 1.20.1 LivingEntity.startUsingItem and retain only target-supported flags/callbacks.
12. **Follow-up checks:** Test main/offhand, empty/already-using, client/server behavior and equipment packet order.
13. **RustChunk implementation mapping:** ItemUse start transition.
14. **Evidence required before adoption:** Target state-transition tests and license review.
15. **Completion state:** COMPLETE_STATIC

## 0917 — `crates/horizon-world/src/json_file.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `3acc67135ffe1583965ffeea2f301abab2c0faa7`
3. **Size:** 2,440 bytes
4. **Coverage:** 1–67 EOF (67 logical lines); full source read.
5. **Purpose:** Wraps file reads and serde JSON errors with source-path context.
6. **Dependencies / cross-references:** Rust file/path APIs; serde Deserialize; serde_json.
7. **Implementation / logic:** Read/parse helpers include the source path in I/O and InvalidData errors; generic read combines both operations. Tests cover malformed, empty and missing input.
8. **Findings:** Utility is broadly version-neutral. Test code was inspected statically, not executed.
9. **RustChunk relevance:** Useful diagnostics for registry/data-pack loading.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** No direct game-version schema; adopt only if consistent with RustChunk resource-loader policy.
12. **Follow-up checks:** Check missing/empty/malformed inputs, path details, error-kind preservation and line/column reporting.
13. **RustChunk implementation mapping:** Candidate shared JSON/resource error helper.
14. **Evidence required before adoption:** RustChunk tests for read/parse errors and path context; license review if copied.
15. **Completion state:** COMPLETE_STATIC

## 0918 — `crates/horizon-world/src/json_folder.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `98096388f69f4192ee19e5fad202e585f8f3156b`
3. **Size:** 12,914 bytes
4. **Coverage:** 1–321 EOF (321 logical lines); full source read.
5. **Purpose:** Recursively lists JSON resources, caches directory bytes and supports prepared-resource bundles.
6. **Dependencies / cross-references:** json_file.rs; prepared_files; resource IDs/namespaces; serde_json; Arc/Weak/Mutex/Condvar/OnceLock.
7. **Implementation / logic:** Scans .json paths, maps them to resource IDs and sorts; weak cache shares bytes and single-flight avoids duplicate scans. Prepared resources load from horizon-data.bin and namespaces are merged.
8. **Findings:** Unreadable entries/subfolders warn and skip while root failure aborts. Prepared format and cache lifecycle are Horizon-specific.
9. **RustChunk relevance:** Deterministic resource discovery and reduced repeated I/O may help a mobile data-pack loader.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** Compare 1.20.1 resource-pack namespace and precedence; prepared bundle format is not Vanilla.
12. **Follow-up checks:** Check duplicate resource IDs, traversal/error policy, symlinks, reload lifetime and concurrent failure behavior.
13. **RustChunk implementation mapping:** Candidate ResourceManager JSON-folder provider; prepared-file acceleration optional.
14. **Evidence required before adoption:** Target discovery parity tests, reload/concurrency tests and Android I/O/memory benchmarks; license review.
15. **Completion state:** COMPLETE_STATIC

## 0919 — `crates/horizon-world/src/lazy_json.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `280abbb0f24fdec613fe2621bc1164ef3ca5b109`
3. **Size:** 2,754 bytes
4. **Coverage:** 1–88 EOF (88 logical lines); full source read.
5. **Purpose:** Stores JSON text and parses lazily, caching hot reads with OnceLock.
6. **Dependencies / cross-references:** serde_json::Value; OnceLock; Cow; Clone/Deref/From.
7. **Implementation / logic:** get caches parsed Value; read borrows cached or returns a temporary owned parse; construction serializes; Clone copies text and cached state.
8. **Findings:** Trades parse CPU for lower retained object-graph memory; benefit depends on access ratio and payload size.
9. **RustChunk relevance:** Potential memory optimization on a 6 GB Android device, not required for first playable behavior.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Optional-future, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** No target schema dependency; benchmark workload-specific memory and parse cost.
12. **Follow-up checks:** Measure cold/hot lookups, scans, clones, peak RSS, load CPU and numeric/string round-trip fidelity.
13. **RustChunk implementation mapping:** Optional future resource-data memory optimization.
14. **Evidence required before adoption:** Reproducible target-device benchmark for peak memory/load latency plus numeric/escaping/nesting tests; license review.
15. **Completion state:** COMPLETE_STATIC

## 0920 — `crates/horizon-world/src/level/block_entity_neighbor_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `80939032b871d6086374b5e6975cee58501224a0`
3. **Size:** 6,014 bytes
4. **Coverage:** 1–174 EOF (174 logical lines); full source read.
5. **Purpose:** Fixture tests cover block-entity neighbor notifications, weak changes, unloaded neighbors and callback ordering.
6. **Dependencies / cross-references:** Sibling block_entity_neighbors.rs; World/TestLevel fixture; block registry; observer doubles.
7. **Implementation / logic:** Tests horizontal directions, adjacent versus farther unloaded cells, weak-change queries and vanilla notification before extension notice.
8. **Findings:** Test-only. Fixture may early-return if setup unavailable. Reading this file does not execute its tests.
9. **RustChunk relevance:** Useful regression scenarios if the target comparator/neighbor invalidation path is implemented.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only; **Reason:** Test-only or NeoForge-only content is outside the strict Vanilla 1.20.1 first milestone; retain at most regression scenarios or future-extension notes.
11. **Target-version implications:** Recreate equivalent cases in RustChunk's own 1.20.1 fixture rather than porting Starling fixtures.
12. **Follow-up checks:** Check fixture skip behavior and implement executable tests for direction/load boundaries, weak changes and notification order.
13. **RustChunk implementation mapping:** Candidate regression scenarios only; not runtime code.
14. **Evidence required before adoption:** Target fixtures that execute all cases and assert direction, load boundaries, weak changes and ordering; no upstream test execution claimed.
15. **Completion state:** COMPLETE_STATIC

## 0921 — `crates/horizon-world/src/level/block_entity_neighbors.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `894a3ecabdcb01c15952b8249ccb515210d5b06d`
3. **Size:** 640 bytes
4. **Coverage:** 1–18 EOF (18 logical lines); full source read.
5. **Purpose:** Defines an optional observer interface for block-entity neighbor notifications and weak-change propagation.
6. **Dependencies / cross-references:** BlockPos/BlockStateId; level comparator/neighbor walk; block_entity_neighbor_tests.rs.
7. **Implementation / logic:** Default observer is no-op and weak-change predicate false; extension is notified after vanilla comparator processing by the caller.
8. **Findings:** The trait is only an extension point; actual notification walk and loaded-cell policy are defined elsewhere.
9. **RustChunk relevance:** Comparator and redstone neighbor updates matter; external observer API is optional.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** Derive vanilla behavior from 1.20.1 and expose an observer only if RustChunk needs this extension.
12. **Follow-up checks:** Trace callers and test notification order, weak propagation, unloaded cells and no-subscriber behavior.
13. **RustChunk implementation mapping:** Optional hook beside the target neighbor invalidation kernel.
14. **Evidence required before adoption:** Target comparator/redstone tests and call-site trace; license review before reuse.
15. **Completion state:** COMPLETE_STATIC

## 0922 — `crates/horizon-world/src/level/block_maps.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4fefdcfe6deb249d2e4d933a9e06976c97e950ab`
3. **Size:** 12,662 bytes
4. **Coverage:** 1–309 EOF (309 logical lines); full source read.
5. **Purpose:** Implements NeoForge block data maps for flammability, oxidation, waxing and derived scrape/unwax relations.
6. **Dependencies / cross-references:** Behaviours; block registry/state/rank; serde_json; Arc/RwLock; NeoForge data-map identifiers.
7. **Implementation / logic:** Decodes maps, chooses inverse predecessor by lowest registry rank, removes inverse cycles and swaps immutable map snapshots on reload.
8. **Findings:** Explicit NeoForge extension, outside strict Vanilla 1.20.1. Tie-break is a local choice and may differ from NeoForge iteration.
9. **RustChunk relevance:** Some Vanilla fire/copper behavior matters, but the mod data-map API is not baseline.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Version-specific, Optional-future, Reference; **Reason:** Test-only or NeoForge-only content is outside the strict Vanilla 1.20.1 first milestone; retain at most regression scenarios or future-extension notes.
11. **Target-version implications:** Use 1.20.1 vanilla registry/tag data; mod support requires separate scope authorization.
12. **Follow-up checks:** Verify only Vanilla fire, copper oxidation, scraping and waxing behavior for this milestone.
13. **RustChunk implementation mapping:** No first-milestone implementation; optional future mod-extension reference.
14. **Evidence required before adoption:** Target Vanilla fire/copper/wax tests; future extension needs separate approval and deterministic inverse/cycle tests.
15. **Completion state:** COMPLETE_STATIC

## 0923 — `crates/horizon-world/src/level/block_maps_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `42ca00987e8e0fddca031c5d425b01d77fdf6edc`
3. **Size:** 5,843 bytes
4. **Coverage:** 1–139 EOF (139 logical lines); full source read.
5. **Purpose:** Fixture tests exercise NeoForge block maps for fire, copper weathering/lightning, waxing/scraping and reload removal.
6. **Dependencies / cross-references:** block_maps.rs; Behaviours; shared World fixture; block registry; ticks; serde_json fixtures.
7. **Implementation / logic:** Installs map snapshot, checks fire/copper/waxing effects and state-property preservation, then uninstalls via RAII and rechecks vanilla answers.
8. **Findings:** Tests concern a mod extension rather than strict Vanilla baseline. Static inspection only; no tests run.
9. **RustChunk relevance:** Potential regression scenarios only if a separate mod/data-map layer is authorized.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only, Optional-future; **Reason:** Test-only or NeoForge-only content is outside the strict Vanilla 1.20.1 first milestone; retain at most regression scenarios or future-extension notes.
11. **Target-version implications:** Keep NeoForge assertions outside strict 1.20.1 target.
12. **Follow-up checks:** Optional future mod-extension test scenarios only.
13. **RustChunk implementation mapping:** Separate authorization and isolated RustChunk fixtures; do not claim upstream tests passed.
14. **Evidence required before adoption:** No adoption is proposed for this test-only, NeoForge-specific source. If its scenarios are later reused as independent regression cases, first derive Vanilla 1.20.1 expectations, remove NeoForge-only fixtures, verify fixture isolation, and execute the corresponding RustChunk tests; reading this upstream test file is not execution evidence.
15. **Completion state:** COMPLETE_STATIC

## 0924 — `crates/horizon-world/src/level/bonemeal.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `00f93008280f67c8c98b6603609320dddf191092`
3. **Size:** 53,700 bytes
4. **Coverage:** 1–400, 401–800, 801–1000, 1001–1200, 1201–1325 EOF; five consecutive non-overlapping chunks, no more than 400 logical lines each.
5. **Purpose:** Implements bone-meal validation, success probabilities, plant/crop growth, water-plant behavior and feature/template placement helpers.
6. **Dependencies / cross-references:** Level Sim/Behaviours; block classes/properties; RNG; fluids; feature registry/world; tags; structure processors.
7. **Implementation / logic:** Dispatches mod and native bonemeal targets, separates validity from success, preserves per-kind probability/RNG order and handles growth for crops, trees, fungi, grasses, vines, aquatic plants, dripleaf and lichen; also includes feature/template helpers.
8. **Findings:** Complete source is 53,700 bytes and 1,325 logical lines, not 925. Earlier exploratory fetch stopped at requested line 925 and was wrongly treated as EOF; this re-review reached line 1325 before writing any Ledger record. Includes post-1.20.1 plants such as pitcher crop and dry grasses.
9. **RustChunk relevance:** Bone-meal and plant growth are recognizable Vanilla systems; this broad source is a behavior reference only.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** Map retained blocks/features/tags against 1.20.1; exclude post-target classes and preserve target RNG order.
12. **Follow-up checks:** Verify target block-kind list, probabilities, RNG draws, brightness/build-height, feature placement, aquatic plant placement and state preservation.
13. **RustChunk implementation mapping:** Candidate BoneMeal/BonemealableBlock subsystem with version-pinned block-kind table and feature-world adapter.
14. **Evidence required before adoption:** 1.20.1 block/tag/feature mapping, seeded RNG tests, fixtures for each growth family/feature failure and license review.
15. **Completion state:** COMPLETE_STATIC

## 0925 — `crates/horizon-world/src/level/buckets.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `1698e35c1314c1abbc89ac0c538105d317bd4253`
3. **Size:** 20,210 bytes
4. **Coverage:** 1–400, 401–494 EOF; consecutive non-overlapping chunks, no more than 400 logical lines each.
5. **Purpose:** Implements bucket pickup/empty for fluids, waterlogged blocks, powder snow and mob buckets, plus planned fluid writes for mod containers.
6. **Dependencies / cross-references:** Level simulation; block classes/interfaces; FluidKind/FluidState; fluid tick scheduler; events/sounds; block destruction; NeoForge hooks.
7. **Implementation / logic:** Selects bucket result from block/fluid state; plans pour/drain/fill/hiss before applying; FluidWrite records intent. Apply stage mutates blocks, schedules fluid ticks, handles dousing, particles, sounds and game events.
8. **Findings:** Plan/apply supports external transactions; water/lava basics are relevant but mod fluids, later buckets and NeoForge hooks are version/extension-specific. Event ordering is observable.
9. **RustChunk relevance:** Water/lava buckets are core world mechanics.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior or infrastructure concept is relevant, but Starling 26.3 APIs/data require explicit 1.20.1 parity checks before adaptation.
11. **Target-version implications:** Implement only 1.20.1 Vanilla fluid/bucket contract and filter mod/post-target branches.
12. **Follow-up checks:** Compare pickup, flowing/source conversion, waterlogging, container placement, replacement/drop order, evaporation, failed writes and sound/event/tick order.
13. **RustChunk implementation mapping:** Candidate Fluid/Bucket interaction subsystem; retain plan/apply only if a real RustChunk transaction needs it.
14. **Evidence required before adoption:** Target tests for source/flowing pickup, waterlogging, pour/containers/evaporation, replacement, drops, failure and event ordering; license review.
15. **Completion state:** COMPLETE_STATIC

## 0926 — `crates/horizon-world/src/level/cake_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ca5b844aafd3591a37dc565b91beaefadc823e16`
3. **Size:** 2,323 bytes
4. **Coverage:** 1–EOF; entire source read.
5. **Purpose:** Provides fixture tests for cake item interaction, eating slices, candle-on-cake placement/removal and item-use fallback behavior.
6. **Dependencies / cross-references:** Sibling cake interaction handlers in interact.rs, Level TestLevel fixture, item-use pipeline, candle/candle-cake block states and resource-backed registry.
7. **Implementation / logic:** Tests cake placement/eating and interaction fallthrough: an empty-hand server interaction eats a slice; a candle on an uneaten cake converts it to the matching candle-cake state; other item/block combinations pass or use the expected fallback.
8. **Findings:** This is regression-test code only. It validates interaction branch selection and state transitions, but the fixture may skip when prepared resources are unavailable. No test was run.
9. **RustChunk relevance:** Cake and candle interactions are Vanilla 1.20.1 behavior; the scenarios are useful as target regression tests.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only; **Reason:** This source is a test/fixture module or a later-version/optional feature outside the strict Vanilla 1.20.1 first milestone.
11. **Target-version implications:** The interaction rules exist in the target, but replace Starling's fixture and compare the precise 1.20.1 interaction result and candle state rules.
12. **Follow-up checks:** Trace 1.20.1 CakeBlock.use and candle placement/removal; reproduce empty-hand, held-item, already-eaten and state update cases in RustChunk tests.
13. **RustChunk implementation mapping:** Candidate CakeBlock interaction regression scenarios only; not runtime code.
14. **Evidence required before adoption:** Executable RustChunk 1.20.1 fixture tests asserting returned interaction result, cake bites, candle-cake mapping and item fallback; no upstream test pass is claimed.
15. **Completion state:** COMPLETE_STATIC

## 0927 — `crates/horizon-world/src/level/creaking.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `72ece80f60d78f6655178bab316667ffe9ca9201`
3. **Size:** 3,297 bytes
4. **Coverage:** 1–EOF; entire source read.
5. **Purpose:** Implements Creaking Heart block-state updates based on matching pale-oak log connections and the overworld daytime activity window.
6. **Dependencies / cross-references:** Level access and block-state APIs, pale-oak log/tag lookup, creaking heart properties, world day time and block-entity/client-side hooks.
7. **Implementation / logic:** Determines whether the heart is rooted by checking aligned matching logs, derives active/dormant state from root status and day time, and dispatches protector/block-entity or client-particle behavior through neighboring systems.
8. **Findings:** The creaking/pale-oak mechanic postdates Minecraft 1.20.1. The block-state logic is compact but belongs to a later content family; client protector/particles are not implemented by this file alone.
9. **RustChunk relevance:** No baseline relevance to a vanilla 1.20.1 playable milestone; retain only as a possible later-version reference.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Version-specific, Optional-future, Reference; **Reason:** This source is a test/fixture module or a later-version/optional feature outside the strict Vanilla 1.20.1 first milestone.
11. **Target-version implications:** Exclude Creaking Heart, pale-oak and related 1.21+ content from the 1.20.1 registry and behavior set.
12. **Follow-up checks:** No first-milestone follow-up. Revisit only if the target version is explicitly advanced and its block/entity dependencies are scoped.
13. **RustChunk implementation mapping:** No baseline pillar mapping; optional future later-version content only.
14. **Evidence required before adoption:** A separately approved target-version change and a complete later-version block/entity/resource parity plan before any adoption.
15. **Completion state:** COMPLETE_STATIC

## 0928 — `crates/horizon-world/src/level/data/cache.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e94d1fbe99c97ceb90da59a45c803ee03a6e2668`
3. **Size:** 42,756 bytes
4. **Coverage:** 1–400, 401–800, 801–1175 EOF; three consecutive, non-overlapping chunks of at most 400 logical lines.
5. **Purpose:** Caches resolved block behavior tables and the block-state registry as disposable, versioned compressed snapshots in a game-owned cache directory.
6. **Dependencies / cross-references:** Behaviours, BlockRegistry, block facts/behavior/tag/collision resources, fluid tag definitions, VoxelShape serialization, postcard, LZ4, SHA-256, filesystem atomic rename and build fingerprint from build.rs.
7. **Implementation / logic:** Fingerprints resolver build identity, source resources and registry states; serializes tags/facts/shapes/block/item metadata; validates magic/version/fingerprint/checksum and decoded-size bounds before restore. Snapshots are compressed, written to a unique temporary file, fsynced and renamed. Cache miss/corruption/version mismatch falls back to normal source loading. Registry snapshots have a separate key/file.
8. **Findings:** The cache is explicitly non-authoritative; source resources remain the truth. Length/mtime stamps memoize content digests, while the fingerprint includes registry state names/properties/default IDs. Restoration checks class, direction, kind, shape, fluid and block/item indexes. Some mod-fluid identity is reconstructed from block names. Test fixtures require 26.3 prepared resources and tests were not run.
9. **RustChunk relevance:** A cache may shorten startup and reduce repeated parsing on Android, but it is an optimization, not a correctness dependency for the first playable milestone.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, Optional-future, License-review-required; **Reason:** The behavior is relevant or structurally useful, but Starling 26.3 APIs/content must be checked and adapted to Minecraft 1.20.1 before reuse.
11. **Target-version implications:** Regenerate the cached schema solely from the 1.20.1 registry and resources. Do not share cache files between target versions or source builds; retain fallback-to-source behavior.
12. **Follow-up checks:** Benchmark cold/warm startup and memory on the Galaxy A22; test same-length source rewrites, resource stamp edge cases, corrupted/truncated/oversized payloads, failed rename, wrong build fingerprint, registry reordering and mod-fluid restoration.
13. **RustChunk implementation mapping:** Optional ResourceLoader/BlockRegistry snapshot cache, behind the canonical 1.20.1 source loader.
14. **Evidence required before adoption:** 1.20.1 schema parity, corruption/security tests, atomic-write failure tests, build/resource invalidation tests and measured Android benefit; review source license before copying.
15. **Completion state:** COMPLETE_STATIC

## 0929 — `crates/horizon-world/src/level/falling.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9fa45c6efc9d45e0ad057103ba3bb726c022004e`
3. **Size:** 5,379 bytes
4. **Coverage:** 1–EOF; entire source read.
5. **Purpose:** Implements falling-block landing outcomes, waterlogged placement, concrete-powder solidification and pointed-dripstone fall/impact behavior.
6. **Dependencies / cross-references:** Level mutation and block-state APIs, replaceability/survival queries, moving piston state, fluids, scheduled ticks, falling entity data and entity damage.
7. **Implementation / logic:** Landing returns Placed, Broken or Continue. Placement distinguishes moving-piston/replacement cases, survival, waterlogging and liquid contact; concrete powder may convert on landing. Dripstone descent walks connected segments and applies fall-distance damage/landing outcomes.
8. **Findings:** Placement, drops, water fluid preservation, update flags and entity damage order are observable. Some classes/branches in the 26.3 snapshot are later-version-specific; the target list and exact conditions must be filtered.
9. **RustChunk relevance:** Falling blocks, anvils, concrete powder and dripstone behavior are core Vanilla world simulation.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior is relevant or structurally useful, but Starling 26.3 APIs/content must be checked and adapted to Minecraft 1.20.1 before reuse.
11. **Target-version implications:** Rebuild against 1.20.1 FallingBlockEntity and DripstoneBlock rules; exclude post-target block families and confirm landing flags.
12. **Follow-up checks:** Compare 1.20.1 landing replaceability, waterlogging, moving piston behavior, concrete conversion, anvil damage and dripstone distance/damage.
13. **RustChunk implementation mapping:** Candidate FallingBlock landing resolver and pointed-dripstone impact subsystem.
14. **Evidence required before adoption:** Target-version tests for place/break/continue, wet blocks, concrete conversion, collision, entity damage and exact block update/drop order; license review.
15. **Completion state:** COMPLETE_STATIC

## 0930 — `crates/horizon-world/src/level/feature_world.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4071bbedb480cd50e7d7ce48cfee50c3680f0b14`
3. **Size:** 14,557 bytes
4. **Coverage:** 1–400, 401–410 EOF; two consecutive, non-overlapping chunks.
5. **Purpose:** Adapts the live level to world-generation feature/placement interfaces, supplying block, fluid, entity, block-entity, tag, collision and structure-placement operations.
6. **Dependencies / cross-references:** LevelAccess/Sim, FeatureWorld and PlacementContext traits, Worldgen GeneratorData/LiveFeatures, block registry, fluid definitions, block entities, entity NBT and level RNG.
7. **Implementation / logic:** Implements feature reads/writes and contextual placement: ordinary versus chunk/raw block sets, update flags, shape and neighbor updates, block entities, entities, fluid states, biome/seed/tag access and placement bounds. Random helpers isolate a copied level RNG and restore the advanced state after feature use.
8. **Findings:** The adapter is a broad contract boundary; write flags, chunk bounds, RNG copy-back, block-entity creation and entity ordering must match the target feature caller. Includes tests and newer feature resources beyond 1.20.1.
9. **RustChunk relevance:** World generation is important for a complete playable world, but this adapter depends on a larger feature registry and level model.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior is relevant or structurally useful, but Starling 26.3 APIs/content must be checked and adapted to Minecraft 1.20.1 before reuse.
11. **Target-version implications:** Implement only 1.20.1 feature/placement contracts and registry resources; modern feature classes and placement metadata cannot be assumed compatible.
12. **Follow-up checks:** Trace 1.20.1 WorldGenLevel/WorldGenRegion semantics, setBlock flags, chunk bounds, random source propagation, fluid/BE handling and entity insertion order.
13. **RustChunk implementation mapping:** Candidate Worldgen FeatureWorld adapter behind the target level API.
14. **Evidence required before adoption:** Target-version placement parity tests for writes, bounds, RNG, fluids, block entities, entities and failed placement; resource-generation validation and license review.
15. **Completion state:** COMPLETE_STATIC

## 0931 — `crates/horizon-world/src/level/fertile_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5805ca3432483907553e070a313fed9ef000cf29`
3. **Size:** 7,590 bytes
4. **Coverage:** 1–EOF; entire source read.
5. **Purpose:** Tests extension answers for crop-soil fertility and farmland fluid hydration against crop growth speed and random tick moisture changes.
6. **Dependencies / cross-references:** Level TestLevel fixture, crop_growth_speed, farmland random tick, soil tags, FluidKind/FluidState, fertility and hydration callback hooks.
7. **Implementation / logic:** A test Level records which soil blocks are queried and may override fertility; it also records hydration queries and can answer for a selected fluid. Cases distinguish dry/moist farmland weighting, tagged soil from stone and lava/water at exact distances.
8. **Findings:** Test-only code. The fixture needs prepared client resources and returns early when they are absent. It tests callback observation and override precedence; reading it does not execute it.
9. **RustChunk relevance:** Crop growth and farmland hydration are 1.20.1 behavior, while the extension callback itself is optional.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only; **Reason:** This source is a test/fixture module or a later-version/optional feature outside the strict Vanilla 1.20.1 first milestone.
11. **Target-version implications:** Recreate only target-version crop growth and farmland moisture tests; do not import mod hook interfaces into the strict Vanilla core.
12. **Follow-up checks:** Test exact soil tag filtering, 3×3 farmland contribution, hydration radius/position, water versus lava and callback precedence in a RustChunk fixture.
13. **RustChunk implementation mapping:** Candidate crop/farmland regression scenarios only.
14. **Evidence required before adoption:** Executable target-version fixtures asserting crop growth values, hydration checks and callback ordering; no upstream tests are claimed as run.
15. **Completion state:** COMPLETE_STATIC

## 0932 — `crates/horizon-world/src/level/fire_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `577491323e3b41036b5e44f6775f9ab9d929a3b2`
3. **Size:** 10,422 bytes
4. **Coverage:** 1–EOF; entire source read.
5. **Purpose:** Tests level-provided answers for fire odds, face-specific ignition, fire-source persistence, lava ignition and block-caught-fire notifications.
6. **Dependencies / cross-references:** Fire simulation, lava random tick, TestLevel/World fixture, LegacyRandom, block tags, LevelEvent ordering and fire hook callbacks.
7. **Implementation / logic:** Uses long deterministic ticks to compare default flammability with level overrides, tests ignition by face and fire-source overrides, verifies lava's precise queried positions/faces for seeded branches, and checks that the caught-fire notice occurs before TNT priming.
8. **Findings:** Test-only and resource-fixture-dependent. Fixed seeds and event snapshots encode ordering details, but the fixture may skip without prepared 26.3 resources. No test execution is claimed.
9. **RustChunk relevance:** Fire and lava behavior are important Vanilla 1.20.1 mechanics; these cases can inform target regression tests.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only; **Reason:** This source is a test/fixture module or a later-version/optional feature outside the strict Vanilla 1.20.1 first milestone.
11. **Target-version implications:** Rebuild the cases against 1.20.1 fire/lava logic and tags; do not adopt the Starling extension API as a Vanilla requirement.
12. **Follow-up checks:** Compare face-specific fire odds, burn/ignite separation, infiniburn tags, lava random sampling and caught-fire-before-TNT callback order with target source.
13. **RustChunk implementation mapping:** Candidate fire/lava regression scenarios only.
14. **Evidence required before adoption:** Executable seeded RustChunk 1.20.1 tests for each override, position/face and event order; no upstream test run is claimed.
15. **Completion state:** COMPLETE_STATIC

## 0933 — `crates/horizon-world/src/level/fire_tick_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `21029a94d9369d66c45596a15cad7816e7f9e8f2`
3. **Size:** 5,447 bytes
4. **Coverage:** 1–EOF; entire source read.
5. **Purpose:** Tests fire survival, spread and burn-out behavior, including the neighbor/face query sequence and extreme odds boundaries.
6. **Dependencies / cross-references:** Fire update/tick helpers, LegacyRandom seeded source, TestLevel fixture, LevelEvent observers and block-state/tag data.
7. **Implementation / logic:** Records exact queried neighbors/faces for fire survival and spread, verifies random burn rolls per target and observer-before-replacement ordering, exercises i32 odds clamping and age-15 reevaluation beneath fire.
8. **Findings:** Test-only source with a resource-dependent fixture; static inspection cannot establish that tests ran. Query order and RNG draw count are parity requirements rather than proof of test execution.
9. **RustChunk relevance:** Fire spread is target Vanilla behavior, so assertions can guide regression coverage.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only; **Reason:** This source is a test/fixture module or a later-version/optional feature outside the strict Vanilla 1.20.1 first milestone.
11. **Target-version implications:** Recreate against 1.20.1 FireBlock/ BaseFireBlock ordering and RNG rather than importing later APIs.
12. **Follow-up checks:** Validate neighbor traversal order, per-face odds, burn roll count, overflow clamp and age-15 support check in target tests.
13. **RustChunk implementation mapping:** Candidate deterministic fire-tick tests only.
14. **Evidence required before adoption:** Seeded target-version tests covering every recorded query and event sequence; no upstream test execution is claimed.
15. **Completion state:** COMPLETE_STATIC

## 0934 — `crates/horizon-world/src/level/growth.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `42b983370e7bea0e0efe2cecf72ca9ea2680a5fe`
3. **Size:** 19,320 bytes
4. **Coverage:** 1–400, 401–527 EOF; two consecutive, non-overlapping chunks.
5. **Purpose:** Maintains live configured features and implements tree, crop-adjacent and plant-growth feature placement helpers.
6. **Dependencies / cross-references:** LiveFeatures and GeneratorData, level RNG, block growth events, sapling/stem/crop classes, structure/jigsaw helpers and feature placement adapter.
7. **Implementation / logic:** Stores immutable Arc feature snapshots behind a reloadable lock; places jigsaw/structure pieces within height/chunk bounds; selects tree variants through weighted lists; handles 2×2 sapling patterns, flower trees, feature cancellation, sapling removal/rollback and growth-stage advancement.
8. **Findings:** Weighted choices, branch ordering and RNG calls are observable. The file includes later poplar/pale-oak tree variants and newer classes; an empty weighted list deliberately consumes no random draw. Feature snapshots are swapped as a whole on reload.
9. **RustChunk relevance:** Trees and plant growth are core world generation/gameplay behavior; the registry/reload design is useful only with target feature data.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior is relevant or structurally useful, but Starling 26.3 APIs/content must be checked and adapted to Minecraft 1.20.1 before reuse.
11. **Target-version implications:** Rebuild the tree-kind table and configured-feature resources from 1.20.1; exclude later poplar/pale-oak and any 26.3-only growth hooks.
12. **Follow-up checks:** Compare 1.20.1 tree grower weights/order, 2×2 detection, random draw count, cancellable event behavior, feature-failure rollback and reload lifetime.
13. **RustChunk implementation mapping:** Candidate Growth/TreeGrower subsystem with 1.20.1-specific feature registry.
14. **Evidence required before adoption:** Target feature export, seeded golden RNG traces and tests for every sapling/crop/plant growth family, cancellation and failed placement; license review.
15. **Completion state:** COMPLETE_STATIC

## 0935 — `crates/horizon-world/src/level/growth_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e629e71b2fc8e33bf2d658b5f849a75b485b5154`
3. **Size:** 35,979 bytes
4. **Coverage:** 1–400, 401–800, 801–992 EOF; three consecutive, non-overlapping chunks.
5. **Purpose:** Supplies broad feature-fixture tests for tree, crop, flower, mushroom, aquatic plant, egg and other growth/placement scenarios.
6. **Dependencies / cross-references:** Growth runtime, prepared `block-behaviours.json`, `block-properties.nbt`, BlockRegistry/Behaviours, LiveFeatures, seeded RNG and TestLevel fixture.
7. **Implementation / logic:** Exercises tree variants and 2×2 growth, bee nest generation, feature cancellation, client prediction, mod callbacks, random-tick stage transitions, crops/flowers/mushrooms, water plants, biome freezing, structure templates and several later plant families.
8. **Findings:** Test-only fixture requiring prepared 26.3 resource files; absent resources trigger skip paths. Numerous examples are later than 1.20.1 (for example pale oak, poplar, pitcher/eyeblossom/sniffer-related cases). No tests were run.
9. **RustChunk relevance:** The scenarios identify important target growth families, but the upstream fixture and later-version cases do not belong in baseline runtime.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only; **Reason:** This source is a test/fixture module or a later-version/optional feature outside the strict Vanilla 1.20.1 first milestone.
11. **Target-version implications:** Keep only scenarios present in 1.20.1 and recreate them in RustChunk's test harness.
12. **Follow-up checks:** Separate 1.20.1 cases from post-target cases; verify fixture skip conditions, exact feature resources, seeded randomness, crop ticks and failed template placement.
13. **RustChunk implementation mapping:** Candidate target-version growth regression suite, not production code.
14. **Evidence required before adoption:** A target-filtered test inventory and executable RustChunk fixtures with real 1.20.1 feature resources; no upstream test pass is claimed.
15. **Completion state:** COMPLETE_STATIC

## 0936 — `crates/horizon-world/src/level/hooks.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ed843e6dd4b1cdc4e95c14fabda3726751721caf`
3. **Size:** 33,197 bytes
4. **Coverage:** 1–400, 401–800, 801–812 EOF; three consecutive, non-overlapping chunks.
5. **Purpose:** Dispatches level/block lifecycle handlers for neighbor changes, placement, removal side effects, indirect shape updates, player destruction and entity-inside behavior.
6. **Dependencies / cross-references:** Block class chain and LevelAccess hooks, Sim, redstone/rail/tripwire/portal/sponge/fire/piston helpers, LevelEvent, RNG, block entities and removal/drop services.
7. **Implementation / logic:** Uses class-based first-match dispatch for neighbor/on-place/removal/entity hooks. Preserves ordering among vanilla operations, mod observers, event emission, state replacement, drops, TNT priming and neighbor notifications; player_destroy includes paired door/bed/piston cleanup.
8. **Findings:** The dispatcher has broad version coverage and several modern classes (for example Creaking Heart, copper bulb/crafter, potent sulfur and sculk sensor). First matching class returns early; callback ordering and random sounds are observable. Sponge absorption uses breadth-first search bounded by 65 cells and depth 6.
9. **RustChunk relevance:** Level lifecycle dispatch and block side effects are foundational, but only the 1.20.1 class set belongs in the approved target.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior is relevant or structurally useful, but Starling 26.3 APIs/content must be checked and adapted to Minecraft 1.20.1 before reuse.
11. **Target-version implications:** Create a 1.20.1 class dispatch table and exclude all later classes. Keep Vanilla effects separate from optional mod observers.
12. **Follow-up checks:** Trace each retained 1.20.1 BlockBehaviour/Level caller, first-match chain order, player destruction ordering, sponge cap/depth, TNT and paired-block cleanup.
13. **RustChunk implementation mapping:** Candidate LevelBlockHooks dispatch layer with target-version class table.
14. **Evidence required before adoption:** Target source parity for each retained class, event/observer order tests, RNG traces, block-entity/drop semantics and source-license review.
15. **Completion state:** COMPLETE_STATIC

## 0937 — `crates/horizon-world/src/level/infiniburn_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `772a98901d495ff2195a337d893ba67546706c04`
3. **Size:** 4,177 bytes
4. **Coverage:** 1–EOF; entire source read.
5. **Purpose:** Tests dimension-owned infiniburn tags and their effect on fire persistence across different dimensions and custom/missing/refreshed tag sets.
6. **Dependencies / cross-references:** Fire source lookup, level dimension key, tag registry, TestLevel fixture and prepared block resources.
7. **Implementation / logic:** Creates Overworld/Nether/End levels, changes custom or absent infiniburn tags, checks fire persistence and refreshed tag answers. Both test functions are explicitly ignored because prepared resources are required.
8. **Findings:** Test-only and explicitly ignored resource-dependent fixture; no test was run. Useful to verify tag ownership and dimension mapping but not runtime implementation.
9. **RustChunk relevance:** Dimension fire-source tags are relevant to Vanilla, while this fixture captures a later prepared-resource integration.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only, Optional-future; **Reason:** This source is a test/fixture module or a later-version/optional feature outside the strict Vanilla 1.20.1 first milestone.
11. **Target-version implications:** Use 1.20.1 dimension/tag data and write executable target fixtures; do not count ignored tests as validation.
12. **Follow-up checks:** Check 1.20.1 infiniburn tag names and dimension tag reload, custom/missing tag behavior and whether a tag refresh invalidates resolved facts.
13. **RustChunk implementation mapping:** Candidate dimension fire-persistence test scenarios only.
14. **Evidence required before adoption:** Target resource tags and executable Overworld/Nether/End tests; no upstream test pass is claimed.
15. **Completion state:** COMPLETE_STATIC

## 0938 — `crates/horizon-world/src/level/interact.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5fc58b7b70c645433c9ae2bae777b1ab2453bfa7`
3. **Size:** 44,141 bytes
4. **Coverage:** 1–400, 401–800, 801–1113 EOF; three consecutive, non-overlapping chunks.
5. **Purpose:** Implements player block interaction dispatch, item-on-block handling, no-item fallback, container/menu actions and numerous block-specific use behaviors.
6. **Dependencies / cross-references:** PlayerContext, InteractionResult, UseBranch, ItemUse/inventory services, block classes/properties, block entities/menus, sounds/game events, level RNG and LevelAccess callbacks.
7. **Implementation / logic:** Resolves hit slots and interaction branches; handles doors/trapdoors/gates, buttons/levers, repeaters/comparators, note blocks, cake/candles, composter, berries, flower pots, beds/anchors, bells, bookshelves, pots, jukebox, dragon egg and other block interactions. Item-on-block has a saved-state no-item fallback; helpers perform state changes and event/sound emissions.
8. **Findings:** The branch order, client/server result (`Success`/`Consume`/`Pass`), swing behavior, saved original state and callback/event order are significant. Includes post-target blocks such as copper golem statue and newer content; not every branch exists in 1.20.1.
9. **RustChunk relevance:** Block interaction is core playable behavior and one of the largest behavior pillars.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior is relevant or structurally useful, but Starling 26.3 APIs/content must be checked and adapted to Minecraft 1.20.1 before reuse.
11. **Target-version implications:** Filter dispatch to the 1.20.1 block/item set and compare each retained branch to 1.20.1 use/useWithoutItem contracts.
12. **Follow-up checks:** Build a per-class interaction matrix for 1.20.1; test main/offhand, client/server, hit-slot geometry, item-first/no-item fallback, menus, state and event order.
13. **RustChunk implementation mapping:** Candidate BlockInteraction dispatcher and per-block interaction handlers.
14. **Evidence required before adoption:** Target-version interaction parity matrix and deterministic tests for each retained branch; client/server result and event-order assertions; license review.
15. **Completion state:** COMPLETE_STATIC

## 0939 — `crates/horizon-world/src/level/orientation.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `7a34fccefcd49dd0faabc5b22f467c05d1f80944`
3. **Size:** 5,422 bytes
4. **Coverage:** 1–EOF; entire source read.
5. **Purpose:** Defines a 48-value orientation context (up, front and side bias) with indexed conversion, ordered directions, random selection and transformations.
6. **Dependencies / cross-references:** Direction/Axis geometry, cross products, orientation consumers in experimental redstone propagation and random source.
7. **Implementation / logic:** Stores up/front/side-bias, resolves the orthogonal side vector, maps 48 valid combinations to/from compact indexes, exposes ordered direction lists and modifiers, and randomizes orientation with one bounded RNG draw.
8. **Findings:** It is a general value type but in this snapshot supports the experimental orientation-aware redstone path, not the standard Vanilla redstone evaluator. Side-bias and direction order must be preserved if ever used.
9. **RustChunk relevance:** Not required for standard Minecraft 1.20.1 Vanilla behavior or the first playable milestone.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Version-specific, Optional-future, Reference; **Reason:** This source is a test/fixture module or a later-version/optional feature outside the strict Vanilla 1.20.1 first milestone.
11. **Target-version implications:** Keep out of the baseline unless the project separately opts into the later experimental redstone update model.
12. **Follow-up checks:** Only revisit with an explicit experimental-redstone requirement; verify orientation enumeration/index compatibility and random draw parity.
13. **RustChunk implementation mapping:** No baseline mapping; optional future experimental-redstone context type.
14. **Evidence required before adoption:** Separate scope approval and deterministic tests for all 48 states, transforms, directions and seeded random selection.
15. **Completion state:** COMPLETE_STATIC

## 0940 — `crates/horizon-world/src/level/piston_carry_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `79ddc9eb67f5b8161f6a16ba775ea75b76bad7d9`
3. **Size:** 11,478 bytes
4. **Coverage:** 1–200, 201–352 EOF; two consecutive, non-overlapping chunks.
5. **Purpose:** Provides fixture tests for an optional mod block-entity payload being carried with blocks by moving pistons and returned/dropped correctly.
6. **Dependencies / cross-references:** Piston movement and moving-block lifecycle, LevelAccess piston-carry callbacks, block entity map fixture, slime/honey adhesion and scheduled block ticks.
7. **Implementation / logic:** Tests allowed/refused/no-answer carry responses, per-position decisions, replacement of moving blocks, power loss midway, sticky retraction and slime/honey attached blocks. Asserts payload stays single, lands once and drops once when destroyed.
8. **Findings:** Test-only and extension-specific: vanilla piston movement does not require a generic mod block entity carry hook. Prepared resource fixture may skip. Reading tests does not run the scenarios.
9. **RustChunk relevance:** Useful only if RustChunk later adds modded block-entity carriage; not required for strict Vanilla 1.20.1.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only, Optional-future; **Reason:** This source is a test/fixture module or a later-version/optional feature outside the strict Vanilla 1.20.1 first milestone.
11. **Target-version implications:** Implement vanilla piston movement without carrying arbitrary mod block-entity payloads; preserve vanilla block-entity destruction/relocation rules.
12. **Follow-up checks:** If mod support is ever approved, inspect target piston rules and run carry/no-carry/retraction/replacement/adhesion tests with isolated block entities.
13. **RustChunk implementation mapping:** Optional future piston-extension regression scenarios only.
14. **Evidence required before adoption:** Separate mod-support authorization and executable RustChunk tests proving exactly-once payload transfer/drop; no upstream tests are claimed run.
15. **Completion state:** COMPLETE_STATIC

## 0941 — `crates/horizon-world/src/level/piston_reactions.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8569e4612f1d32f64f9768f15301f2b10e05b549`
3. **Size:** 1,717 bytes
4. **Coverage:** 1–EOF; entire source read.
5. **Purpose:** Caches a block's piston push reaction in an atomic value so the resolved reaction can be shared by simulation and replay paths.
6. **Dependencies / cross-references:** PushReaction enum, AtomicU8 with Relaxed ordering, block facts, per-state reaction resolver and piston/replay consumers.
7. **Implementation / logic:** Stores an initial push reaction, can resolve/replace it from an optional callback answer, maps to/from compact integer codes, and clones by reading the current atomic value.
8. **Findings:** The atomic is a cache of a stable reaction value, not a synchronization protocol for unrelated state. Relaxed ordering is used because only the reaction scalar is shared. The extension-driven resolution is not required for a strict Vanilla-only target.
9. **RustChunk relevance:** A lightweight reaction cache may be useful if RustChunk later separates piston planning/replay threads, but it is not a first-milestone requirement.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, Optional-future, License-review-required; **Reason:** The behavior is relevant or structurally useful, but Starling 26.3 APIs/content must be checked and adapted to Minecraft 1.20.1 before reuse.
11. **Target-version implications:** Use 1.20.1 push-reaction semantics and thread model; do not add mod resolver hooks to the Vanilla baseline.
12. **Follow-up checks:** Decide whether piston evaluation crosses threads; benchmark direct recomputation versus atomic cache and test all enum mappings and concurrent reads.
13. **RustChunk implementation mapping:** Optional piston reaction cache inside a future immutable block-facts model.
14. **Evidence required before adoption:** Architecture justification, target enum mapping tests, concurrency stress tests and performance evidence; license review before source reuse.
15. **Completion state:** COMPLETE_STATIC

## 0942 — `crates/horizon-world/src/level/portal.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b388935ad4ebce4997d3abcb636a57f7d44353ef`
3. **Size:** 6,797 bytes
4. **Coverage:** 1–EOF; entire source read.
5. **Purpose:** Finds, validates and creates Nether portal shapes in a block grid.
6. **Dependencies / cross-references:** BlockState/registry, portal axis and frame checks, horizontal directions, replaceability, fluid-independent block state and neighbor/block update APIs.
7. **Implementation / logic:** Searches rectangular frame interiors, validates width 2–21 and height 3–21, counts portal blocks, tracks preferred axis and frame boundaries, and creates portal blocks with target flags. Fire inside a valid empty obsidian frame may trigger portal creation.
8. **Findings:** Frame scan order, axis fallback, maximum dimensions, state placement flags and allow-portal-spawn callback are observable. The high-level algorithm is directly relevant but must be aligned to target level/build height.
9. **RustChunk relevance:** Nether portal construction is core Vanilla behavior and required for dimension travel.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior is relevant or structurally useful, but Starling 26.3 APIs/content must be checked and adapted to Minecraft 1.20.1 before reuse.
11. **Target-version implications:** Compare exact 1.20.1 portal shape dimensions, obsidian frame rules, fire placement, axis choice and portal-spawn event.
12. **Follow-up checks:** Test minimum/maximum width/height, incomplete/obstructed frames, interior portal count, vertical axis selection and exact update flags.
13. **RustChunk implementation mapping:** Candidate PortalShape finder/creator in the level pillar.
14. **Evidence required before adoption:** 1.20.1 source parity and fixtures for valid/invalid/maximum frames, fire trigger and portal state writes; license review.
15. **Completion state:** COMPLETE_STATIC

## 0943 — `crates/horizon-world/src/level/portal_travel.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `54abdc81613a98818a8b2f5b0c39e9da844ea6de`
3. **Size:** 22,781 bytes
4. **Coverage:** 1–400, 401–628 EOF; two consecutive, non-overlapping chunks.
5. **Purpose:** Computes safe portal exit rectangles and chooses nearby portal POIs across dimension travel.
6. **Dependencies / cross-references:** PortalShape, collision/VoxelShape geometry, world border, chunk/section POI storage, JavaHashMap iteration, entity dimensions and LevelAccess.
7. **Implementation / logic:** Uses half-open world-border bounds, histogram/monotonic-stack largest-rectangle search, relative portal fractions, collision-free placement, entity-size limits and a spiral fallback. Closest portal search groups POIs by chunk/section, applies dimension-dependent radius and deterministic distance/Y tie-breaking.
8. **Findings:** Coordinate bounds, collision offsets, max entity size, chunk/section iteration order, POI hash order and tie-breaks can change destination placement. Several APIs are coupled to Starling's POI registry and level border types.
9. **RustChunk relevance:** Portal travel and safe entity placement are core dimension-travel mechanics.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior is relevant or structurally useful, but Starling 26.3 APIs/content must be checked and adapted to Minecraft 1.20.1 before reuse.
11. **Target-version implications:** Rebuild against 1.20.1 NetherPortalBlock/PortalForcer and POI contracts; verify target search radii and border/collision handling.
12. **Follow-up checks:** Compare portal scale conversion, exit rectangle, entity collision, entity >4 size fallback, nearest POI radius/order/tie-breaking and portal creation fallback.
13. **RustChunk implementation mapping:** Candidate PortalForcer/portal exit placement subsystem.
14. **Evidence required before adoption:** 1.20.1 golden-coordinate tests for varied entity sizes, borders, collision grids, missing POIs and POI tie cases; license review.
15. **Completion state:** COMPLETE_STATIC

## 0944 — `crates/horizon-world/src/level/rails.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5fa63a8e72ec9a421b267d32ef5bbfeb49200446`
3. **Size:** 28,901 bytes
4. **Coverage:** 1–400, 401–798 EOF; two consecutive, non-overlapping chunks.
5. **Purpose:** Implements rail connection/shape updates for straight, curved and sloped rails, powered-rail propagation, detector rails and tripwire hooks/wires.
6. **Dependencies / cross-references:** RailShape and block properties, block support/survival, neighbor signal and scheduled ticks, minecart entity queries, tripwire states, sound/game events and optional rail hooks.
7. **Implementation / logic:** Finds rail neighbors at same/above/below positions, removes soft connections, chooses shape based on straight/flexible rules and signal order, handles slope transitions, limits powered-rail recursion to depth 8, and calculates up to 41 tripwire segments with state/event updates.
8. **Findings:** Connection order, support reads, hook refusal behavior, neighbor updates, powered-chain recursion cap, detector-rail AABB and tripwire timer/sound RNG are parity-sensitive. Hook methods are optional extension points.
9. **RustChunk relevance:** Rails, powered rails, detector rails and tripwires are Vanilla transport/redstone behavior.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior is relevant or structurally useful, but Starling 26.3 APIs/content must be checked and adapted to Minecraft 1.20.1 before reuse.
11. **Target-version implications:** Implement the 1.20.1 rail/tripwire class set and compare state shape enum names, max range, recursion and exact update ordering.
12. **Follow-up checks:** Test straight/curve/slope connection, support loss, powered chain length, detector cart bounds, 1–41 tripwire span, hook orientation, and sound/event ordering.
13. **RustChunk implementation mapping:** Candidate rail/transport redstone subsystem.
14. **Evidence required before adoption:** 1.20.1 state/neighbor golden tests and deterministic seeded tripwire event tests; license review.
15. **Completion state:** COMPLETE_STATIC

## 0945 — `crates/horizon-world/src/level/redstone.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e2c6e23114b7657d77014222fd574e7e8222260a`
3. **Size:** 65,017 bytes
4. **Coverage:** 1–400, 401–800, 801–1200, 1201–1600, 1601–1667 EOF; five consecutive, non-overlapping chunks, each at most 400 logical lines.
5. **Purpose:** Implements Vanilla-style redstone signals and update behavior for wire, repeaters, comparators, torches, observers, plates, buttons, levers and signal consumers.
6. **Dependencies / cross-references:** SignalAccess/LevelAccess, block class/state facts, orientation queries, Java HashSet iteration reproduction, scheduled tick priorities, RNG, entity AABBs, block entities and optional redstone hooks.
7. **Implementation / logic:** Separates weak/direct signal lookup, calculates wire connection/power, reproduces seven-position Java HashSet neighbor order, handles diode/comparator inputs/output and tick priority, torch burnout history, observer pulses, pressure plates, doors/trapdoors/gates, lamps, notes, TNT/dispenser/hopper and other consumers.
8. **Findings:** Neighbor iteration, weak/direct signal distinctions, comparator side inputs, tick priority, torch-toggle history, RNG and callback order are critical. The 26.3 file contains later classes such as copper bulbs, crafter, calibrated sensors and other modern consumers; one unit test covers the reproduced hash order but was not executed.
9. **RustChunk relevance:** Redstone is a foundational Vanilla subsystem; this source offers extensive behavioral reference but not a direct target drop-in.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior is relevant or structurally useful, but Starling 26.3 APIs/content must be checked and adapted to Minecraft 1.20.1 before reuse.
11. **Target-version implications:** Build the 1.20.1 redstone class/signal set only; remove post-target consumers and verify every retained direct/weak signal path against target source.
12. **Follow-up checks:** Compare wire power and connection graph, repeater lock/delay/priority, comparator analog/item-frame input, torch burnout, observer timing, pressure plate AABB, note-block event and TNT priming.
13. **RustChunk implementation mapping:** Candidate Redstone SignalGetter plus wire/diode/consumer handlers, split into target-version modules.
14. **Evidence required before adoption:** Target-version deterministic signal network fixtures, seeded RNG traces, scheduled-tick priority tests and exact notification order; license review.
15. **Completion state:** COMPLETE_STATIC

## 0946 — `crates/horizon-world/src/level/redstone/experimental.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b7cc9d6b621be93408c936d1496d0f6474103741`
3. **Size:** 8,046 bytes
4. **Coverage:** 1–EOF; entire source read.
5. **Purpose:** Implements an experimental orientation-aware redstone-wire evaluator that computes propagation before applying state changes and neighbor notifications.
6. **Dependencies / cross-references:** Orientation/SideBias, HashMap/VecDeque, redstone signal helpers, LevelAccess, block states and direction ordering.
7. **Implementation / logic:** Runs turn-off and turn-on queues, remembers each wire's first-discovery orientation, computes final powers in a temporary evaluator, applies all changed states, then emits oriented neighbor updates.
8. **Findings:** This is an opt-in experimental algorithm, separate from the default redstone evaluator. It adds orientation-driven RNG and a different two-phase notification order; not part of standard 1.20.1 Vanilla baseline.
9. **RustChunk relevance:** Not required for the approved strict Vanilla first milestone.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Version-specific, Optional-future, Reference; **Reason:** This source is a test/fixture module or a later-version/optional feature outside the strict Vanilla 1.20.1 first milestone.
11. **Target-version implications:** Exclude unless the user separately requests an experimental redstone mode and the target version provides matching semantics.
12. **Follow-up checks:** No first-milestone follow-up; optional future work would require target-specific state/network and ordering tests.
13. **RustChunk implementation mapping:** No baseline mapping; optional future experimental redstone evaluator.
14. **Evidence required before adoption:** Separate feature authorization, deterministic orientation/queue tests and measured behavior against the target experimental toggle.
15. **Completion state:** COMPLETE_STATIC

## 0947 — `crates/horizon-world/src/level/removal.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `02972991a049af631ef9e150426a9edd9b5f6a9e`
3. **Size:** 11,334 bytes
4. **Coverage:** 1–EOF; entire source read.
5. **Purpose:** Models block-entity pre-removal side effects and item-stack spill positions/counts/motion, jukebox/lectern ejection positions and block-break XP.
6. **Dependencies / cross-references:** BlockPos, RandomSource, block/entity identifiers, container slot counts, LevelBlockEntity removal, item entity spawning, loot/XP and orb sizing.
7. **Implementation / logic:** Maps block names to no-op/content/campfire/shulker/jukebox/lectern/shrieker/beacon/creaking-heart effects. Container spills consume position RNG even for empty stacks, then split counts into 10–30 stacks with triangular velocities. Also computes jukebox/lectern positions and XP ranges for ores/sculk/spawners.
8. **Findings:** Exact side-effect category, drop order, random draw count and floating-point spill bits matter. The name table includes 26.3-era copper chests/shelves/creaking heart; remove later entries for target. Some experience outputs differ by block family and RNG.
9. **RustChunk relevance:** Block replacement, container drops and experience orbs are core Vanilla mechanics.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior is relevant or structurally useful, but Starling 26.3 APIs/content must be checked and adapted to Minecraft 1.20.1 before reuse.
11. **Target-version implications:** Rebuild the preRemove name table and loot/XP mapping for 1.20.1; do not include later shelves/copper chests/creaking heart.
12. **Follow-up checks:** Compare BlockEntity.preRemoveSideEffects, Containers.dropItemStack RNG sequence, jukebox/lectern ejection, furnace XP and all 1.20.1 ore/spawner XP ranges.
13. **RustChunk implementation mapping:** Candidate block-entity removal side effects and item-spill kernel.
14. **Evidence required before adoption:** 1.20.1 source parity and seeded tests for empty/nonempty stacks, stack splitting, position/motion bits, XP and exactly-once block entity removal; license review.
15. **Completion state:** COMPLETE_STATIC

## 0948 — `crates/horizon-world/src/level/sculk.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b5023b13323946265f777754ff3aefb4e5446451`
3. **Size:** 32,432 bytes
4. **Coverage:** 1–400, 401–800, 801–876 EOF; three consecutive, non-overlapping chunks.
5. **Purpose:** Implements sculk sensor phases, calibrated-sensor activation, shrieker/catalyst block ticks and the sculk charge-cursor spreader for sculk and sculk veins.
6. **Dependencies / cross-references:** SculkSpreader/ChargeCursor, block/fluid/tag APIs, scheduled ticks, RNG, multiface face helpers, sensor redstone neighbor updates, catalyst/shrieker block-entity callers and growth-inhibitor/sculk-replaceable tags.
7. **Implementation / logic:** Handles 30/10-tick sensor active windows and 10-tick cooldown, 90-tick shrieking, 8-tick catalyst bloom, cursor caps/charge/merge/distance and decay. Spreads/regrows veins across faces, places sculk, tests obstructed movement, chooses growth at distance and emits charge/sound/level events.
8. **Findings:** Cursor processing/merging order, random direction shuffles, charge decay, block tags, event IDs and waterlogging matter. Sensor/shrieker/catalyst entity behavior is split between this file and their block entities. The calibrated sensor and much sculk content are present in 1.20.1, but parity still required.
9. **RustChunk relevance:** Sculk mechanics and sensors are part of 1.20.1 gameplay and world behavior.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The behavior is relevant or structurally useful, but Starling 26.3 APIs/content must be checked and adapted to Minecraft 1.20.1 before reuse.
11. **Target-version implications:** Compare target SculkSpreader constants, calibrated sensor timing, tags and exact RNG algorithm against 1.20.1 source.
12. **Follow-up checks:** Test cursor max/merge/decay, distance cap, growth-inhibitor threshold, vein face order, waterlogged behavior, sensor timing and block-entity event sequence.
13. **RustChunk implementation mapping:** Candidate SculkSpreader/sensor subsystem.
14. **Evidence required before adoption:** 1.20.1 seeded spreader/cursor tests and sensor/shrieker/catalyst state/event sequence tests; license review.
15. **Completion state:** COMPLETE_STATIC

## 0949 — `crates/horizon-world/src/level/shapes.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `bee992d7aa6a82809e1636e054595d140f2f8b79`
3. **Size:** 53,134 bytes
4. **Coverage:** 1–400, 401–800, 801–1200, 1201–1401 EOF; four consecutive, non-overlapping chunks.
5. **Purpose:** Implements the central BlockBehaviour.updateShape dispatch for class chains and family helpers for connection, support, fluids, portals, walls, stairs and related shapes.
6. **Dependencies / cross-references:** Block class chain and state table, LevelAccess/Sim, block tags/properties, water/fluid schedulers, neighbor updates, RNG, portal shapes, wall/stair geometry and connection hooks.
7. **Implementation / logic:** Calls a mod pre-hook then walks each block's class chain with super-style fallback. Handles survival/removal, water ticks, connected fence/bar/pane/wall/stair/chest states, plant growth links, fire/coral, leaves, liquids, redstone wire, tripwire, portal validity and other per-class updates.
8. **Findings:** This is broad 26.3 class-table logic with many post-1.20.1 classes (creaking heart, pitcher crop, copper chest/statue, potent sulfur, shelf, dried ghast, etc.). Dispatch chain order and `None`-style super fallback are structural; individual branches need filtering and rewrite for the target class set.
9. **RustChunk relevance:** Neighbor-driven block state updates are essential to virtually every block and world interaction.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Version-specific, Reference, License-review-required; **Reason:** The overall dispatcher/schema is pinned to post-target classes and must be rebuilt around the 1.20.1 class set; retain only verified behavioral concepts.
11. **Target-version implications:** Rebuild the class chain and retained 1.20.1 behaviors from the target block registry; do not import the 26.3 enum/class list wholesale.
12. **Follow-up checks:** Construct a 1.20.1 updateShape matrix by block family, compare support/waterlogging/connection/super fallback, and cover all retained classes with fixtures.
13. **RustChunk implementation mapping:** Candidate target-version BlockBehaviour.updateShape dispatcher; new class table and branch implementation required.
14. **Evidence required before adoption:** Exhaustive 1.20.1 class coverage matrix, exact update-order/neighbor tests, seeded random tick checks and license clearance before reuse.
15. **Completion state:** COMPLETE_STATIC

## 0950 — `crates/horizon-world/src/level/shelf.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f060fa530ae6665d61a9b05d5a4989e6750c46cb`
3. **Size:** 8,291 bytes
4. **Coverage:** 1–EOF; entire source read.
5. **Purpose:** Implements the powered wooden shelf block's side-chain part and neighbor linking for chains of up to three shelves.
6. **Dependencies / cross-references:** Wooden-shelf tag and powered/side-chain/facing properties, block state changes, redstone neighbor signal and a cached neighbor-position map.
7. **Implementation / logic:** Models unconnected/right/center/left parts, reads each neighbor once, computes compatible same-facing powered chains, caps chain size at three, updates neighbor parts on powering up/down and emits activation/deactivation sounds and game events.
8. **Findings:** The shelf block/content is later than Minecraft 1.20.1 and depends on a dedicated wooden_shelves tag and side_chain property. The chain algorithm is concise but not a target baseline mechanic.
9. **RustChunk relevance:** No requirement for the 1.20.1 Vanilla first milestone.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Version-specific, Optional-future, Reference; **Reason:** This source is a test/fixture module or a later-version/optional feature outside the strict Vanilla 1.20.1 first milestone.
11. **Target-version implications:** Exclude shelf block, tag and properties from the target registry and interaction system.
12. **Follow-up checks:** No first-milestone follow-up; revisit only if target scope changes to include shelves.
13. **RustChunk implementation mapping:** No baseline mapping; optional future block-family extension.
14. **Evidence required before adoption:** Separate target-version authorization plus registry/state/interaction/resource parity if shelves are later adopted.
15. **Completion state:** COMPLETE_STATIC


## 0951 — `crates/horizon-world/src/level/signal_access.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `85816d88b87acd0a903474414aa6e12aae3fc391`
3. **Size:** 3,633 bytes
4. **Coverage:** 1–96 EOF (96 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Defines a read-only signal-query interface for block state, shulker lid state, signal-source/conductor decisions, weak/strong outputs, wire connections and block-entity signal values.
6. **Dependencies / cross-references:** `LevelAccess`, `BlockStateId`, `Direction`, `BlockPos`, and the `Signals` evaluator; a blanket implementation delegates to `LevelAccess`.
7. **Implementation / logic:** The trait separates shared signal inputs from mutable simulation, storage writes and random sources. Hook-presence queries gate optional Part callbacks; signal results are adjusted after the vanilla answer.
8. **Findings:** The abstraction is compact, but it exposes Starling/NeoForge Part hook surfaces (weak power, wire connection and signal adjustment) that are not part of the strict Vanilla target. Its read-only contract is useful independently.
9. **RustChunk relevance:** Provides a clean boundary for the 1.20.1 redstone signal evaluator without forcing it to own chunk storage.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The read-only signal boundary is reusable, while the Part hook surface and surrounding trait contract must be reconciled with the 1.20.1 Vanilla world interface.
11. **Target-version implications:** Rebuild against the 1.20.1 signal-source, conductor, weak/strong power and block-entity APIs; exclude NeoForge Part callbacks from the Vanilla baseline.
12. **Follow-up checks:** Compare 1.20.1 signal query call sites, hook invocation order, shulker/wire support reads and block-entity output semantics.
13. **RustChunk implementation mapping:** World-access interface consumed by the redstone signal-query subsystem.
14. **Evidence required before adoption:** Target-source call graph, interface mapping, redstone parity fixtures and license review.
15. **Completion state:** COMPLETE_STATIC

## 0952 — `crates/horizon-world/src/level/signals.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `95b7130d7532ae06d41b0aa2330a06b116625fd1`
3. **Size:** 1,610 bytes
4. **Coverage:** 1–45 EOF (45 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Exposes two notification helpers: notify comparators when a container changes, and perform the neighbour/shape-update half of a block write already committed to storage.
6. **Dependencies / cross-references:** `Behaviours`, `LevelAccess`, `Ticks`, block state lookup, `update_neighbour_for_output_signal`, neighbour updates, shape updates and block update flags.
7. **Implementation / logic:** `container_changed` skips air and dispatches output-signal updates for the current block. `notify_written` reads the already-written state, conditionally updates neighbours, then conditionally updates neighbour shapes with derived flags.
8. **Findings:** This is notification glue, not the storage write itself. Correct flag masking and call order are important to avoid duplicate updates or missed comparator refreshes.
9. **RustChunk relevance:** Comparator/container updates and block-write notification sequencing are part of ordinary 1.20.1 world simulation.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The responsibilities are relevant, but the flag contract and update sequence must match the 1.20.1 Level implementation.
11. **Target-version implications:** Confirm exact 1.20.1 `setBlock` flags, neighbour update order and comparator notification behavior; do not assume Starling flag values are identical.
12. **Follow-up checks:** Trace container block-entity dirty notifications, comparator updates, known-shape suppression, neighbour flags and already-written entity landing paths.
13. **RustChunk implementation mapping:** World mutation/notification boundary and comparator output-signal refresh.
14. **Evidence required before adoption:** 1.20.1 source comparison and ordered block-update/comparator regression traces.
15. **Completion state:** COMPLETE_STATIC

## 0953 — `crates/horizon-world/src/level/speleothem.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b736484454544247002b48309a42d7eaf5de1650`
3. **Size:** 14,694 bytes
4. **Coverage:** 1–387 EOF (387 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Implements pointed-dripstone and sulfur-spike growth, tip merging, stalactite/stalagmite search, fluid transfer, dripstone-to-cauldron filling and mud-to-clay conversion.
6. **Dependencies / cross-references:** Block class/tag/property tables, vertical build-height checks, fluid states, collision shapes, RNG, scheduled ticks, level events, game events and cauldron-level hooks.
7. **Implementation / logic:** Searches vertical chains with bounded step counts; random tick draws control fluid transfer and growth; water/lava probabilities differ; cauldron updates are permission-gated and emit ordered events. The sulfur-spike branch has a separate shorter growth limit.
8. **Findings:** Pointed dripstone and cauldron interaction are relevant to 1.20.1, but sulfur spikes are outside that baseline. Fluid/tag semantics, random draw order, shape-based drip-through tests and event ordering are correctness-sensitive.
9. **RustChunk relevance:** Dripstone growth, dripping fluid and cauldron behavior are Vanilla world mechanics in the target release.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The pointed-dripstone path is a useful behavioral reference, but later sulfur-spike support and Starling registry/event contracts must be removed or translated.
11. **Target-version implications:** Retain only 1.20.1 pointed-dripstone behavior; verify its exact random probabilities, search limits, cauldron behavior and water/lava rules against target sources.
12. **Follow-up checks:** Compare dripstone placement/growth, merged tips, collision column, fluid-above search, mud interaction, cauldron event IDs, tick delay and RNG consumption.
13. **RustChunk implementation mapping:** PointedDripstoneBlock and AbstractCauldronBlock simulation.
14. **Evidence required before adoption:** 1.20.1 source diff, deterministic RNG fixtures, dripstone/cauldron parity tests and license review.
15. **Completion state:** COMPLETE_STATIC

## 0954 — `crates/horizon-world/src/level/survive.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `3e7b6c7dec919e82b7f7856d9dc0d25c5cb566c8`
3. **Size:** 28,043 bytes
4. **Coverage:** 1–400, 401–650 EOF (650 logical lines); consecutive, non-overlapping ranges; full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Implements `BlockState.canSurvive` and `VegetationBlock.mayPlaceOn` dispatch across block classes, including support, attachment, light, fluid and neighbour constraints.
6. **Dependencies / cross-references:** Class-chain registry, block tags/properties, shape/sturdy-face queries, fluid state, redstone wire support, piston-head checks, vegetation support tags and Level hooks.
7. **Implementation / logic:** Class-chain dispatch preserves superclass fallback. Specialized branches cover crops, doors, rails, torches, cactus, chorus, coral, dripstone, farmland, fire, vines, sugar cane, multiface blocks and other plants. Plant placement first consults soil and plant hooks before built-in support tags.
8. **Findings:** The broad class-chain design is useful, but the table includes later blocks (for example hanging moss, leaf litter and newer vegetation classes) and NeoForge `canSustainPlant` hooks. Some support rules depend on exact target tags and shape queries; the code also deliberately preserves state-before-fluid query order in sugar-cane checks.
9. **RustChunk relevance:** Block survival and placement validation are foundational for 1.20.1 world updates, generation, player placement and neighbour changes.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The dispatch model and many Vanilla rules transfer conceptually, but the target class set, tag definitions, hook behavior and later classes must be rebuilt for 1.20.1.
11. **Target-version implications:** Reconstruct the 1.20.1 class chain and tag registry; remove post-target block branches and exclude NeoForge-only soil callbacks from strict Vanilla behavior.
12. **Follow-up checks:** Compare each retained 1.20.1 override, soil/plant decision order, sturdy-face semantics, light thresholds, fluid checks, build-height boundaries and neighbour query order.
13. **RustChunk implementation mapping:** Block survival/placement validation layer shared by block state updates and item placement.
14. **Evidence required before adoption:** 1.20.1 class/tag inventory, source-level parity review, fixture-based placement tests and license review.
15. **Completion state:** COMPLETE_STATIC

## 0955 — `crates/horizon-world/src/level/survive_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `1a739cef244995418502ca76b79ca76f46ac3848`
3. **Size:** 6,486 bytes
4. **Coverage:** 1–167 EOF (167 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Exercises soil `canSustainPlant` and plant `mayPlaceOn` precedence, including allow/deny overrides, fallback to vanilla and plant removal after support changes.
6. **Dependencies / cross-references:** In-memory `TestLevel`, prepared client resource fixture, block registry, placement context, `LevelAccess` soil/plant hooks and block survival.
7. **Implementation / logic:** The test builds a custom LevelAccess implementation that records the soil query and can override selected soil/plant answers. It checks default behavior, soil allow/deny, fallback and the soil-before-plant precedence.
8. **Findings:** The only test is fixture-dependent and specifically validates a NeoForge soil hook absent from strict Vanilla. The fixture may return early when prepared resources are unavailable; the test was read but not executed.
9. **RustChunk relevance:** Useful only as a conceptual regression scenario for support-rule ordering; the mod hook itself is not a 1.20.1 Vanilla requirement.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only, Version-specific; **Reason:** This is a NeoForge soil-hook test fixture, not runtime code, and its hook contract is outside the approved Vanilla baseline.
11. **Target-version implications:** Do not import the NeoForge callback into the Vanilla implementation; create target-native support tests if required.
12. **Follow-up checks:** If a future extension layer is authorized, separately verify hook order and ensure fixture absence is reported as skipped rather than passed.
13. **RustChunk implementation mapping:** No runtime mapping; optional conceptual test cases for block support.
14. **Evidence required before adoption:** Target-native 1.20.1 tests with explicit resource availability and expected support outcomes.
15. **Completion state:** COMPLETE_STATIC

## 0956 — `crates/horizon-world/src/level/tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2d07b5b9cf03f15c07f2e76f59ccd0e48eb79244`
3. **Size:** 161,883 bytes
4. **Coverage:** 1–200, 201–400, 401–600, 601–800, 801–1000, 1001–1200, 1201–1400, 1401–1600, 1601–1800, 1801–2000, 2001–2200, 2201–2400, 2401–2600, 2601–2800, 2801–3000, 3001–3200, 3201–3400, 3401–3600, 3601–3800, 3801–4000, 4001–4200, 4201–4400, 4401–4600, 4601–4741 EOF (4,741 logical lines); consecutive, non-overlapping ranges; full source read.
5. **Purpose:** Large in-memory world-behavior test suite covering block placement, updates, survival, scheduled ticks, fluids, interactions, pistons, redstone, block entities, random behavior and event ordering.
6. **Dependencies / cross-references:** Test fixture/resource loader, block and fluid registries, in-memory Level implementation, RNG, block behaviors, event capture and numerous nested test modules.
7. **Implementation / logic:** Tests construct compact worlds and assert block states, properties, scheduled events, random outcomes and callback traces. Many scenarios require prepared client resources; some tests skip or are explicitly ignored. The suite includes later 26.3 blocks and NeoForge extension behavior alongside Vanilla-like cases.
8. **Findings:** This is test-only code, not a gameplay dependency. Coverage is broad but tied to Starling 26.3 registries and fixture semantics; newer cases such as copper bulbs and later block families cannot be assumed to describe 1.20.1. No test was executed.
9. **RustChunk relevance:** Provides a source of candidate regression scenarios for world simulation after they are translated to 1.20.1 and separated from newer/modded behavior.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only, Version-specific; **Reason:** The file is a large upstream test suite and fixture harness, not runtime code; its cases require target-version filtering before any test reuse.
11. **Target-version implications:** Rebuild a 1.20.1-specific suite and fixture; exclude post-1.20.1 blocks and NeoForge-only expectations.
12. **Follow-up checks:** When a target harness exists, map each retained case to 1.20.1 source behavior, classify ignored/early-return fixture paths and execute tests only under an explicit test authorization.
13. **RustChunk implementation mapping:** No runtime mapping; candidate target-version world simulation regression suite.
14. **Evidence required before adoption:** Target-specific fixture manifest, Java 1.20.1 expected outcomes, explicit skipped/ignored reporting and reproducible test execution.
15. **Completion state:** COMPLETE_STATIC

## 0957 — `crates/horizon-world/src/level/tests/barrel.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `621198768d771a505d06e3e5fd6a7a825222c7ca`
3. **Size:** 1,549 bytes
4. **Coverage:** 1–44 EOF (44 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Tests barrel open/close behavior as neighbouring entities enter and leave, including lid obstruction and interaction/event behavior.
6. **Dependencies / cross-references:** Parent level test module, prepared block resources, barrel block entity state and entity/block collision setup.
7. **Implementation / logic:** Builds a fixture-backed world, observes barrel state and event effects across entity occupancy changes.
8. **Findings:** Test-only and resource-dependent; the source file does not implement barrel behavior. It must not be treated as proof that the fixture was available or that the test passed.
9. **RustChunk relevance:** Candidate regression behavior for barrel block-entity interaction and lid state.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only; **Reason:** The file is a fixture-backed regression test, not a runtime component.
11. **Target-version implications:** Confirm the exact 1.20.1 barrel and entity obstruction behavior before translating the scenario.
12. **Follow-up checks:** Recreate the test using target-version barrel resources and explicit entity collision fixtures.
13. **RustChunk implementation mapping:** No runtime mapping; optional barrel regression test.
14. **Evidence required before adoption:** Target-native fixture and observed 1.20.1 expected state/event sequence.
15. **Completion state:** COMPLETE_STATIC

## 0958 — `crates/horizon-world/src/level/tests/connections.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `07efb06c70b3dcfae9cc82c2324a279976be8cd6`
3. **Size:** 4,658 bytes
4. **Coverage:** 1–137 EOF (137 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Tests block connection decisions and ordering through connection-related Part hooks and fixture-backed block states.
6. **Dependencies / cross-references:** Parent level tests, prepared registry/resources, LevelAccess connection hooks, block tags/properties and connection-state updates.
7. **Implementation / logic:** Sets up connected block pairs, varies the candidate neighbour/connection answers and checks the resulting states and callback observations.
8. **Findings:** The scenarios primarily validate Starling/NeoForge extension hooks; they do not define an independent Vanilla subsystem. No fixture test was executed.
9. **RustChunk relevance:** Only conceptual connection-regression scenarios may help after mapping to target-native fence, wall, pane and wire rules.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only, Version-specific; **Reason:** The suite is tied to extension-hook contracts and is not runtime code.
11. **Target-version implications:** Strict Vanilla 1.20.1 must use its own neighbour/connection rules and must not import the Part hook contract.
12. **Follow-up checks:** Separate any retained Vanilla connection case from hook-only cases and compare against 1.20.1 block implementations.
13. **RustChunk implementation mapping:** No runtime mapping; optional connection regression cases only.
14. **Evidence required before adoption:** Target-source comparison and standalone 1.20.1 connection fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0959 — `crates/horizon-world/src/level/tests/fluid_tick.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `58ddc54d061a4d40e6dfb3ae3e4962f636c43367`
3. **Size:** 1,812 bytes
4. **Coverage:** 1–60 EOF (60 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Tests scheduled fluid tick behavior, including flowing-fluid progression and the relevant update/notification path.
6. **Dependencies / cross-references:** Parent level test module, prepared fluid registry/resources, Level tick scheduler, fluid state and block update hooks.
7. **Implementation / logic:** Constructs a fixture-backed fluid scenario and checks scheduled state progression and expected world changes.
8. **Findings:** Test-only and resource-dependent; the file contains no fluid runtime implementation. No tests were run.
9. **RustChunk relevance:** Candidate regression scenario for 1.20.1 water/lava scheduling and flow.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only; **Reason:** It is a test module rather than a runtime subsystem.
11. **Target-version implications:** Flow tick delay, scheduling order and fluid update expectations must be checked against the 1.20.1 implementation.
12. **Follow-up checks:** Translate into deterministic target-native water/lava tests after the fluid scheduler is implemented.
13. **RustChunk implementation mapping:** No runtime mapping; optional fluid-tick regression test.
14. **Evidence required before adoption:** Target-version fixture and expected tick/state trace.
15. **Completion state:** COMPLETE_STATIC

## 0960 — `crates/horizon-world/src/level/tests/interact.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `737124f19224c515d18d431959230c51b2be06cd`
3. **Size:** 1,728 bytes
4. **Coverage:** 1–42 EOF (42 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Tests a dragon-egg interaction/teleport scenario, including candidate destination selection and world-boundary behavior.
6. **Dependencies / cross-references:** Parent level tests, prepared block resources, dragon egg interaction callback, world bounds and RNG.
7. **Implementation / logic:** Places a dragon egg in a fixture world, invokes the interaction path and checks its resulting position/state.
8. **Findings:** Test-only and resource-dependent. Dragon-egg interaction is an established Vanilla mechanic, but this source is not its implementation and its exact test assumptions are Starling-specific.
9. **RustChunk relevance:** Candidate interaction regression scenario for the target dragon egg block.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only; **Reason:** The file is only a regression test; runtime behavior belongs to the block interaction implementation.
11. **Target-version implications:** Verify destination search, collision checks, border behavior and RNG against Minecraft 1.20.1.
12. **Follow-up checks:** Rebuild the case with a 1.20.1 fixture and verify all candidate destination rules.
13. **RustChunk implementation mapping:** No runtime mapping; optional dragon-egg interaction regression test.
14. **Evidence required before adoption:** Target-native expected destination and deterministic RNG fixture.
15. **Completion state:** COMPLETE_STATIC

## 0961 — `crates/horizon-world/src/level/tests/pistons.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a0443291434bdf4bcf10d9ffcd76f4699fa98a39`
3. **Size:** 19,042 bytes
4. **Coverage:** 1–300, 301–505 EOF (505 logical lines); consecutive, non-overlapping ranges; full source read.
5. **Purpose:** Regression tests for piston extension/retraction, moving-piston destruction and replacement, 12-block push limits, slime/honey adhesion, block-entity refusal, quasi-connectivity and event effects.
6. **Dependencies / cross-references:** Parent level test module, prepared block registry/resources, piston/moving-piston simulation, scheduled ticks, block events and world fixture.
7. **Implementation / logic:** Tests both normal block updates and player-destroy paths; distinguishes moving-piston block-entity presence, update flags, extended bases, side adhesion and source-power positions.
8. **Findings:** Primarily Vanilla-like piston coverage, but one test explicitly describes a 26.3 glazed-terracotta push-reaction behavior. All cases are tests, not implementation; fixture-dependent paths may skip. No test was executed.
9. **RustChunk relevance:** Piston mechanics are central world behavior and the scenarios can seed a target-version regression suite.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only, Version-specific; **Reason:** This is test code, and its 26.3-specific push reaction and fixture assumptions prevent direct reuse as a 1.20.1 specification.
11. **Target-version implications:** Retain only cases confirmed by 1.20.1 Vanilla; discard later push-reaction cases and compare piston block-event semantics directly.
12. **Follow-up checks:** Build target fixtures for push limit, slime/honey, block entities, quasi-connectivity, moving-piston lifecycle and player-versus-command destruction.
13. **RustChunk implementation mapping:** No runtime mapping; candidate piston regression suite.
14. **Evidence required before adoption:** 1.20.1 source trace, target expected states/events and fixture-backed test execution.
15. **Completion state:** COMPLETE_STATIC

## 0962 — `crates/horizon-world/src/level/tests/redstone.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ea57f964725f0e2ae74d834fd206e5614f917d69`
3. **Size:** 60,749 bytes
4. **Coverage:** 1–400, 401–800, 801–1200, 1201–1613 EOF (1,613 logical lines); consecutive, non-overlapping ranges; full source read.
5. **Purpose:** Broad redstone and block-behavior test suite: tripwire, observers, buttons, comparators, target blocks, torch burnout, repeaters, powered rails, lamps, hoppers, doors, dispensers, wire connections, analog outputs, fluids, falling blocks, note blocks, fences, stairs and leaves.
6. **Dependencies / cross-references:** Parent level fixture, block/fluid registry, scheduled ticks, random source, redstone signal evaluator, interaction/update hooks and in-memory world.
7. **Implementation / logic:** Tests exact timing and state transitions, connection geometry, signal strength, query ordering, tick delays, random outcomes and comparator outputs. Some tests cover copper bulbs and other content newer than 1.20.1.
8. **Findings:** High-value candidate behavioral coverage but not runtime code. Copper bulbs are post-1.20.1; newer registry rows and any fixture-only paths must be filtered. No test was executed.
9. **RustChunk relevance:** Redstone timing, signal propagation, block interactions and update ordering are major requirements for a playable Vanilla world.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only, Version-specific; **Reason:** The file is a large upstream test suite, not runtime logic, and includes post-target block families.
11. **Target-version implications:** Rebuild a 1.20.1-only suite; omit copper-bulb expectations and validate all remaining constants, state properties and event timing against target sources.
12. **Follow-up checks:** Inventory each test by block family, identify ignored/fixture skips, compare expected signal/tick values with 1.20.1 and then run only in an authorized target harness.
13. **RustChunk implementation mapping:** No runtime mapping; candidate redstone/world regression suite.
14. **Evidence required before adoption:** Target Java 1.20.1 oracle, deterministic tick/RNG fixtures and explicit executed/skipped test reporting.
15. **Completion state:** COMPLETE_STATIC

## 0963 — `crates/horizon-world/src/level/tests/removal.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9f01de70b2def00894fecadf1bd16962379994d1`
3. **Size:** 2,298 bytes
4. **Coverage:** 1–69 EOF (69 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Exercises block removal and the callback/notification path when a block is destroyed or replaced.
6. **Dependencies / cross-references:** Parent level tests, prepared block resources, removal hooks, LevelAccess and in-memory world fixture.
7. **Implementation / logic:** The test uses a fixture world to observe the removal behavior and associated state changes; it is not a removal implementation.
8. **Findings:** Fixture-dependent test-only source; no tests were run.
9. **RustChunk relevance:** Removal callback order can matter for block entities and world-state consistency.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only; **Reason:** It is a regression test rather than runtime code.
11. **Target-version implications:** Translate only after confirming 1.20.1 removal and block-entity lifecycle semantics.
12. **Follow-up checks:** Map the asserted removal sequence to target source and determine whether the fixture path is ignored or skipped.
13. **RustChunk implementation mapping:** No runtime mapping; optional removal regression test.
14. **Evidence required before adoption:** Target-native fixture and callback/event trace.
15. **Completion state:** COMPLETE_STATIC

## 0964 — `crates/horizon-world/src/level/tests/respawn_anchor.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `283c79f7dd7ba95e6d65428e1b9d5f1632de0541`
3. **Size:** 3,300 bytes
4. **Coverage:** 1–86 EOF (86 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Tests respawn-anchor charging and glowstone interaction, including charge bounds and interaction result/swing behavior.
6. **Dependencies / cross-references:** Parent level tests, prepared block resources, respawn-anchor state, item interaction and level events.
7. **Implementation / logic:** Fixture scenarios vary anchor charge and interaction conditions, then assert state and interaction outcomes.
8. **Findings:** Test-only, resource-backed source. Respawn anchors exist in 1.20.1, but the test file does not implement their behavior and was not executed.
9. **RustChunk relevance:** Candidate regression coverage for a target-version block interaction and charge state.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only; **Reason:** This is a regression test rather than a runtime dependency.
11. **Target-version implications:** Check 1.20.1 anchor charge limits, dimension restrictions, item consumption and interaction results before translating.
12. **Follow-up checks:** Build target-native cases for charging, max charge, invalid dimension and no-charge interaction.
13. **RustChunk implementation mapping:** No runtime mapping; optional respawn-anchor test.
14. **Evidence required before adoption:** Target-version source comparison and fixture-backed expected event/state trace.
15. **Completion state:** COMPLETE_STATIC

## 0965 — `crates/horizon-world/src/level/tests/state_change.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `776be293c090ef7d6f65bd80f5000437282f0a29`
3. **Size:** 8,222 bytes
4. **Coverage:** 1–211 EOF (211 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Records block-changed and block-state-change observer notifications to test when writes are reported relative to neighbour shape updates and nested writes.
6. **Dependencies / cross-references:** Parent level tests, TestLevel fixture, BlockRegistry, LevelAccess observer callbacks, block update flags and RefCell event traces.
7. **Implementation / logic:** A custom LevelAccess records state changes and fence connection state. One active test checks notification after neighbours settle and no notification for a no-op write; two nested-write tests are explicitly ignored pending prepared block-behavior resources.
8. **Findings:** The file is test-only; most nested-order coverage is ignored unless resources are prepared. It exposes an important observable ordering contract but does not prove it at runtime because no tests were run.
9. **RustChunk relevance:** Ordered state-change notifications and nested block updates are relevant to world consistency.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only; **Reason:** The source contains observer-order tests and no runtime implementation.
11. **Target-version implications:** Confirm target 1.20.1 state-change observer timing independently; do not equate an ignored test with a passing result.
12. **Follow-up checks:** Recreate active and nested-write scenarios with target resources; explicitly track ignored/fixture-unavailable cases.
13. **RustChunk implementation mapping:** No runtime mapping; optional block-update ordering regression tests.
14. **Evidence required before adoption:** Target source trace and executed nested-write tests with prepared resources.
15. **Completion state:** COMPLETE_STATIC

## 0966 — `crates/horizon-world/src/level/tests/sticky.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `086b66875f5ba405caaaf98bbebedba8e72ecabf`
3. **Size:** 15,268 bytes
4. **Coverage:** 1–400, 401–447 EOF (447 logical lines); consecutive, non-overlapping ranges; full source read.
5. **Purpose:** Tests piston adhesion overrides through a custom LevelAccess: custom sticky/slime classification, refusal pairs, piston movement and server/client replay correction.
6. **Dependencies / cross-references:** TestLevel fixture, block registry, piston resolver, LevelAccess Part callbacks, moving-piston block entities and client block-update replay.
7. **Implementation / logic:** Helper builds a powered piston and reports blocks above a pushed block after movement. Tests vanilla slime behavior plus Part-defined sticky/slime rules; ignored cases exercise client correction when extension hooks disagree with vanilla replay.
8. **Findings:** The custom Part behavior is NeoForge/extension-specific; two client replay cases are explicitly ignored and require prepared resources. No tests were executed.
9. **RustChunk relevance:** Vanilla slime/honey adhesion can inform target piston tests, but the custom extension behavior is not part of the approved Vanilla baseline.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only, Version-specific; **Reason:** This is a Part-hook test fixture, not runtime code, and its client replay cases are ignored pending resources.
11. **Target-version implications:** Keep only target-native slime/honey scenarios; exclude custom Part stickiness and verify 1.20.1 piston client replay separately.
12. **Follow-up checks:** Separate vanilla cases from extension-only cases and recreate server/client movement traces with target resources.
13. **RustChunk implementation mapping:** No runtime mapping; optional piston adhesion/client replay regression suite.
14. **Evidence required before adoption:** Target 1.20.1 expected states, server/client event trace and executed fixture tests.
15. **Completion state:** COMPLETE_STATIC

## 0967 — `crates/horizon-world/src/level/ticks.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `2e98c70a4b4e25f4b1e0af7c180df8bb31b8f123`
3. **Size:** 16,212 bytes
4. **Coverage:** 1–400, 401–420 EOF (420 logical lines); consecutive, non-overlapping ranges; full source read, including both inline test modules.
5. **Purpose:** Owns per-level scheduled block/fluid ticks, shared sub-tick ordering, random tick position generation, neighbour updater state, moving-piston tickers, piston pushes, block-event queue and worldgen tick capture.
6. **Dependencies / cross-references:** `LevelTicks`, `ChunkTicks`, block/fluid IDs, `NeighborUpdater`, piston state, `BlockEventData`, chunk registration and Java-compatible tick scheduling.
7. **Implementation / logic:** Scheduling is dropped outside registered chunks; block and fluid ticks share a monotonically wrapping sub-tick counter. A Java-style LCG produces random tick positions. Block events are FIFO with O(1) deduplication; moving-piston IDs index ticker order with scan fallback after external vector edits; worldgen captures scheduled ticks rather than applying them.
8. **Findings:** This is a core simulation state container, but Starling adds moving-piston indexing and worldgen capture details that must be compared to target behavior. Inline tests compare queue behavior to a Vec model and index lookups to a linear scan; they were read, not executed.
9. **RustChunk relevance:** Correct block/fluid tick ordering, random tick positions, piston events and neighbour updates are foundational to a functioning 1.20.1 world.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The per-level tick responsibilities are essential, but exact ordering, chunk registration, queue behavior and newer piston/worldgen optimizations require target parity.
11. **Target-version implications:** Reproduce Minecraft 1.20.1 LevelTicks scheduling/deduplication/priority/sub-tick order and Level random-position LCG; retain only target-required block entity/event state.
12. **Follow-up checks:** Compare chunk add/remove, scheduled tick order and priorities, duplicate scheduling, LCG seed/update, random coordinate masks, piston ticker order and block-event dedupe against 1.20.1.
13. **RustChunk implementation mapping:** Per-world simulation clock, scheduled block/fluid tick storage, random tick generator and block-event queue.
14. **Evidence required before adoption:** Target Java tick traces, seeded random-position fixtures, queue ordering tests, piston event tests and license review.
15. **Completion state:** COMPLETE_STATIC

## 0968 — `crates/horizon-world/src/level/timeline.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a0e11769840219abcdfe86079af5815a8983f25a`
3. **Size:** 9,413 bytes
4. **Coverage:** 1–237 EOF (237 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Implements day-timeline block behavior for eyeblossoms, turtle-egg hatch chance, sniffer-egg hatching and dried-ghast hydration; also defines deterministic section/block scan order.
6. **Dependencies / cross-references:** Dimension timeline attributes, block tags/properties, RNG, block scans, scheduled ticks, level sounds/events and entity-spawn handoff events.
7. **Implementation / logic:** Day timeline gates eyeblossom state transitions and turtle hatch probability. Nearby eyeblossoms are scanned in section x/z/y then block y/z/x order with randomized delay. Sniffer eggs crack/hatch on ticks; dried ghasts hydrate while waterlogged and schedule 5,000-tick updates.
8. **Findings:** Several branches are post-1.20.1: eyeblossoms and dried ghasts are later additions. Sniffer eggs are target-era, and turtle eggs exist in 1.20.1, but the day-timeline hatch chance is tied to newer environment attributes. The file combines distinct eras and should not be adopted as a unit.
9. **RustChunk relevance:** Sniffer-egg and turtle-egg behavior may matter to 1.20.1 world simulation; later timeline blocks do not.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** Only selected egg behavior may be useful; the newer timeline, eyeblossom and dried-ghast branches are outside the 1.20.1 baseline.
11. **Target-version implications:** Rebuild turtle-egg random tick rules and sniffer-egg tick behavior from 1.20.1; exclude eyeblossom and dried-ghast code.
12. **Follow-up checks:** Verify target turtle hatch chance/time windows, sand requirement, sniffer-egg crack delays, scan order relevance and entity spawn handoff.
13. **RustChunk implementation mapping:** Target block random/scheduled tick handlers for turtle eggs and sniffer eggs only.
14. **Evidence required before adoption:** 1.20.1 source comparison, deterministic RNG/tick fixtures and explicit exclusion of post-target blocks.
15. **Completion state:** COMPLETE_STATIC

## 0969 — `crates/horizon-world/src/liquid_collision.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `89bc88f624f449e033a1e837798ef22381d3a9d8`
3. **Size:** 2,214 bytes
4. **Coverage:** 1–63 EOF (63 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Computes contextual collision shapes for water and lava based on collision context, source-fluid state, living entity shape and the entity's ability to stand on the fluid.
6. **Dependencies / cross-references:** BlockState, CollisionContext, EntityIdentity, FluidState, VoxelShape and a caller-supplied LiquidCollisionWorld.
7. **Implementation / logic:** Non-water/lava blocks return no handler; non-source fluids and contexts without a living entity return empty shape unless the context forces fluid collision. For a candidate entity shape above the fluid, the code queries fluid above before invoking the entity standability callback.
8. **Findings:** The explicit callback order and distinction between source/flowing fluids are important. The abstraction depends on Starling's collision-context and entity-identity contracts and may be narrower than 1.20.1's native fluid collision implementation.
9. **RustChunk relevance:** Fluid collision and entity standing behavior affect movement and world interaction.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The contextual query sequence is a useful reference, but target collision-context and fluid-shape semantics must be rebuilt.
11. **Target-version implications:** Verify 1.20.1 FluidState shape and entity-specific collision behavior; do not assume this custom handler is a drop-in replacement.
12. **Follow-up checks:** Compare source/flowing water and lava, always-collide contexts, empty entity shapes, above-fluid queries and standability callback order.
13. **RustChunk implementation mapping:** Context-aware fluid collision-shape provider used by entity movement.
14. **Evidence required before adoption:** Target source trace, collision-shape parity fixtures and license review.
15. **Completion state:** COMPLETE_STATIC

## 0970 — `crates/horizon-world/src/live_attribute_updates.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `632a414385532fe13226da13d3ad77c62fba6353`
3. **Size:** 3,544 bytes
4. **Coverage:** 1–85 EOF (85 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Queries registered live-attribute values and dispatches queued attribute refresh callbacks while preserving a captured attribute map.
6. **Dependencies / cross-references:** `LiveAttributes`, attribute handles/keys, `UpdateWorld`, `ValueKind`, cursor API, attribute update dispatcher and entity world adapter.
7. **Implementation / logic:** `value` calls the virtual attributes accessor; `value_in` operates on a captured map without that accessor. Refresh iterates the captured map's update cursor, resolves each instance and dispatches callbacks, clearing the pending set only after all callbacks succeed.
8. **Findings:** The implementation is coupled to Starling's live-attribute storage and extension dispatch; it includes scale and waypoint attribute kinds not in the 1.20.1 Vanilla baseline. Callback failure intentionally leaves pending updates uncleared.
9. **RustChunk relevance:** Attribute refresh semantics are relevant, but this exact live-attribute abstraction is not required by the Vanilla-only first milestone.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Reference, Version-specific, Optional-future, License-review-required; **Reason:** The file is an extension-oriented live-attribute dispatcher with later attribute kinds, not a required 1.20.1 Vanilla subsystem.
11. **Target-version implications:** Implement the 1.20.1 AttributeMap/AttributeInstance update flow from target sources; do not import scale/waypoint or mod dispatch assumptions.
12. **Follow-up checks:** Compare target attribute update iteration, callback failure behavior, map capture and dirty-set clearing if an extension architecture is later approved.
13. **RustChunk implementation mapping:** No first-milestone runtime mapping; optional future attribute extension adapter.
14. **Evidence required before adoption:** Target attribute lifecycle trace, failure-injection tests and separate approval for any extension API.
15. **Completion state:** COMPLETE_STATIC

## 0971 — `crates/horizon-world/src/living_air.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `83e3f1a6541ed9c826ae31f29c32b30919e6f879`
3. **Size:** 6,767 bytes
4. **Coverage:** 1–179 EOF (179 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Implements relative movement input, ground-friction speed, climbable handling and airborne velocity integration for living entities.
6. **Dependencies / cross-references:** Vec3/trigonometry, MoveGate, movement support position, block friction, entity attributes/effects, gravity, chunk availability, collision and entity movement callbacks.
7. **Implementation / logic:** Input vectors normalize only above unit length and rotate using the native float-angle trig path. Ground speed uses friction-dependent scaling; climbable movement clamps horizontal/downward velocity; air travel applies levitation or gravity and drag after movement callbacks.
8. **Findings:** The file includes later movement hooks such as omnidirectional air movement, discard-friction and air-drag modifiers, alongside core movement behavior. Callback/query order and float precision are observable and must not be simplified.
9. **RustChunk relevance:** Living-entity movement is essential to playable 1.20.1 gameplay.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The movement flow is relevant, but later movement modifiers and Starling MoveGate contracts require a target-specific implementation.
11. **Target-version implications:** Reconstruct 1.20.1 travel/air movement, player flying speed, levitation, ladder/scaffolding and friction behavior; omit post-target modifiers.
12. **Follow-up checks:** Compare input normalization thresholds, trig precision, friction formula, climbable clamps, movement callback order, gravity and drag with target Java source.
13. **RustChunk implementation mapping:** LivingEntity travel/air movement and movement integration layer.
14. **Evidence required before adoption:** Target-source diff, bitwise vector fixtures, seeded movement traces and license review.
15. **Completion state:** COMPLETE_STATIC

## 0972 — `crates/horizon-world/src/living_damage.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `6e66959d7b318cea48d087ad278e41271e81111b`
3. **Size:** 29,450 bytes
4. **Coverage:** 1–400, 401–728 EOF (728 logical lines); consecutive, non-overlapping ranges; full source read, including inline damage tests.
5. **Purpose:** Applies the inner living/player damage pipeline: armor, resistance, protection enchantments, absorption, health damage, damage statistics, exhaustion and pre-damage callbacks.
6. **Dependencies / cross-references:** Combat rules, DamageWorld adapter, DamageContainer/DamageValues, damage source queries, armor/magic/absorption, player statistics, health storage and NeoForge damage reduction hooks.
7. **Implementation / logic:** Tracks each reduction in a per-hit container, supports ordered Add/Scale/AtLeast/AtMost modifiers, clamps modified reductions, captures Pre-event damage, applies absorption and then health loss. It preserves a plain-value representation for wasm-facing extension callbacks.
8. **Findings:** The reduction container and modifiers are explicitly modeled after NeoForge DamageContainer and LivingDamageEvent.Pre. The vanilla order is useful as a reference, but the exposed extension model, extra reduction categories and callback surface are not part of strict Vanilla 1.20.1. Inline tests were read, not run.
9. **RustChunk relevance:** Damage application is essential to combat and survival, but the target Vanilla pipeline must not inherit NeoForge extension semantics.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The damage algorithm contains useful sequencing evidence, but the data model and modifier/event layer are NeoForge-specific and must be replaced with a 1.20.1 Vanilla pipeline.
11. **Target-version implications:** Rebuild hurt/actuallyHurt and damage reduction order from 1.20.1; exclude NeoForge reduction modifiers, DamageContainer event state and wasm extension serialization.
12. **Follow-up checks:** Compare immunity cooldown, armor/toughness, resistance, protection enchantments, absorption, player exhaustion/stat awards, non-player absorption and callback timing with target sources.
13. **RustChunk implementation mapping:** Vanilla LivingEntity/Player damage application and damage-source integration.
14. **Evidence required before adoption:** Complete 1.20.1 method-level comparison, damage-source fixtures, numeric edge tests, event-order tests and license review.
15. **Completion state:** COMPLETE_STATIC

## 0973 — `crates/horizon-world/src/living_fall.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `df44dd9e5edcd431cca4e35358b2e4da101b3cc0`
3. **Size:** 8,040 bytes
4. **Coverage:** 1–240 EOF (240 logical lines); full source read, including inline impulse/fall tests.
5. **Purpose:** Calculates living-entity fall damage, propagates fall distance to passengers, applies fall sounds/hurt and tracks temporary fall-damage immunity after impact.
6. **Dependencies / cross-references:** Vec3, LivingFallWorld callbacks, entity safe-fall distance, damage multiplier, sounds, passenger propagation and impulse context.
7. **Implementation / logic:** Fall damage uses safe distance and multiplier with floor semantics. Passenger propagation precedes local damage; modified damage is applied before sounds and hurt. ImpulseContext stores an impact position and grace timer, and can reset on landing in liquid.
8. **Findings:** The base fall-damage sequence is a useful behavioral reference. The impulse-position/grace-time path is tied to later wind-charge/mace-style impact mechanics and is outside the 1.20.1 baseline. Inline tests cover callback order and impulse reset; they were not executed.
9. **RustChunk relevance:** Fall damage and passenger propagation are essential entity mechanics; later impact exemptions are not needed for the target baseline.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The fall-damage sequence is reusable as a reference, but the impact-position immunity state must be excluded or redesigned for 1.20.1.
11. **Target-version implications:** Rebuild 1.20.1 fall distance, safe-fall calculation, passenger propagation, sounds and damage source; omit later impact-context behavior.
12. **Follow-up checks:** Compare distance rounding, immunity, safe distance, entity multiplier, passenger order, sound thresholds and damage callback sequence.
13. **RustChunk implementation mapping:** LivingEntity fall/landing damage and passenger propagation.
14. **Evidence required before adoption:** 1.20.1 source diff, fall-distance boundary fixtures, passenger traces and license review.
15. **Completion state:** COMPLETE_STATIC

## 0974 — `crates/horizon-world/src/living_fluid.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `efde153eba5737da3059920e2948c9718262e63f`
3. **Size:** 5,314 bytes
4. **Coverage:** 1–161 EOF (161 logical lines); full source read.
5. **Purpose:** Integrates living-entity water/lava travel, fluid escape jumps, buoyancy while ridden and fluid-specific velocity updates.
6. **Dependencies / cross-references:** LivingAirWorld, MoveGate, Vec3, gravity, sprinting, water movement efficiency, Dolphin's Grace, fluid height/tags, collision and vehicle state.
7. **Implementation / logic:** Water travel adjusts slowdown/speed by movement efficiency and Dolphin's Grace, applies movement then vertical damping/gravity and wall-jump escape. Lava travel uses separate speed/damping/gravity rules. Floatable vehicles receive an upward velocity adjustment when fluid height exceeds a threshold.
8. **Findings:** The water/lava travel structure is relevant, but custom `EntityFloatable` and later attribute/tag contracts may not exist in 1.20.1. Query order and float constants affect parity.
9. **RustChunk relevance:** Water and lava movement are core survival and exploration mechanics.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** Core fluid travel is relevant, but later floatable-vehicle hooks and the exact movement contracts must be reconciled with 1.20.1.
11. **Target-version implications:** Rebuild target water/lava movement using 1.20.1 attributes/effects and entity APIs; do not import later floatable tags or callbacks without target evidence.
12. **Follow-up checks:** Compare water slowdown, sprinting, movement efficiency, Dolphin's Grace, lava fluid-height branches, gravity, escape probes and ridden buoyancy.
13. **RustChunk implementation mapping:** LivingEntity water/lava travel and fluid movement integration.
14. **Evidence required before adoption:** 1.20.1 source comparison, vector/velocity fixtures and license review.
15. **Completion state:** COMPLETE_STATIC

## 0975 — `crates/horizon-world/src/living_health.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5b071e93f931f43df4a6217f583cc063eee64063`
3. **Size:** 3,646 bytes
4. **Coverage:** 1–110 EOF (110 logical lines); full source read.
5. **Purpose:** Provides health/absorption clamping, healing and hurt/death queries plus a synchronized-float value with callback and dirty-state semantics.
6. **Dependencies / cross-references:** HealthWorld adapter, max-health/max-absorption attributes, synchronized entity data and setter callbacks.
7. **Implementation / logic:** Health storage captures the synchronized-data object before attribute lookup; absorption has a separate max attribute. Healing dispatches the normal setter only for positive health. SyncedFloat uses bit-aware equality with NaN handling and invokes the update callback before setting dirty flags.
8. **Findings:** The high-level health operations are useful references, but the synchronized-data wrapper is a narrow abstraction and Starling's attribute/data callback contract may differ from 1.20.1. Callback failure leaves the new value written without newly marking dirty.
9. **RustChunk relevance:** Health, absorption and healing are essential to living entities and player survival.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** Health semantics are relevant, but the target synchronized entity-data fields, attributes and callback behavior must be implemented from 1.20.1.
11. **Target-version implications:** Match 1.20.1 max-health and max-absorption attributes, health clamping, healing dispatch, data access and network dirty-state semantics.
12. **Follow-up checks:** Compare signed zero/NaN behavior, max attribute clamping, health data capture, healing on dead entities, absorption updates and callback failures.
13. **RustChunk implementation mapping:** LivingEntity health/absorption operations and synchronized entity data.
14. **Evidence required before adoption:** Target source diff, numeric edge fixtures, server/client synchronized-data traces and license review.
15. **Completion state:** COMPLETE_STATIC


## 0976 — `crates/horizon-world/src/living_hurt.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8c95e6c3a95557e2467a954d164bc407bd220ec4`
3. **Size:** 12,536 bytes
4. **Coverage:** 1–364 EOF (364 logical lines); full source read, matching frozen Master Register and pinned tree.
5. **Purpose:** Implements outer living-entity hurt dispatch, invulnerability cooldown, equipment/helmet blocking, post-hit state updates, damage sounds, death handling, statistics and attacker/player criteria.
6. **Dependencies / cross-references:** `living_damage::DamageContainer`, `Reduction`, `HurtWorld`, damage-source tags, synchronized hurt state, blocking equipment, entity/player services and NeoForge incoming/pre/post damage event adapters.
7. **Implementation / logic:** Applies invulnerability/death/fire-resistance guards; creates a DamageContainer; invokes incoming-damage hook; wakes sleeping entities; applies blocking/freezing/helmet logic; selects fresh versus cooldown hit; calls actual damage; updates hurt timers, mob/player state, blocked events, knockback, death/hurt sounds, last source/time, effects and criteria.
8. **Findings:** The ordering is valuable, but the source explicitly models NeoForge `LivingIncomingDamageEvent`, `LivingDamageEvent.Pre` and `LivingDamageEvent.Post`, with a NeoForge-shaped DamageContainer and post-attack invulnerability mutation. The outer method name and contracts are later than the 1.20.1 Vanilla baseline.
9. **RustChunk relevance:** The hurt/cooldown/blocking/helmet/sound sequence is essential to combat and survival, but the extension event model is not.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** Preserve only the behavioral ordering as a reference; rebuild the complete hurt pipeline from 1.20.1 Vanilla without NeoForge events or DamageContainer.
11. **Target-version implications:** Implement 1.20.1 `LivingEntity.hurt(DamageSource, float)` and player damage flow; exclude incoming/pre/post hooks, event-driven cooldown changes and newer damage tags not present in target.
12. **Follow-up checks:** Compare invulnerability checks, damage type tags, sleeping interruption, shield blocking, freezing multiplier, helmet damage, hurt cooldown, lastHurt updates, knockback, sound/death ordering and statistics.
13. **RustChunk implementation mapping:** Vanilla LivingEntity hurt/cooldown pipeline and player damage integration.
14. **Evidence required before adoption:** Complete 1.20.1 source comparison, deterministic damage/cooldown traces, shield/helmet fixtures and license review.
15. **Completion state:** COMPLETE_STATIC

## 0977 — `crates/horizon-world/src/living_landing.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `cb28df84ca899cb4d5ebddcf6d0114d62aea97a0`
3. **Size:** 2,901 bytes
4. **Coverage:** 1–69 EOF (69 logical lines); full source read.
5. **Purpose:** Coordinates fluid-interaction refresh, landing block callbacks and particles, fall-damage handling and climbable-position cleanup after entity movement.
6. **Dependencies / cross-references:** `fall_damage::FallDamageWorld`, `check_fall_damage`, `LivingLandingWorld`, block state/position, entity position, fluid state and level particle/event services.
7. **Implementation / logic:** Refreshes fluid interaction when not already in water. On server-side grounded landing with positive fall distance, calls the changed-block hook, computes floored damage power using a small epsilon and safe-fall distance, then emits landing particles only for non-air landing state. It delegates to fall-damage handling and clears last climbable position on ground.
8. **Findings:** The sequence and float/NaN handling are deliberate. Particle position may be shifted toward the landing block when the entity's current x/z block differs; particle count and speed use specific float narrowing. These details can affect parity.
9. **RustChunk relevance:** Landing effects, fluid refresh and fall damage are ordinary living-entity behavior required by 1.20.1.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The flow is relevant, but callback APIs, state capture and exact target fall/particle behavior must be compared against 1.20.1.
11. **Target-version implications:** Rebuild against 1.20.1 Entity.checkFallDamage and LivingEntity fall handling; verify server authority, fluid refresh and the target landing particle behavior.
12. **Follow-up checks:** Compare grounded/airborne cases, water state, safe-fall boundary, landing block/current block mismatch, NaN position behavior, particle count/speed and climbable cleanup.
13. **RustChunk implementation mapping:** Entity landing phase, fluid refresh, landing particles and fall-damage handoff.
14. **Evidence required before adoption:** Target-source method trace, seeded fall-distance fixtures and particle/event-order comparison.
15. **Completion state:** COMPLETE_STATIC

## 0978 — `crates/horizon-world/src/living_motion.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0708f099bab3839c7f140b2b4099c3773d70d799`
3. **Size:** 8,355 bytes
4. **Coverage:** 1–245 EOF (245 logical lines); full source read, including inline jump tests.
5. **Purpose:** Implements jump boost/power, ground jump and sprint impulse, gravity, slow-falling gravity, vertical swim impulse, default flying speed and air drag.
6. **Dependencies / cross-references:** `LivingMotionWorld`, `living_air::modified_friction`, Vec3/trigonometry, jump-strength/block attributes, effects, yaw, gravity, passenger state, movement sync and air-movement attributes.
7. **Implementation / logic:** Jump power narrows strength through f32, applies block factor and jump boost, then an adjustment hook. Ground jump clamps vertical velocity and adds a 0.2 look-direction sprint impulse. Gravity reads no-gravity and gravity attribute; slow falling caps downward gravity. Air drag combines a 0.91/0.98 base with a modifier.
8. **Findings:** Jump and gravity sequencing are useful references; `omnidirectional_air_mover`, `air_drag_modifier` and the adjustable jump-power hook are later/extension-oriented. Inline tests cover sprint impulse and float narrowing; they were read, not executed.
9. **RustChunk relevance:** Jumping, gravity, slow falling, swimming and flying speed are core movement behavior.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** Reuse the sequencing as a guide, but rebuild attributes and remove later movement modifiers using the exact 1.20.1 movement implementation.
11. **Target-version implications:** Verify 1.20.1 jump-strength sources, block jump factor, jump boost, gravity and slow-falling logic; do not assume generic gravity or air-drag attributes exist in the target.
12. **Follow-up checks:** Compare f32/f64 narrowing, jump threshold, sprint direction, nonfinite delta handling, gravity and slow-falling bounds, swim impulse and flying speed.
13. **RustChunk implementation mapping:** LivingEntity jump, gravity, swim impulse and flight movement helpers.
14. **Evidence required before adoption:** Target Java source diff, deterministic vector fixtures, float edge cases and license review.
15. **Completion state:** COMPLETE_STATIC

## 0979 — `crates/horizon-world/src/living_use_flags.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ae1ecb31ed5a10661beea44be4c3300fe6e00652`
3. **Size:** 869 bytes
4. **Coverage:** 1–26 EOF (26 logical lines); full source read.
5. **Purpose:** Reads and updates synchronized living-entity item-use and used-hand flags in one byte.
6. **Dependencies / cross-references:** `SyncedValues<u8>`, `Observer`, `DataError` and `InteractionHand`.
7. **Implementation / logic:** Uses data accessor ID 8; bit 0 indicates using an item and bit 1 selects offhand. Updates preserve unrelated bits using signed-byte bitwise operations, then write the new byte through the observer.
8. **Findings:** The bit representation is compact and likely close to Vanilla, but accessor IDs, signed conversion and observer/network dirty behavior are version- and implementation-sensitive.
9. **RustChunk relevance:** Item-use state and active hand are important to eating, blocking, charging and player animation.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The bit logic is reusable only after verifying the 1.20.1 synchronized-data accessor and update semantics.
11. **Target-version implications:** Confirm LivingEntity's 1.20.1 shared flags accessor ID, bit assignments and entity-data synchronization behavior.
12. **Follow-up checks:** Compare main/offhand selection, simultaneous flag updates, signed-byte values, observer notifications and client replication.
13. **RustChunk implementation mapping:** LivingEntity synchronized flags and active-item-use state.
14. **Evidence required before adoption:** Target source/data-accessor mapping and client/server byte synchronization tests.
15. **Completion state:** COMPLETE_STATIC

## 0980 — `crates/horizon-world/src/loot.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `9f9574e9789acd342750e36e7f302ba339357129`
3. **Size:** 158,681 bytes
4. **Coverage:** 1–400, 401–800, 801–1200, 1201–1600, 1601–2000, 2001–2400, 2401–2800, 2801–3200, 3201–3600, 3601–3693 EOF (3,693 logical lines); consecutive, non-overlapping ranges; full source read.
5. **Purpose:** Implements loot table loading and evaluation: pack overlays, table caching, item/enchantment metadata, tag and holder-set resolution, loot conditions, weighted pools/entries, nested tables, item functions, enchantment selection, stack splitting and entity/container loot generation.
6. **Dependencies / cross-references:** `fill`, `query`, `holder_sets`, `loot/tags`, `loot_conditions`, `load_resources`, `native_load_context`, `native_load_hooks`, `item_defaults`, `tag_layers`, JSON-folder/resource loading, LegacyRandom, NBT and serde_json.
7. **Implementation / logic:** Loads data-pack JSON across namespaces with overlays and a weak shared-table cache; lazily parses tables; evaluates pool rolls, weighted entries, conditions and nested tables while preserving random draw order; applies functions and enchantment selection; splits and shuffles stacks; exposes entity/container roll paths and native mod hook context.
8. **Findings:** The core loot algorithms are valuable behavioral references, but the runtime item model is explicitly component-based (`LootStack.components`, ItemDefaults, component patches), with later functions such as set_components, set_custom_model_data, book content, tooltip display and instrument components. It also embeds NeoForge load conditions, native loot table/function/condition hooks and mod-specific query contexts. This is not a compatible 1.20.1 implementation. Inline namespace/cache tests were read, not executed.
9. **RustChunk relevance:** Loot tables, entity drops, container filling, enchantment rolls, item modifiers and predicates are essential gameplay systems, but they must be implemented using the target's item/NBT and loot APIs.
10. **Decision:** **Primary:** Rewrite required; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The 26.3 component-era stack model and NeoForge extension surfaces require a target-specific rewrite; preserve only verified algorithmic behavior such as pool selection, RNG order, stack splitting and enchantment selection.
11. **Target-version implications:** Rebuild for 1.20.1 ItemStack/NBT, target loot function/condition registries, target enchantment representation and datapack loading; exclude post-target components and all NeoForge mod hooks.
12. **Follow-up checks:** Compare 1.20.1 loot function/condition inventories, pool/entry weighting, nested-table recursion, random sequence selection, luck/bonus rolls, enchantment compatibility, map search, item NBT functions, stack splitting and container slot shuffle.
13. **RustChunk implementation mapping:** New target-version LootData/LootTable evaluator, item-stack transformation layer and container/entity loot entry points.
14. **Evidence required before adoption:** Complete 1.20.1 loot codec/function/condition inventory, Java RNG traces, item NBT round-trip fixtures, datapack reload tests and license review.
15. **Completion state:** COMPLETE_STATIC

## 0981 — `crates/horizon-world/src/loot/fill.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f94541dc64be1a698555035816f14dabbbee690f`
3. **Size:** 3,348 bytes
4. **Coverage:** 1–97 EOF (97 logical lines); full source read.
5. **Purpose:** Fills a container from a loot table using a seed or supplied random source, then splits/shuffles stacks and distributes them among available empty slots.
6. **Dependencies / cross-references:** Parent LootData, ContainerLootContext, LootContext, LegacyRandom, Context::table_raw, stack splitter, shuffle and shuffle-and-split helpers.
7. **Implementation / logic:** Creates an empty slot array; rolls the table with biome/luck/entity context; shuffles available slot indices; splits large stacks; shuffles stack fragments; places them into selected slots while preserving occupied slots and advancing the same random source.
8. **Findings:** The separation between rolling, splitting and slot placement is useful. The exact RNG advancement for missing/empty tables and zero available slots is significant; the implementation depends on the newer LootData and LootStack APIs.
9. **RustChunk relevance:** Container loot generation is a core Vanilla feature for chests, barrels and other loot containers.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The algorithmic phases transfer, but the target 1.20.1 container fill call path and RNG contract must be confirmed.
11. **Target-version implications:** Rebuild against 1.20.1 LootTable.fill and ItemStack semantics; preserve the exact order of slot shuffle, stack splitting and stack shuffle only if verified.
12. **Follow-up checks:** Compare seeded fill output, occupied-slot preservation, missing table/no-draw behavior, empty table draws and slot-count boundaries.
13. **RustChunk implementation mapping:** Container loot fill and random slot distribution.
14. **Evidence required before adoption:** Java 1.20.1 seeded container loot traces and target-native stack fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0982 — `crates/horizon-world/src/loot/holder_sets.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `e3cedba4cc05ffb5bf7342a27effa5676a5e3067`
3. **Size:** 15,671 bytes
4. **Coverage:** 1–400, 401–407 EOF (407 logical lines); consecutive, non-overlapping ranges; full source read, including inline holder-set tests.
5. **Purpose:** Resolves and binds engine-owned holder-set fields in loot tables, item modifiers, predicates, enchantments and smelting recipes against item, enchantment, biome and instrument registries.
6. **Dependencies / cross-references:** LootData, PackOverlay, TagLayers, iterative loot tag resolver, `holder_set::StringLookup`, LazyJson, item/enchantment facts, biome and instrument resource loading.
7. **Implementation / logic:** Builds registry universes, sorts IDs according to registry-specific order, resolves direct IDs/tags/typed holder-set objects, walks only engine-owned structural fields (leaving opaque mod payloads untouched), snapshots rewritten tables and binds enchantment and recipe fields before publishing.
8. **Findings:** The structural walk and separation of opaque extension payloads are useful. The file also supports NeoForge typed holder-set objects and later loot function/component fields, and its instrument/biome universe assumptions must be compared to 1.20.1. Inline tests exercise resource fixtures and mod-specific holder sets; they were read, not run.
9. **RustChunk relevance:** Tag/holder-set resolution is required for loot conditions, enchantments, recipes and datapack-driven gameplay.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The holder-set resolution boundary is useful, but the target registry universe, codecs and supported structural fields must be rebuilt from 1.20.1.
11. **Target-version implications:** Verify 1.20.1 HolderSet codecs and item/enchantment/biome/instrument registry contents; exclude NeoForge-specific holder-set types and post-target component fields.
12. **Follow-up checks:** Compare registry ordering, tag expansion, missing universe errors, nested entity predicates, recipe ingredient resolution and pack overlay precedence.
13. **RustChunk implementation mapping:** Loot/recipe HolderSet binding and registry-tag resolution layer.
14. **Evidence required before adoption:** 1.20.1 codec/source comparison, registry fixtures, datapack overlay tests and license review.
15. **Completion state:** COMPLETE_STATIC

## 0983 — `crates/horizon-world/src/loot/load_resources.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `592bb1d50226dac4f15981a35e1bce81aa93ebe0`
3. **Size:** 1,997 bytes
4. **Coverage:** 1–72 EOF (72 logical lines); full source read.
5. **Purpose:** Loads JSON resource kinds from every namespace and hashes resource-file paths, sizes and modification times for cache invalidation.
6. **Dependencies / cross-references:** Parent loot module, `json_folder::namespaces/read`, enchantment-definition codec, filesystem traversal and serde_json.
7. **Implementation / logic:** Enumerates namespace directories, loads each kind, sorts files, parses JSON or specialized enchantment definitions and inserts namespaced IDs. Cache hashing recursively sorts entries and hashes path, file length and modification time.
8. **Findings:** The deterministic file ordering and resource-cache invalidation idea are useful. The actual folder loader is Starling-specific and does not reproduce Minecraft's 1.20.1 ResourceManager/datapack reload pipeline by itself.
9. **RustChunk relevance:** Loot tables, enchantments, recipes and predicates require namespaced resource loading.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The loader pattern is reusable, but source enumeration, pack precedence, codecs and cache invalidation must match the target resource manager.
11. **Target-version implications:** Implement 1.20.1 ResourceManager and datapack priority/reload semantics; verify specialized enchantment and loot JSON codecs.
12. **Follow-up checks:** Compare namespace/path ordering, duplicate resource precedence, malformed JSON handling, directory traversal and reload invalidation.
13. **RustChunk implementation mapping:** Namespaced data-pack resource loader for loot/enchantment/recipe JSON.
14. **Evidence required before adoption:** Target resource-manager source trace, datapack overlay fixtures and cache invalidation tests.
15. **Completion state:** COMPLETE_STATIC

## 0984 — `crates/horizon-world/src/loot/query.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `8adb2bf628b1cd330e750fb9e9e7e992f3b36eb1`
3. **Size:** 3,488 bytes
4. **Coverage:** 1–91 EOF (91 logical lines); full source read.
5. **Purpose:** Holds thread-local loot query parameters and implements NeoForge-specific loot-table-ID and item-ability conditions.
6. **Dependencies / cross-references:** LootStack, `UNKNOWN_LOOT_TABLE`, thread-local Rc/LootQuery, item ability default callback and native load hooks.
7. **Implementation / logic:** A shared query stores the first table ID, optional queried stack and tool; nested rolls reuse the query. Conditions recognize `neoforge:loot_table_id` and `neoforge:can_item_perform_ability`, delegating ability checks to default and mod hooks.
8. **Findings:** The conditions and ability hook are explicitly NeoForge-specific. The thread-local query ID is an extension mechanism, not a 1.20.1 Vanilla loot-context requirement.
9. **RustChunk relevance:** No direct first-milestone Vanilla dependency; query identity may be useful only if a separately approved extension layer is later built.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Reference, Version-specific, Optional-future; **Reason:** This file's behavior is defined around NeoForge loot conditions and mod ability callbacks, which are outside the Vanilla-only target.
11. **Target-version implications:** Do not register the NeoForge condition types in the 1.20.1 Vanilla loot codec.
12. **Follow-up checks:** If a mod extension is authorized later, isolate query context from the target-native LootContext and validate nested/root completion semantics.
13. **RustChunk implementation mapping:** No first-milestone runtime mapping; optional future loot extension adapter.
14. **Evidence required before adoption:** Separate extension approval and a target-independent query-context design.
15. **Completion state:** COMPLETE_STATIC

## 0985 — `crates/horizon-world/src/loot/tags.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `5f867ca66217bb46cd984a5cc5423d81c354db89`
3. **Size:** 5,801 bytes
4. **Coverage:** 1–155 EOF (155 logical lines); full source read, including inline tag traversal tests.
5. **Purpose:** Provides an engine-owned tag-read interface for loot extension code and resolves nested tag membership iteratively.
6. **Dependencies / cross-references:** LootData, TagLayers, registry/tag maps, HashSet/HashMap and tag membership consumers.
7. **Implementation / logic:** Expands nested tags using explicit Enter/Exit steps, builds each subtag once, preserves resolved order and deduplicates members; a cycle returns an empty result. Test-only step budget prevents exponential repeated traversal in regression tests.
8. **Findings:** Iterative graph traversal and deterministic deduplication are useful. The resolver delegates semantics to TagLayers, including layered/removal behavior that must be checked against 1.20.1; the LootTags trait itself exists to expose tags to mods.
9. **RustChunk relevance:** Tag expansion underpins loot conditions, item/enchantment sets and datapack-driven block/item behavior.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The iterative traversal is a useful implementation pattern, but tag layering and removal semantics must match the 1.20.1 tag loader.
11. **Target-version implications:** Rebuild from 1.20.1 TagLoader semantics; exclude the mod-facing LootTags API unless an extension layer is separately approved.
12. **Follow-up checks:** Verify replace/append/nested tag behavior, cycle handling, duplicates, ordering and whether the target supports the same removal directives.
13. **RustChunk implementation mapping:** Registry tag graph expansion and membership lookup.
14. **Evidence required before adoption:** 1.20.1 TagLoader source comparison, cyclic/nested tag fixtures and license review.
15. **Completion state:** COMPLETE_STATIC

## 0986 — `crates/horizon-world/src/loot_conditions.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `ca44e1c4a4eb62129a409ab30d8d35233c7ff515`
3. **Size:** 579 bytes
4. **Coverage:** 1–13 EOF (13 logical lines); full source read.
5. **Purpose:** Applies resource-pack overlays for one JSON kind and filters resources through captured load conditions.
6. **Dependencies / cross-references:** PackOverlay, LoadConditions, serde_json, resource IDs and HashMap.
7. **Implementation / logic:** For each overlay ID, selects the top pack's file, parses JSON, replaces the lower resource, then retains only IDs whose load conditions allow the resource.
8. **Findings:** The overlay replacement shape is understandable, but `LoadConditions` and per-pack conditional resource activation are mod/NeoForge-oriented and not part of the strict 1.20.1 Vanilla data-pack contract.
9. **RustChunk relevance:** Ordinary datapack resource precedence is needed, but this conditional filter is not.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Reference, Version-specific, Optional-future; **Reason:** The file implements a mod-package condition layer rather than Vanilla datapack loading.
11. **Target-version implications:** Use 1.20.1 ResourceManager and datapack priority rules; do not apply NeoForge LoadConditions.
12. **Follow-up checks:** Compare top-pack replacement and invalid JSON handling only if extracting the generic overlay idea.
13. **RustChunk implementation mapping:** No runtime mapping for the Vanilla baseline.
14. **Evidence required before adoption:** Target ResourceManager precedence tests and separate extension approval for conditional mod packs.
15. **Completion state:** COMPLETE_STATIC

## 0987 — `crates/horizon-world/src/loot_fill_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `177c1c8a6043f7efff2b2fa8838061b5992f22fd`
3. **Size:** 6,854 bytes
4. **Coverage:** 1–210 EOF (210 logical lines); full source read.
5. **Purpose:** Tests container loot fill, slot shuffle, stack splitting, random advancement, missing/empty table behavior and entity/luck context.
6. **Dependencies / cross-references:** LootData, ContainerLootContext, LegacyRandom, temporary filesystem fixtures, item defaults and loot table loader.
7. **Implementation / logic:** Builds temporary data-pack resources, records expected seeded slot output and subsequent RNG draws, checks occupied-slot preservation, zero slots, missing tables, empty rolls and context-dependent bonus rolls.
8. **Findings:** This is a self-contained test fixture rather than runtime code. Its recorded RNG values are useful candidate parity cases, but the tests were read and not executed.
9. **RustChunk relevance:** Container fill and stack distribution are important to 1.20.1 loot behavior.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only; **Reason:** The file is test code; its scenarios can be translated into a target-native suite later.
11. **Target-version implications:** Expected outputs must be verified against 1.20.1 loot functions, item stack sizes and random source behavior.
12. **Follow-up checks:** Recreate each scenario using target resources and explicitly report test execution, skips and fixture failures.
13. **RustChunk implementation mapping:** No runtime mapping; candidate container-loot regression tests.
14. **Evidence required before adoption:** 1.20.1 Java oracle, deterministic RNG fixtures and executed target-native tests.
15. **Completion state:** COMPLETE_STATIC

## 0988 — `crates/horizon-world/src/loot_query.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `254d6a1d10007c432dbe97a166f599338a8171e4`
3. **Size:** 3,004 bytes
4. **Coverage:** 1–94 EOF (94 logical lines); full source read, including test-module declaration.
5. **Purpose:** Provides LootContext construction for extension callbacks and the general loot-table roll/inline-root entry points.
6. **Dependencies / cross-references:** LootData, Context, LootContext, LootQuery, LootStack, LegacyRandom, biome/open-water parameters and native load hooks.
7. **Implementation / logic:** Builds a native callback context lazily, drawing a seed only when needed; copies query ID/stack/tool, entity/damage/player, luck, biome and place. `roll` and `roll_inline` evaluate a table/root, split stacks, finish the shared query and advance the caller's random source.
8. **Findings:** The roll entry points are core behavior, but the query context and native callback payload are extension-oriented. Random advancement and root/nested completion order are important.
9. **RustChunk relevance:** LootTable roll entry points and context propagation are required for entity and world loot.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** Retain the roll/context sequencing as a reference while rebuilding the target 1.20.1 LootContext and removing NeoForge callback plumbing.
11. **Target-version implications:** Match 1.20.1 LootContext parameters, random sequence selection, entity/biome/fishing context and nested table semantics.
12. **Follow-up checks:** Compare empty/missing table behavior, random source cloning/copy-back, context propagation, nested rolls and root completion against 1.20.1.
13. **RustChunk implementation mapping:** Target LootTable roll entry points and LootContext construction.
14. **Evidence required before adoption:** Target Java source trace, seeded roll fixtures, context propagation tests and license review.
15. **Completion state:** COMPLETE_STATIC

## 0989 — `crates/horizon-world/src/loot_query_tests.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `a8aa879a6cdf128ac5d726157c1495352cc63565`
3. **Size:** 7,606 bytes
4. **Coverage:** 1–193 EOF (193 logical lines); full source read.
5. **Purpose:** Tests queried loot-table ID first-wins behavior, nested/inline roots, mod item-ability callbacks and query context propagation.
6. **Dependencies / cross-references:** loot_query module, LootData fixture, LootQuery, LegacyRandom, native_load_hooks test installer and optional prepared resources.
7. **Implementation / logic:** Builds in-memory loot tables and checks root ID completion, nested table behavior, unknown-table fallback, tool/ability callback observations and a prepared-resource tag/ability test.
8. **Findings:** Most tests exercise NeoForge-specific conditions and mod ability hooks; one test is explicitly ignored pending prepared resources. No tests were executed.
9. **RustChunk relevance:** Only the generic nested/root context scenarios may inspire target-native loot tests.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only, Version-specific; **Reason:** The test module validates mod-specific query/ability hooks, not a required Vanilla runtime contract.
11. **Target-version implications:** Do not import NeoForge condition expectations into the 1.20.1 Vanilla loot test suite.
12. **Follow-up checks:** Extract only generic nested table cases and rebuild them against the target LootContext.
13. **RustChunk implementation mapping:** No runtime mapping; optional target loot-query regression cases.
14. **Evidence required before adoption:** Target-native loot fixtures and explicit executed/ignored/skipped reporting.
15. **Completion state:** COMPLETE_STATIC

## 0990 — `crates/horizon-world/src/move_gate.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `0b710a4d0e7c5dc5ed7c12c8eb3847710d018bae`
3. **Size:** 3,790 bytes
4. **Coverage:** 1–103 EOF (103 logical lines); full source read.
5. **Purpose:** Carries one physical entity-move invocation's cause, requested delta and mod-hook decision (run with replacement delta or skip).
6. **Dependencies / cross-references:** `entity_move::MoverType`, Vec3 and client-side movement gate/collision integration.
7. **Implementation / logic:** Creates a pending gate, arms it with mover cause and requested vector, records replacement/skip decisions, reports whether movement was overridden and exposes the final delta.
8. **Findings:** The file is explicitly a gate for the `entity_move` listener and custom client correction semantics. It is not a Vanilla entity movement requirement.
9. **RustChunk relevance:** No first-milestone Vanilla requirement; movement cancellation/replacement is an extension feature.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Reference, Version-specific, Optional-future; **Reason:** This is a mod-hook control surface and should not be placed in the Vanilla movement pipeline.
11. **Target-version implications:** Use 1.20.1 Entity.move collision and packet correction behavior without this gate.
12. **Follow-up checks:** If extensions are authorized later, review cancellation, replacement and correction semantics independently of Vanilla physics.
13. **RustChunk implementation mapping:** No first-milestone runtime mapping.
14. **Evidence required before adoption:** Separate extension approval and target-independent movement hook design.
15. **Completion state:** COMPLETE_STATIC

## 0991 — `crates/horizon-world/src/movement_emission.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `f762ced22f08f7e9cc801e16ad71758ae93e5d72`
3. **Size:** 5,607 bytes
4. **Coverage:** 1–158 EOF (158 logical lines); full source read.
5. **Purpose:** Tracks movement and flight distances and dispatches footsteps, swimming and flapping sounds/events.
6. **Dependencies / cross-references:** Vec3, BlockPos, block state/tag queries, MovementEmissionWorld, movement events, water state and entity movement distances.
7. **Implementation / logic:** Distinguishes sound/event emission modes; computes horizontal/full distance; updates movement/flight counters; selects legacy/current block positions for step sound/event; advances next-step threshold; emits swim sound/event or flapping events under the corresponding conditions.
8. **Findings:** The separation of sound and event emission and the legacy/current position ordering are useful. The exact distance accumulation and Java int-to-float narrowing affect when steps occur.
9. **RustChunk relevance:** Footsteps, swimming and flapping are core movement feedback and statistics-adjacent behavior.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The event sequencing is useful, but movement emission guards and state queries must match 1.20.1.
11. **Target-version implications:** Rebuild from 1.20.1 Entity movement emission and step/swim/flap event logic; verify the target enum and thresholds.
12. **Follow-up checks:** Compare crouch/rail/climbable/powder-snow branches, sound/event flags, position mismatch, distance accumulation, swim and flap thresholds.
13. **RustChunk implementation mapping:** Entity movement effects, footsteps, swimming and flapping event dispatch.
14. **Evidence required before adoption:** 1.20.1 source trace, deterministic movement-distance fixtures and event-order tests.
15. **Completion state:** COMPLETE_STATIC

## 0992 — `crates/horizon-world/src/movement_properties.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `b4dcfb8e2eb38fb411db68b5ebb200dc96588cca`
3. **Size:** 8,260 bytes
4. **Coverage:** 1–227 EOF (227 logical lines); full source read.
5. **Purpose:** Loads registry-bound movement coefficients and binds fence/wall/bounce/water tags into per-block movement records.
6. **Dependencies / cross-references:** DATA_VERSION, compression validation, BlockRegistry/BlockTable, BlockStateId, MovementBlockWorld, MovementTags and MovementSupport.
7. **Implementation / logic:** Validates a versioned NBT table, requires a complete coefficient definition for every registry block, binds tag memberships to a state-indexed snapshot and exposes jump/speed factor queries through a registry world adapter.
8. **Findings:** Friction, speed factor, jump factor and fence/gate identity are relevant to 1.20.1. Bounce restitution, fall-distance reduction and suppresses-bounce tags are newer generalized movement features; the table is tied to a Starling-specific DATA_VERSION and registry.
9. **RustChunk relevance:** Block friction/speed/jump factors and support classification affect entity movement.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The registry-bound snapshot pattern is useful, but the movement schema and included coefficients must be rebuilt for the 1.20.1 block registry.
11. **Target-version implications:** Retain target-supported friction/speed/jump/fence/wall/water/bubble data only; omit later restitution/fall-reduction fields unless target source proves they exist.
12. **Follow-up checks:** Compare 1.20.1 block friction/speed/jump values, tag membership, default state binding, reload snapshots and registry completeness.
13. **RustChunk implementation mapping:** Versioned block movement property table and registry-bound movement lookup.
14. **Evidence required before adoption:** Target 1.20.1 block coefficient extraction, registry validation fixtures and license review.
15. **Completion state:** COMPLETE_STATIC

## 0993 — `crates/horizon-world/src/movement_restitution.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `7006d05ccd929866ff4b2f0adb107e12e29fd432`
3. **Size:** 3,820 bytes
4. **Coverage:** 1–103 EOF (103 logical lines); full source read.
5. **Purpose:** Applies generalized post-collision restitution, combining entity bounciness, block restitution, gravity, air drag and bounce callbacks.
6. **Dependencies / cross-references:** BlockStateId, MovementProperties, RestitutionWorld, movement support position, entity velocity, effective gravity and bounce event/sync callbacks.
7. **Implementation / logic:** Reverses horizontal velocity on collision; for vertical collision below, evaluates suppression and block restitution, scales for nonliving entities, computes gravity/drag adjustment and invokes bounce callbacks before syncing position and setting velocity.
8. **Findings:** This is a generalized restitution system with entity/block bounciness, suppressing-bounce flags and callback hooks, not the 1.20.1 Vanilla slime-block path. The target uses its own block-specific landing/bounce behavior.
9. **RustChunk relevance:** Slime-block bounce is a Vanilla feature, but this generic restitution engine is not required to implement it.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Reference, Version-specific, Optional-future; **Reason:** The generalized restitution model is a later extension and should not replace target-specific 1.20.1 block bounce behavior.
11. **Target-version implications:** Implement 1.20.1 slime-block and fall-on-block behavior in its native entity/block callbacks; exclude generic restitution attributes and mod bounce hooks.
12. **Follow-up checks:** Compare 1.20.1 slime block bounce, fall-distance reset, collision side effects and entity velocity handling separately.
13. **RustChunk implementation mapping:** No first-milestone runtime mapping; target-specific bounce belongs in block/entity landing code.
14. **Evidence required before adoption:** 1.20.1 slime/fall behavior source trace and seeded collision fixtures.
15. **Completion state:** COMPLETE_STATIC

## 0994 — `crates/horizon-world/src/movement_statistics.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `39385cc18631514bdc8e8a925b34cbea34470c22`
3. **Size:** 4,514 bytes
4. **Coverage:** 1–128 EOF (128 logical lines); full source read.
5. **Purpose:** Implements ServerPlayer movement-stat selection, centimeter distance conversion and associated exhaustion.
6. **Dependencies / cross-references:** Vec3, MovementStatisticsWorld, player movement state, stat IDs and exhaustion service.
7. **Implementation / logic:** Selects swim/underwater/water/climb/sprint/crouch/walk/elytra/fly stats by movement state; reproduces Java float/double rounding and narrowing behavior; applies exhaustion rates to selected distance categories.
8. **Findings:** Exact rounding is deliberately implemented rather than using a generic round function; vertical climb stats narrow a rounded double to int with Java wrapping semantics. The packet listener/accepted movement boundary is owned by the caller.
9. **RustChunk relevance:** Player movement statistics and exhaustion are required for survival gameplay and advancement/stat tracking.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The formulas and branch order are useful, but caller authority and exact stat names must match 1.20.1.
11. **Target-version implications:** Verify 1.20.1 ServerPlayer.checkMovementStatistics, packet acceptance boundary, statistic identifiers and exhaustion rates.
12. **Follow-up checks:** Compare centimeter rounding at float boundaries, climb height conversion, swimming/underwater branches, elytra/fly thresholds and exhaustion.
13. **RustChunk implementation mapping:** ServerPlayer movement-stat and exhaustion accounting.
14. **Evidence required before adoption:** Target source diff, numeric rounding fixtures and accepted-packet movement traces.
15. **Completion state:** COMPLETE_STATIC

## 0995 — `crates/horizon-world/src/movement_support.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d42f5d00896ecfe1150a70a08ef0b95cce41e9ef`
3. **Size:** 3,597 bytes
4. **Coverage:** 1–95 EOF (95 logical lines); full source read.
5. **Purpose:** Computes support block positions and the block-derived jump/speed factors used by living-entity movement.
6. **Dependencies / cross-references:** Vec3, BlockPos, MovementBlockWorld, MovementLocation, fence/wall/fence-gate/water/bubble queries and block movement coefficients.
7. **Implementation / logic:** Uses three exact offsets for legacy support, movement support and on-support checks. If a supporting block exists, fences/walls/gates can retain the support position; otherwise the position is floored from entity coordinates. Jump factor evaluates both current and lower blocks; speed factor may short-circuit for water/bubble or non-default current factor.
8. **Findings:** Query order and the exact offsets are important. The code deliberately queries the lower block even when the current jump factor is not 1.0; speed-factor lookup has distinct short-circuits.
9. **RustChunk relevance:** Block support and movement factors are core entity movement behavior.
10. **Decision:** **Primary:** Adaptable; **Qualifiers:** Reference, Version-specific, License-review-required; **Reason:** The support calculations are useful, but block classification and factor lookups must be tied to the 1.20.1 registry and target Entity APIs.
11. **Target-version implications:** Confirm target 1.20.1 support-position offsets, fence/wall/gate handling and block factor methods.
12. **Follow-up checks:** Compare negative coordinates, supporting-block overrides, fence/wall/gate states, water/bubble short-circuit and lower-block query order.
13. **RustChunk implementation mapping:** Entity support-position and block movement-factor resolver.
14. **Evidence required before adoption:** 1.20.1 source comparison, coordinate boundary fixtures and block-factor query traces.
15. **Completion state:** COMPLETE_STATIC

## 0996 — `crates/horizon-world/src/native_load_context.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `88e15465730c1059a1a3b1b56193d0d628513a9e`
3. **Size:** 28,221 bytes
4. **Coverage:** 1–400, 401–735 EOF (735 logical lines); consecutive, non-overlapping ranges; full source read, including inline security/fixture tests.
5. **Purpose:** Captures per-mod settings and registry snapshots for data-load, menu/recipe loop and world-generation hook contexts.
6. **Dependencies / cross-references:** LoadContext, LoadInputs, Snapshot, LoopContext, WorldgenContext, filesystem APIs, rustix/capability filesystem APIs, registry snapshots, recipe properties and native load/worldgen hooks.
7. **Implementation / logic:** Captures settings at owning load boundaries, limits each file/key/aggregate bytes and enumeration counts, rejects invalid package paths and symlinks, uses descriptor-relative no-follow traversal on Unix and capability-based no-follow traversal on Windows, and freezes registry/settings snapshots for later callbacks.
8. **Findings:** The file contains substantial defensive filesystem handling and concurrency-safe snapshot semantics, but its entire purpose is to supply settings/registry context to native mod hooks. Inline tests cover symlinks, FIFO handling, size/key limits and snapshot isolation; they were read, not run.
9. **RustChunk relevance:** No first-milestone Vanilla dependency. Some filesystem-hardening patterns may be relevant only if a future plugin/mod sandbox is explicitly approved.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Reference, Version-specific, Optional-future; **Reason:** This is a mod-settings and native-hook context service, not a Minecraft 1.20.1 Vanilla runtime subsystem.
11. **Target-version implications:** Do not introduce per-mod settings or native hook contexts into the Vanilla-only baseline; ordinary datapack/config loading needs its own target-specific design.
12. **Follow-up checks:** If a future extension system is authorized, review path validation, no-follow guarantees, file replacement races, byte/key limits and platform-specific filesystem behavior separately.
13. **RustChunk implementation mapping:** No first-milestone runtime mapping; optional future extension sandbox/load-context service.
14. **Evidence required before adoption:** Separate extension approval, platform security review and adversarial filesystem tests.
15. **Completion state:** COMPLETE_STATIC

## 0997 — `crates/horizon-world/src/native_load_context/recipe_properties.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `c80e4574564944fe681b7ce8519abeed91448f5c`
3. **Size:** 1,915 bytes
4. **Coverage:** 1–45 EOF (45 logical lines); full source read, including inline context snapshot test.
5. **Purpose:** Stores immutable membership sets for mod-created recipe properties in menu/recipe loop contexts.
6. **Dependencies / cross-references:** LoopContext, LoadContext, LoopSide, Arc<HashMap<String, HashSet<String>>> and recipe property checks.
7. **Implementation / logic:** Allows a resource generation to install mod-created property sets; existing cloned loop contexts retain the previous Arc snapshot after replacement.
8. **Findings:** This is explicitly a mod-created recipe-property facility. Its one test checks snapshot retention and unknown-set behavior; it was read, not run.
9. **RustChunk relevance:** No first-milestone Vanilla requirement; recipe property membership belongs to mod extension APIs.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Reference, Version-specific, Optional-future; **Reason:** The file implements mod-created recipe property sets outside the approved Vanilla target.
11. **Target-version implications:** Use 1.20.1 recipe serializers/ingredient/tag semantics; do not import mod property-set membership into Vanilla.
12. **Follow-up checks:** Only if extension support is separately approved, verify immutable reload generations and recipe-station integration.
13. **RustChunk implementation mapping:** No first-milestone runtime mapping.
14. **Evidence required before adoption:** Separate extension approval and target-independent recipe-property design.
15. **Completion state:** COMPLETE_STATIC

## 0998 — `crates/horizon-world/src/native_load_hook_fixtures.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `4522ef0b3ffcb124d4fc5239bcfe2b40f8fbf3d9`
3. **Size:** 2,847 bytes
4. **Coverage:** 1–66 EOF (66 logical lines); full source read.
5. **Purpose:** Installs test callbacks for native load hooks and captures observed loot query/ability context in thread-local test state.
6. **Dependencies / cross-references:** NativeLoadHooks, native_load_hooks::install, LootStack, LootContext, LootTags and test-only callback state.
7. **Implementation / logic:** Installs a process-wide callback set once; provides test defaults for item abilities/components and captures query/ability observations for assertions.
8. **Findings:** This is a test fixture module, not runtime game behavior. It depends on mod hook types and should not be linked into the Vanilla runtime.
9. **RustChunk relevance:** No runtime relevance; only supports Starling's extension-hook tests.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Test-only, Fixture-only; **Reason:** The file exists solely to provide a native-load-hook test installer and observations.
11. **Target-version implications:** Exclude from the production Vanilla crate; target tests should use isolated test doubles for required behavior.
12. **Follow-up checks:** Ensure build configuration does not expose test fixture hooks to production code.
13. **RustChunk implementation mapping:** No runtime mapping.
14. **Evidence required before adoption:** None for the Vanilla baseline; if reused in tests, isolate behind test-only compilation.
15. **Completion state:** COMPLETE_STATIC

## 0999 — `crates/horizon-world/src/native_load_hooks.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `17645ab7099c358163b41a7fa824c015d679f1e6`
3. **Size:** 2,538 bytes
4. **Coverage:** 1–81 EOF (81 logical lines); full source read.
5. **Purpose:** Defines and stores process-wide callbacks for data-loading mod extensions: item abilities, default components, loot table load, loot functions/conditions and item ability checks.
6. **Dependencies / cross-references:** LoadContext, LootContext, LootStack, LootTags, serde_json maps and OnceLock.
7. **Implementation / logic:** Installs a callback bundle once using OnceLock; each hook wrapper delegates when callbacks are installed and otherwise uses no-op/default behavior.
8. **Findings:** All callback surfaces are native mod integration points, including component defaults and NeoForge loot hooks. The module is not required for a strict Vanilla runtime.
9. **RustChunk relevance:** No first-milestone Vanilla dependency; only relevant if native mod compatibility is later authorized.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Reference, Version-specific, Optional-future; **Reason:** The file is a process-wide mod hook registry and the project target is Vanilla without mod loaders.
11. **Target-version implications:** Exclude native load hooks and component-default callbacks from the 1.20.1 Vanilla baseline.
12. **Follow-up checks:** If extension support is later approved, define an explicit hook lifecycle, threading model, error contract and isolation boundary.
13. **RustChunk implementation mapping:** No first-milestone runtime mapping.
14. **Evidence required before adoption:** Separate mod-extension authorization and a security/thread-safety design review.
15. **Completion state:** COMPLETE_STATIC

## 1000 — `crates/horizon-world/src/native_worldgen_hooks.rs`

1. **Source repository/ref:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`
2. **Source SHA:** `d36f919a2c83e8e86d2a2003b9cf2a96ba83e37d`
3. **Size:** 6,669 bytes
4. **Coverage:** 1–154 EOF (154 logical lines); full source read.
5. **Purpose:** Exposes callbacks for modded world-generation behavior: alter-ground providers, under-trunk block placement, block-state rotation and feature execution.
6. **Dependencies / cross-references:** WorldgenContext, BlockStateId, worldgen structure Rotation, feature random access, ground/tree access adapters, Arc/OnceLock/RwLock and native worldgen hook registration.
7. **Implementation / logic:** Defines random-access traits for decorator/trunk contexts, mod ground-provider objects, tree position lists and a process-wide callback bundle. Publishes a resource-generation context and runs features with the hook tables captured at feature start.
8. **Findings:** The file is explicitly for native mod worldgen hooks and Part callbacks; it has no standalone Vanilla generation behavior. It also couples worldgen worker threads to a process-wide extension registry and context snapshot.
9. **RustChunk relevance:** Vanilla tree/worldgen algorithms are needed, but these mod callback surfaces are not part of the 1.20.1 Vanilla baseline.
10. **Decision:** **Primary:** Unnecessary; **Qualifiers:** Reference, Version-specific, Optional-future; **Reason:** This module is exclusively a mod-worldgen extension interface and should not be imported into the Vanilla implementation.
11. **Target-version implications:** Implement target 1.20.1 tree decorators, trunk placers and structure rotations directly; exclude native Part callbacks.
12. **Follow-up checks:** If a mod extension is authorized later, verify feature snapshot consistency across reload, random draw order, worker-thread safety and provider replacement semantics.
13. **RustChunk implementation mapping:** No first-milestone runtime mapping; vanilla tree/worldgen logic is reviewed in its own target-specific sources.
14. **Evidence required before adoption:** Separate extension approval, thread-safety review and 1.20.1 worldgen parity tests.
15. **Completion state:** COMPLETE_STATIC
