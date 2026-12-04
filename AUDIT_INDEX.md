# RustChunk — Fresh Source-Study Index

## Clean-start declaration

This Index belongs only to the new RustChunk project. It does not continue or import Old-account audit IDs 1–3700. Historical Old records remain in Old and are read-only.

The initial scope and source pin were approved before ID 0001. Each 200-ID window uses exactly one cumulative Ledger; the 0801–1000 window is recorded in `AUDIT_LEDGER_801_1000.md`. IDs 0801–0950 are complete and QA-verified; IDs 0951–1000 remain unauthorized.

## Project and source pins

- RustChunk repository: \`rustchunkedition-blip/RustChunk\`
- Working branch: \`audit/initial-review\`
- Starling repository: \`rustchunkedition-blip/starling-fork\`
- Starling commit: \`0e5bb58a44efa8e38ee067172a11e3c573829976\`
- Starling recursive tree: \`6acb102d50d80693b093ea955441659e2e438a09\`
- Tree entries checked: 12,916; complete, not truncated.
- Starling snapshot labels: v0.9.0 / Minecraft Java Edition 26.3.
- RustChunk target: **Minecraft Java Edition 1.20.1 Vanilla**.
- Goal: playable Android game by the simplest reliable route.
- Device: Samsung Galaxy A22 4G, 6 GB RAM, 128 GB storage.

Revalidate the pin before source review. A change of source repository, commit, or tree requires a new QA event and explicit scope review.

## Current audit status — 2026-12-04

- IDs 0001–0950: 950/950 `COMPLETE_STATIC`; all 38 completed 25-file checkpoint read-back QA gates passed.
- Completed Exceptional 100-file authorization: IDs 0801–0900; 100/100 sources reviewed and all four checkpoints PASS.
- Completed Ordinary 50-file authorization: IDs 0901–0950; 50/50 reviewed and both checkpoints PASS.
- Master Register: 950 contiguous unique selected IDs; all 950 are `COMPLETE_STATIC`. Paths/SHA/byte sizes remain frozen in the canonical manifest.
- Current Ledger window: `AUDIT_LEDGER_801_1000.md`; records 0801–0950 are complete. IDs 0951–1000 remain unauthorized.
- Backup: no 1,000-ID milestone backup is due yet. Create one only after IDs 0901–1000 are separately authorized, fully reviewed, reconciled and independently QA-verified; no backup at 950.
- `main` remains unchanged at `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`.

## New review-record format

Each row represents one selected source blob and must map to exactly one detailed Ledger record. Use these columns:

| ID | Source path | Blob SHA | Bytes | Primary decision | Qualifiers | Ledger file | Status |
|---:|---|---|---:|---|---|---|---|

Rules:
- IDs are stable, unique, and sequential within the new review.
- Source paths are unique unless an exception is explained and approved.
- Primary decision must be one of Essential, Adaptable, Rewrite required, Unnecessary, or Undetermined.
- Qualifiers are separate values such as Reference, Version-specific, Optional/future, Test-only, Fixture-only, or License-review-required.
- Path, ID, and primary decision must exactly match the detailed Ledger.
- Do not assign a reviewed status based only on a filename, tree listing, README claim, or old review.

## Ordering and selection

All authorization and frozen source-selection data now live in one file: `STARLING_REVIEW_MASTER_REGISTER.md`. It contains the authorization histories, tranche-specific selection rationale/group rules, and one merged TSV manifest with IDs 0001–0900. No per-grant Markdown Register or TSV files are active.

Current verified state: IDs 0001–0950 are 950 contiguous unique selected source paths; 900 are `COMPLETE_STATIC` and 50 (0901–0950) are authorized but `UNREVIEWED`. All 36 prior checkpoint gates passed read-back QA. The active Ordinary 50-file grant is recorded in `STARLING_REVIEW_MASTER_REGISTER.md`; its 25-file checkpoints are 0901–0925 and 0926–0950. IDs 0951–1000 remain unauthorized. Every completed Ledger record has exactly 15 populated, ordered fields.

The former six Markdown Register files and six TSV manifests are superseded by the master file. A temporary `backup/pre-master-register-20261201` ref was created during consolidation, then deleted by the user; the current GitHub lookup for `heads/backup/` returns no refs. No backup ref currently exists. Earlier event sections below may mention the former backup name because it existed at that historical point; the event log is intentionally preserved.

Selection metadata does not prove a source was reviewed. A source is complete only when its matching 15-field Ledger record and QA evidence are present. IDs 0801–0950 are `COMPLETE_STATIC`; IDs 0951–1000 remain outside authorization until a new explicit grant.

## Ordinary authorization 0901–0950 — checkpoint 1 (0901–0925) — PASS

- **25/25 sources COMPLETE_STATIC.** Every pinned source SHA and exact byte size matches the frozen Master Register; each file was read from first line through EOF.
- **Long-file coverage:** 0903: 1–400, 401–488; 0924: 1–400, 401–800, 801–1000, 1001–1200, 1201–1325; 0925: 1–400, 401–494. All ranges are consecutive, non-overlapping and reach EOF.
- **Correction:** an earlier exploratory fetch of 0924 stopped at requested line 925; the complete pinned file contains 1,325 logical lines. This was corrected before any Ledger record was written.
- **Target-version finding:** pinned Starling identifies Minecraft 26.3. Modern item-component schemas and NeoForge block maps are not direct 1.20.1 Vanilla implementations.
- **Codespace:** Runner answered a fresh ping; a temporary full copy of 0924 was read back at 53,700 bytes with matching SHA-256, then deleted. The Runner's final git status reports a clean workspace at the pre-commit HEAD.
- **Next:** 0926–0950 remains authorized and unreviewed; 0951–1000 remains unauthorized.

| ID | Source path | Blob SHA | Bytes | Primary decision | Qualifiers | Ledger file | Status |
|---:|---|---|---:|---|---|---|---|
| 0901 | `crates/horizon-world/src/inventory_pickup.rs` | `8d9545cd339628cf724cdf3eeb854c7c7ba20db9` | 5,167 | Adaptable | Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0902 | `crates/horizon-world/src/inventory_tick.rs` | `a7d38cb157d15a3a368d71b33ecf7c09a301296c` | 2,671 | Adaptable | Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0903 | `crates/horizon-world/src/inventory_use.rs` | `4ef3a14bfee311408709bb0aa51db225a94718e0` | 15,036 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0904 | `crates/horizon-world/src/item_after_use.rs` | `01b4d84df7e95e93b339adeb0cf0dd9f88a5b22c` | 2,548 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0905 | `crates/horizon-world/src/item_blocking.rs` | `22acf744fd58eadf062e2c186b2ffe5ce81ee430` | 3,062 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0906 | `crates/horizon-world/src/item_cooldowns.rs` | `11e840471c1994113c4b251744dfdda8126e51e8` | 4,395 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0907 | `crates/horizon-world/src/item_defaults.rs` | `fa828ba83d17136817fa3aa04ddff6fb0d480118` | 13,779 | Rewrite required | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0908 | `crates/horizon-world/src/item_durability.rs` | `9f48955fcc71e159e0c1f1cb9d1b2543e42e967c` | 5,777 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0909 | `crates/horizon-world/src/item_particles.rs` | `70a9e0f6bb36d1fac0f0e0693e2a251fffd77bd1` | 2,672 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0910 | `crates/horizon-world/src/item_stack_refs.rs` | `a516c93d661e37669aca5b0a6481c0d7d9d743d8` | 2,518 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0911 | `crates/horizon-world/src/item_stack_storage.rs` | `8b5092a62929481df783377c0816837d945eff10` | 4,190 | Rewrite required | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0912 | `crates/horizon-world/src/item_template.rs` | `41a795e1b8369395bb9ea6b4652e37721975f984` | 6,907 | Rewrite required | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0913 | `crates/horizon-world/src/item_use.rs` | `2ffef560f35fe0a89274e671f94cd24742c87a16` | 2,148 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0914 | `crates/horizon-world/src/item_use_catalog.rs` | `943099692feff6e9e0947a9c5f7ec6eb72329de8` | 8,701 | Rewrite required | Version-specific, Reference | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0915 | `crates/horizon-world/src/item_use_lifecycle.rs` | `f0f15096faff8db2c5cc6d06f97a60787f5f9943` | 5,520 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0916 | `crates/horizon-world/src/item_use_start.rs` | `376b1d25707982e4f77ac1eca3095d88f097b5e2` | 1,748 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0917 | `crates/horizon-world/src/json_file.rs` | `3acc67135ffe1583965ffeea2f301abab2c0faa7` | 2,440 | Adaptable | Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0918 | `crates/horizon-world/src/json_folder.rs` | `98096388f69f4192ee19e5fad202e585f8f3156b` | 12,914 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0919 | `crates/horizon-world/src/lazy_json.rs` | `280abbb0f24fdec613fe2621bc1164ef3ca5b109` | 2,754 | Adaptable | Reference, Optional-future, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0920 | `crates/horizon-world/src/level/block_entity_neighbor_tests.rs` | `80939032b871d6086374b5e6975cee58501224a0` | 6,014 | Unnecessary | Test-only, Fixture-only | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0921 | `crates/horizon-world/src/level/block_entity_neighbors.rs` | `894a3ecabdcb01c15952b8249ccb515210d5b06d` | 640 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0922 | `crates/horizon-world/src/level/block_maps.rs` | `4fefdcfe6deb249d2e4d933a9e06976c97e950ab` | 12,662 | Unnecessary | Version-specific, Optional-future, Reference | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0923 | `crates/horizon-world/src/level/block_maps_tests.rs` | `42ca00987e8e0fddca031c5d425b01d77fdf6edc` | 5,843 | Unnecessary | Test-only, Fixture-only, Optional-future | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0924 | `crates/horizon-world/src/level/bonemeal.rs` | `00f93008280f67c8c98b6603609320dddf191092` | 53,700 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0925 | `crates/horizon-world/src/level/buckets.rs` | `1698e35c1314c1abbc89ac0c538105d317bd4253` | 20,210 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |

## Ordinary authorization 0901–0950 — checkpoint 2 (0926–0950) — PASS

- **25/25 sources COMPLETE_STATIC.** All paths, blob SHAs and exact byte sizes match the frozen Master Register. Every source was read through EOF.
- **Long-file coverage:** 0928 (1–400, 401–800, 801–1175); 0930 (1–400, 401–410); 0934 (1–400, 401–527); 0935 (1–400, 401–800, 801–992); 0936 (1–400, 401–800, 801–812); 0938 (1–400, 401–800, 801–1113); 0943 (1–400, 401–628); 0944 (1–400, 401–798); 0945 (1–400, 401–800, 801–1200, 1201–1600, 1601–1667); 0948 (1–400, 401–800, 801–876); 0949 (1–400, 401–800, 801–1200, 1201–1401). All ranges are sequential, non-overlapping, no longer than 400 logical lines and reach EOF.
- **Version boundary:** Creaking, orientation-aware experimental redstone and shelves are outside the 1.20.1 Vanilla baseline. The modern class-chain `shapes.rs` dispatcher requires a 1.20.1 class-table rebuild. Redstone, sculk, rails, portals and base interaction/growth algorithms remain references only after target parity filtering.
- **Test files:** cake, fertile, fire, fire-tick, growth, infiniburn and piston-carry tests were statically read. Fixture skip/ignore/resource requirements were recorded; none was executed.
- **Next:** the Ordinary 50-file authorization 0901–0950 is now 50/50 complete and both checkpoints PASS. IDs 0951–1000 remain unauthorized.

| ID | Source path | Blob SHA | Bytes | Primary decision | Qualifiers | Ledger file | Status |
|---:|---|---|---:|---|---|---|---|
| 0926 | `crates/horizon-world/src/level/cake_tests.rs` | `ca5b844aafd3591a37dc565b91beaefadc823e16` | 2,323 | Unnecessary | Test-only, Fixture-only | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0927 | `crates/horizon-world/src/level/creaking.rs` | `72ece80f60d78f6655178bab316667ffe9ca9201` | 3,297 | Unnecessary | Version-specific, Optional-future, Reference | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0928 | `crates/horizon-world/src/level/data/cache.rs` | `e94d1fbe99c97ceb90da59a45c803ee03a6e2668` | 42,756 | Adaptable | Version-specific, Reference, Optional-future, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0929 | `crates/horizon-world/src/level/falling.rs` | `9fa45c6efc9d45e0ad057103ba3bb726c022004e` | 5,379 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0930 | `crates/horizon-world/src/level/feature_world.rs` | `4071bbedb480cd50e7d7ce48cfee50c3680f0b14` | 14,557 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0931 | `crates/horizon-world/src/level/fertile_tests.rs` | `5805ca3432483907553e070a313fed9ef000cf29` | 7,590 | Unnecessary | Test-only, Fixture-only | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0932 | `crates/horizon-world/src/level/fire_tests.rs` | `577491323e3b41036b5e44f6775f9ab9d929a3b2` | 10,422 | Unnecessary | Test-only, Fixture-only | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0933 | `crates/horizon-world/src/level/fire_tick_tests.rs` | `21029a94d9369d66c45596a15cad7816e7f9e8f2` | 5,447 | Unnecessary | Test-only, Fixture-only | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0934 | `crates/horizon-world/src/level/growth.rs` | `42b983370e7bea0e0efe2cecf72ca9ea2680a5fe` | 19,320 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0935 | `crates/horizon-world/src/level/growth_tests.rs` | `e629e71b2fc8e33bf2d658b5f849a75b485b5154` | 35,979 | Unnecessary | Test-only, Fixture-only | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0936 | `crates/horizon-world/src/level/hooks.rs` | `ed843e6dd4b1cdc4e95c14fabda3726751721caf` | 33,197 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0937 | `crates/horizon-world/src/level/infiniburn_tests.rs` | `772a98901d495ff2195a337d893ba67546706c04` | 4,177 | Unnecessary | Test-only, Fixture-only, Optional-future | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0938 | `crates/horizon-world/src/level/interact.rs` | `5fc58b7b70c645433c9ae2bae777b1ab2453bfa7` | 44,141 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0939 | `crates/horizon-world/src/level/orientation.rs` | `7a34fccefcd49dd0faabc5b22f467c05d1f80944` | 5,422 | Unnecessary | Version-specific, Optional-future, Reference | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0940 | `crates/horizon-world/src/level/piston_carry_tests.rs` | `79ddc9eb67f5b8161f6a16ba775ea75b76bad7d9` | 11,478 | Unnecessary | Test-only, Fixture-only, Optional-future | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0941 | `crates/horizon-world/src/level/piston_reactions.rs` | `8569e4612f1d32f64f9768f15301f2b10e05b549` | 1,717 | Adaptable | Version-specific, Reference, Optional-future, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0942 | `crates/horizon-world/src/level/portal.rs` | `b388935ad4ebce4997d3abcb636a57f7d44353ef` | 6,797 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0943 | `crates/horizon-world/src/level/portal_travel.rs` | `54abdc81613a98818a8b2f5b0c39e9da844ea6de` | 22,781 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0944 | `crates/horizon-world/src/level/rails.rs` | `5fa63a8e72ec9a421b267d32ef5bbfeb49200446` | 28,901 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0945 | `crates/horizon-world/src/level/redstone.rs` | `e2c6e23114b7657d77014222fd574e7e8222260a` | 65,017 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0946 | `crates/horizon-world/src/level/redstone/experimental.rs` | `b7cc9d6b621be93408c936d1496d0f6474103741` | 8,046 | Unnecessary | Version-specific, Optional-future, Reference | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0947 | `crates/horizon-world/src/level/removal.rs` | `02972991a049af631ef9e150426a9edd9b5f6a9e` | 11,334 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0948 | `crates/horizon-world/src/level/sculk.rs` | `b5023b13323946265f777754ff3aefb4e5446451` | 32,432 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0949 | `crates/horizon-world/src/level/shapes.rs` | `bee992d7aa6a82809e1636e054595d140f2f8b79` | 53,134 | Rewrite required | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0950 | `crates/horizon-world/src/level/shelf.rs` | `f060fa530ae6665d61a9b05d5a4989e6750c46cb` | 8,291 | Unnecessary | Version-specific, Optional-future, Reference | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |

## Checkpoint 0801–0825 — COMPLETE_STATIC (1/4 of grant)

25/25 source files read through EOF. Sources cover active effects and attributes; worldgen parity tooling; collision, block-entity movement, landing/placement/render/support/survival; shield blocking and durability; and experimental moving-structure Carrier components. Bundle/Carrier are excluded from the 1.20.1 Vanilla baseline; later-version state/rule entries require target-version filtering.

| ID | Source path | Blob SHA | Bytes | Primary decision | Qualifiers | Ledger file | Status |
|---:|---|---|---:|---|---|---|---|
| 0801 | `crates/horizon-world/src/active_effect_tick.rs` | `29011b999aa9716d9331b6924386638c67ae18c2` | 7,499 | Adaptable | Version-specific, RNG, Client-particles, Java-collection | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0802 | `crates/horizon-world/src/active_effects.rs` | `ca4f194a8a48c00b95fa1b495f99e246088e5ef3` | 5,768 | Adaptable | Effect-lifecycle, Callback-order, Java-collection | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0803 | `crates/horizon-world/src/attribute_health.rs` | `d4db63012347104d51b6fe7987aba34d0b5a9da6` | 5,135 | Adaptable | Entity-health, Synced-state, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0804 | `crates/horizon-world/src/attribute_map.rs` | `4f8cc457f6e7ce8081ee282fa461ba8f4f0018b8` | 5,943 | Adaptable | Attribute-cache, Mutation-order, Sync-queues | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0805 | `crates/horizon-world/src/attribute_updates.rs` | `f97f6477f592b48cb01424d41c6310775686d254` | 2,310 | Adaptable | Entity-attribute-dispatch, Server-only, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0806 | `crates/horizon-world/src/attributes/entity.rs` | `bde696fba47fcb3c3f0b96d237d620904245546b` | 31,942 | Adaptable | Registry-data, Mod-extension, Version-specific, Sync-order | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0807 | `crates/horizon-world/src/attributes/live.rs` | `0c4c082404a20cd6b17ba02ff890195957d56cf6` | 15,165 | Adaptable | Attribute-identity, Dirty-cache, Effect-modifiers, Java-map | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0808 | `crates/horizon-world/src/attributes/mod.rs` | `1508becbc73d982ec476d297a6a697eee70c2c6d` | 14,730 | Adaptable | Attribute-math, Modifier-order, Numeric-parity, Dirty-cache | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0809 | `crates/horizon-world/src/attributes/operation_map.rs` | `faa15209446efb386de513c75a4b57a84bd95dac` | 3,133 | Adaptable | OpenHashMap, Floating-point-order, Iteration-order | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0810 | `crates/horizon-world/src/bin/worldgen_parity.rs` | `eaf585023aaded9e38ae0ab7ab08221f090ea97a` | 31,491 | Unnecessary | Test-only, Worldgen-parity, CLI-harness | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0811 | `crates/horizon-world/src/block_collision_scan.rs` | `4e50194f5564097bca7c3fed02cba69eef6bba9f` | 19,931 | Adaptable | Collision, Chunk-availability, Java-iteration-order, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0812 | `crates/horizon-world/src/block_entities.rs` | `9c836cfd93a5206a904cb176791ed71b6feeccc0` | 3,830 | Adaptable | Proto-chunk, NBT, Block-entity-state | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0813 | `crates/horizon-world/src/block_entity_push.rs` | `986d12b6520de647a1c9145c23c8e31b3e0ba768` | 2,751 | Adaptable | Collision, Entity-order, Mutation-order | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0814 | `crates/horizon-world/src/block_landing.rs` | `a71c752c5cd54a74edecbf6f1ceba9eabcff78a9` | 16,614 | Adaptable | Falling-block, Random-order, Vanilla-rules, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0815 | `crates/horizon-world/src/block_placement.rs` | `cb18e55f5fa8fef881e554e00f4ecdcb5d62329a` | 13,802 | Adaptable | Worldgen-placement, State-transitions, Post-1.20.1-feature | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0816 | `crates/horizon-world/src/block_render.rs` | `63efd595f8d56a57b06f970b386c3076b8279121` | 9,461 | Adaptable | Client-rendering, Face-culling, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0817 | `crates/horizon-world/src/block_support.rs` | `dc855072561fed01094a1e4984828261314e602b` | 8,337 | Adaptable | Survival-support, Voxel-shapes, Block-entity-dynamics | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0818 | `crates/horizon-world/src/block_survival.rs` | `125308f2c7d3fe5b800e6ee4c50bfd68e6d13d14` | 53,348 | Adaptable | Block-survival, Rule-registry, Version-specific, Vanilla-core | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0819 | `crates/horizon-world/src/blocking_item_damage.rs` | `466532f87ea140c0f2e9abcabb140be00aa09cd5` | 1,301 | Adaptable | Shield-blocking, Durability, Callback-order | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0820 | `crates/horizon-world/src/blocking_rules.rs` | `0a9b976a6e7d26e1b9c18a68c5a634d7843a3773` | 2,648 | Adaptable | Shield-blocking, Floating-point-parity, Damage-rules | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0821 | `crates/horizon-world/src/bundle_weight.rs` | `cf8715676a1416fc092f3ffae66b9ec7c7d6a896` | 6,470 | Unnecessary | Bundle-weight, Rational-arithmetic, Optional-future, Not-in-1.20.1-baseline | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0822 | `crates/horizon-world/src/carrier/codec.rs` | `2b6e587a516b5a5e18b1f585cd39b7158f0d2091` | 45,071 | Unnecessary | Moving-structures, NBT-codec, Optional-future, Mod-API | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0823 | `crates/horizon-world/src/carrier/contact.rs` | `b22659fd1e68466257c232b0347e941ba936f314` | 75,681 | Unnecessary | Moving-structures, Collision-kernel, Optional-future, Mod-API | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0824 | `crates/horizon-world/src/carrier/mod.rs` | `5651bf3658b0f6cab6f620921ef03927b05f72ef` | 404 | Unnecessary | Moving-structures, Module-wiring, Optional-future | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0825 | `crates/horizon-world/src/carrier/model.rs` | `ad8dbbfe207d9dc55dcfc7ec53b622053e10231c` | 28,723 | Unnecessary | Moving-structures, Data-model, Optional-future, Mod-API | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |

## Checkpoint 0826–0850 — COMPLETE_STATIC (2/4 of grant)

25/25 sources were reread independently from the pinned Starling commit through EOF after the prior interruption. They cover strict custom region recovery, climb/collision geometry and context, combat, compression, NeoForge resource conditions, consumable/effect components, damage rules/catalogs and legacy DataFixer operations. Carrier recovery, component durability/consumables, NeoForge conditions, and pre-1.13 migrations are excluded from the Vanilla 1.20.1 baseline; general collision/combat/damage semantics and migration safety are references requiring target-version validation.

| ID | Source path | Blob SHA | Bytes | Primary decision | Qualifiers | Ledger file | Status |
|---:|---|---|---:|---|---|---|---|
| 0826 | `crates/horizon-world/src/carrier/region_strict.rs` | `8ffc05f70303c86eb017691b918965ac1ab8fba9` | 6,439 | Unnecessary | Carrier-recovery, Strict-region-read, Optional-future | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0827 | `crates/horizon-world/src/climbing.rs` | `9bee4309463297fc45ea716ff307e1ffe367546d` | 16,864 | Adaptable | Movement-state, Collision-context, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0828 | `crates/horizon-world/src/collision.rs` | `e4e566a83c3b0a308125eabf16cd9e87e9fccc41` | 17,436 | Adaptable | Voxel-shape, Registry-cache, Identity-order, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0829 | `crates/horizon-world/src/collision_context.rs` | `da57b2c53cbc3d298b1007c5a3c0eb6c2d86e12f` | 6,247 | Adaptable | Entity-context, Item-context, Fluid-interaction, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0830 | `crates/horizon-world/src/collision_exclusions.rs` | `55475c24b49e32d5a519c18966176cb2cfc16ea0` | 12,759 | Unnecessary | Custom-collision-exclusions, Mod-extension, Bounded-list | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0831 | `crates/horizon-world/src/combat_rules.rs` | `b6baa708cb29b0be19d611251c50758b0ab156b7` | 1,691 | Adaptable | Armor-math, Floating-point-order, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0832 | `crates/horizon-world/src/component_durability.rs` | `5bf576c08b8f8314af11652899bcf078a8e8f7d5` | 5,855 | Unnecessary | Data-components, Post-1.20.1, Item-system | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0833 | `crates/horizon-world/src/component_patch.rs` | `675ddce1dc384c602b0022bfe2dc7f84d84cec08` | 6,731 | Unnecessary | Component-patch, Post-1.20.1, Copy-on-write | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0834 | `crates/horizon-world/src/compression.rs` | `060b8a4779a6fff6be8dd4f2432668c35e0f784d` | 21,597 | Adaptable | Region-codecs, LZ4-extension, Resource-bounds, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0835 | `crates/horizon-world/src/condition_log_tests.rs` | `7bd8703a70d629cc129289b97827b546216527ec` | 3,524 | Unnecessary | Test-only, NeoForge-conditions, Logging | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0836 | `crates/horizon-world/src/condition_registry_tests.rs` | `a9a6c924af51ec1006618daed2a22f5f251e208b` | 6,556 | Unnecessary | Test-only, NeoForge-conditions, Concurrency | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0837 | `crates/horizon-world/src/conditions.rs` | `1846641464ea62364ae9c75875857ef544039a1f` | 23,376 | Unnecessary | NeoForge, Mod-resource-conditions, Cache | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0838 | `crates/horizon-world/src/consumable.rs` | `4cf9d05cb91399982b60656324029b1905239ab9` | 6,918 | Unnecessary | Data-components, 1.20.5+, Item-use | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0839 | `crates/horizon-world/src/consume_effect.rs` | `8f0bdd4a794a278d6c2a222686d2b2776a29695b` | 3,944 | Unnecessary | Data-components, 1.20.5+, Status-effects | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0840 | `crates/horizon-world/src/damage_immunity.rs` | `7826e3ed725075322318f8251c8ac58ad5dfb3bd` | 3,035 | Adaptable | Damage-immunity, Predicate-order, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0841 | `crates/horizon-world/src/damage_reduction.rs` | `14dbd5f083b12baa42aa930b4b096405f5e8087c` | 3,807 | Adaptable | Damage-reduction, Armor-resistance, Stat-callback-order | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0842 | `crates/horizon-world/src/damage_source.rs` | `9d3980740b2dfcae893892cf97d52f8251a29438` | 10,272 | Adaptable | Damage-type-registry, Tag-snapshots, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0843 | `crates/horizon-world/src/damage_source/resources.rs` | `0514a63c461a347228b0d2a839af24668f9bc221` | 9,928 | Adaptable | Resource-overlays, TagLoader, Registry-order | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0844 | `crates/horizon-world/src/damage_source/resources/tests.rs` | `59cfd5ef769d52d5387c8ae6f6ed349ac660a44d` | 9,803 | Unnecessary | Test-only, Resource-overlays, Damage-registry | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0845 | `crates/horizon-world/src/datafix/block_state_data.rs` | `dca48ad82a654c1d2290c160d1cc4b0ebddd4cf0` | 7,139 | Unnecessary | Legacy-world-migration, 1.12-to-1.13, Exported-tables | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0846 | `crates/horizon-world/src/datafix/chunk_flatten.rs` | `83c43c9c0782ae1426b02afdf55ce6ba5076dbf6` | 26,719 | Unnecessary | Legacy-world-migration, Flattening, 1.12-to-1.13 | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0847 | `crates/horizon-world/src/datafix/chunk_leaves.rs` | `dc8c10a291d5f81ecf5d9e3f61a1210592d0c188` | 15,895 | Unnecessary | Legacy-world-migration, Leaves, Trapped-chest | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0848 | `crates/horizon-world/src/datafix/dynamic.rs` | `467bec7621c68e19f94ed77d34a487e45e0e3550` | 8,320 | Adaptable | Java-semantics, NBT-dynamic, DataFixer | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0849 | `crates/horizon-world/src/datafix/files.rs` | `4406e40d5c4b8c57ce66659fdf7d358acdcaeaeb` | 50,235 | Adaptable | World-file-upgrade, Transactional-staging, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0850 | `crates/horizon-world/src/datafix/fixes_a.rs` | `629981a744af05fe040bd94a9df37fb1ec61b76c` | 36,451 | Unnecessary | DataFixer, 1.20.2-to-1.20.6, Post-target | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |

## Checkpoint 0851–0875 — COMPLETE_STATIC (3/4 of grant)

25/25 source files read through EOF. The range covers historical DataFixer registrations and schemas, DataFixer execution/upgrade helpers, dimension definitions, dynamic support, edge backoff and status-effect attribute modifiers/notifications/particles. Older migration stages are optional legacy-save support; 1.20.2+ and newer item/data-component migrations are excluded from the Vanilla 1.20.1 target. Dimension/effect/collision helpers are adaptable only after exact target registry and callback comparison.

| ID | Source path | Blob SHA | Bytes | Primary decision | Qualifiers | Ledger file | Status |
|---:|---|---|---:|---|---|---|---|
| 0851 | `crates/horizon-world/src/datafix/fixes_b.rs` | `00424b976bb84d01b622cf8dcc1699a72289f0e5` | 55,437 | Unnecessary | DataFixer, Post-1.20.1, Versioned-migrations | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0852 | `crates/horizon-world/src/datafix/fixes_c.rs` | `c5f04d09b5636bc951ce9a9231cc462d9e93f93d` | 34,546 | Unnecessary | DataFixer, 1.21+, Later-world-schema | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0853 | `crates/horizon-world/src/datafix/fixes_cliffs.rs` | `81b7a218406a6e690c29425be003f4ddba5a8ef2` | 57,639 | Adaptable | Historical-migration, Caves-and-Cliffs, DataVersion-gates | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0854 | `crates/horizon-world/src/datafix/fixes_flat.rs` | `815cd2f634ceab5bd5d97a50bc45950442a934bf` | 42,583 | Adaptable | Historical-migration, 1.12.2-to-1.13.2, Block-flattening | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0855 | `crates/horizon-world/src/datafix/fixes_legacy.rs` | `5b0a0bcd9ff02bba2e67ed8bbfcac827d9524d42` | 28,213 | Adaptable | Historical-migration, 1.8-to-1.12, Legacy-entity-data | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0856 | `crates/horizon-world/src/datafix/fixes_mid.rs` | `a398049621ad79fa799128fe443c99f55add6ce0` | 62,399 | Adaptable | Historical-migration, 1.15/1.16, World-and-entity-fixes | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0857 | `crates/horizon-world/src/datafix/fixes_old.rs` | `f69e6bb9fb9191884a26cffc716075eafa791616` | 24,308 | Adaptable | Historical-migration, Versioned-fixes, Legacy-save-chain | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0858 | `crates/horizon-world/src/datafix/items.rs` | `91490c03b9da895bec2b9d51815e65fcaef250e9` | 46,587 | Adaptable | Item-migration, Data-components, Legacy-item-tags | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0859 | `crates/horizon-world/src/datafix/json.rs` | `7586a24474c13146eeae0c44804a93e6756604d2` | 21,751 | Adaptable | Java-compatibility, JSON-NBT, Text-components | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0860 | `crates/horizon-world/src/datafix/mod.rs` | `f70dbcc93455df52de22413f611eb1bcc04b36b0` | 15,380 | Adaptable | DataFixer-core, Schema-graph, Version-ceiling | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0861 | `crates/horizon-world/src/datafix/progress.rs` | `de254d8c3e43cbc9cba7c5824362ecd516744118` | 9,344 | Unnecessary | Progress-reporting, Background-upgrade, UI-support | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0862 | `crates/horizon-world/src/datafix/schema.rs` | `53d58f181183277ddd75ca6566665515628b1425` | 37,567 | Adaptable | DataFixer-schema, Entity-types, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0863 | `crates/horizon-world/src/datafix/schema_flat.rs` | `37043fc9931d2231efaddb8d9763319397372874` | 20,101 | Adaptable | Legacy-schema, Flattened-state, Pre-1.14 | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0864 | `crates/horizon-world/src/datafix/single.rs` | `de4feee3ba746d8602e9667279b4b79ebbaa4608` | 8,189 | Adaptable | DataFixer-utility, Single-tag, Schema-application | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0865 | `crates/horizon-world/src/datafix/tables.rs` | `6647c57335912a0a10538481445f680b5ac99932` | 9,639 | Unnecessary | Exported-legacy-tables, Prepared-data, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0866 | `crates/horizon-world/src/datafix/tests.rs` | `bcbf383b6177d1e8ebc499fafacb118d4d146d3f` | 14,451 | Unnecessary | Test-only, DataFixer | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0867 | `crates/horizon-world/src/datafix/text.rs` | `0caca6d83306bd973f41d41b783038a713e0e93f` | 8,056 | Adaptable | Text-component, NBT-JSON, DataFixer | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0868 | `crates/horizon-world/src/datafix/world_upgrader.rs` | `facd2b5869ee14bc0f86dc66906d94278c13df82` | 23,726 | Adaptable | World-upgrade, Region-files, Cancellation, Transactional-safety | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0869 | `crates/horizon-world/src/datafix/world_upgrader_tests.rs` | `d370f360001598f6d41a43b0a76f9d61245d55aa` | 17,342 | Unnecessary | Test-only, World-upgrader, Concurrency | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0870 | `crates/horizon-world/src/dimension_type.rs` | `fe76506a881425161f981b9c664036cd6fc4a2be` | 30,007 | Adaptable | Dimension-registry, Version-specific, Environment-attributes | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0871 | `crates/horizon-world/src/dynamic_support.rs` | `3c37b0db77bee8b9c4c777faf8a6fcb6ec598474` | 10,088 | Adaptable | Voxel-shape, Dynamic-support, Later-block-filter | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0872 | `crates/horizon-world/src/edge_backoff.rs` | `4303b2d7436977993c53c24b884f060a45d633ee` | 3,609 | Adaptable | Entity-movement, Sneaking-edge, Collision-order | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0873 | `crates/horizon-world/src/effect_attribute_modifiers.rs` | `53aaac1629f0a72ddda2734b4fdb020480728162` | 4,740 | Adaptable | Status-effects, Attribute-modifiers, Iteration-order | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0874 | `crates/horizon-world/src/effect_notifications.rs` | `7b4559d97200df9d971d1eb2fea316ce0bf2cd1c` | 8,818 | Adaptable | Status-effects, Entity-events, Packet-order | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0875 | `crates/horizon-world/src/effect_particles.rs` | `a6c39689d698346cf0dcbef93ca39d9219c66a2d` | 4,560 | Adaptable | Particles, Registry-IDs, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |

## Checkpoint 0876–0900 — COMPLETE_STATIC (4/4 of grant)

25/25 sources read through EOF. The range covers effect synchronization, entity collision/fluid/movement, environment layers, fall damage, fluid state/flow/occupancy/shape, hunger and food persistence, free-space and ground support, heightmaps, holder sets and interaction ray shapes. Newer Environment Attributes/timeline, component food hooks and custom mod-fluid/NeoForge holder-set extensions are excluded from the Vanilla 1.20.1 baseline; core entity/fluid/food/heightmap behaviour is adaptable only after target registry and algorithm parity.

| ID | Source path | Blob SHA | Bytes | Primary decision | Qualifiers | Ledger file | Status |
|---:|---|---|---:|---|---|---|---|
| 0876 | `crates/horizon-world/src/effect_sync.rs` | `6b56efa028b6ea706c502722010927039647ffbd` | 6,748 | Adaptable | Status-effects, Client-sync, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0877 | `crates/horizon-world/src/entity_collision.rs` | `8ef42b648946f81a2f12d086a2fb38b09786560f` | 2,694 | Adaptable | Entity-collision, Query-order, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0878 | `crates/horizon-world/src/entity_fluid.rs` | `a4c64e357070dcf09f8aa52abf8f91da38444932` | 16,671 | Adaptable | Fluid-immersion, Chunk-scan, Query-budget | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0879 | `crates/horizon-world/src/entity_fluid_tick.rs` | `22e6fd4d26ce3c67acab376b993aa8104b43f6fb` | 2,383 | Adaptable | Fluid-entry, Tick-order, Random-events | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0880 | `crates/horizon-world/src/entity_move.rs` | `c28bc36353fc174b4f10cda7169b4925dd875024` | 8,489 | Adaptable | Entity-movement, Mutation-order, Collision | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0881 | `crates/horizon-world/src/entity_obstruction.rs` | `aac2306b65193e71be487eb7d6cad57bd27cdea5` | 2,524 | Adaptable | Entity-obstruction, Vehicle-hierarchy, World-collision | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0882 | `crates/horizon-world/src/environment_attributes.rs` | `8f2712fd86ceca23ff4871298a55dc274b142750` | 31,428 | Unnecessary | Post-1.20.1, Environment-attributes, Registry-extension | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0883 | `crates/horizon-world/src/environment_system.rs` | `7daa9b066dba17c3259942aef58c0f521a03ac8e` | 15,665 | Unnecessary | Post-1.20.1, Environment-layers, Weather | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0884 | `crates/horizon-world/src/environment_timeline.rs` | `519d5da979732ba6382f9bfba3f38fcdf9446502` | 19,288 | Unnecessary | Post-1.20.1, Timeline, Easing-curves | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0885 | `crates/horizon-world/src/extra_items.rs` | `69c2f04927ffa7492d9e87d54416ab54e75db4e7` | 925 | Unnecessary | Data-components, Post-1.20.1, Item-use | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0886 | `crates/horizon-world/src/fall_damage.rs` | `d3a1dca4265ec7ea9c60a293759a8d0b12d4d4a2` | 1,826 | Adaptable | Fall-damage, Entity-state, Callback-order | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0887 | `crates/horizon-world/src/fluid.rs` | `ccdf6da4e40fe0dab4a6ff3524f8a392ab369d06` | 27,011 | Adaptable | Fluid-state, Mod-fluid-extension, Registry-identity | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0888 | `crates/horizon-world/src/fluid_box.rs` | `5632b652988680dba02ee25632fba22571765608` | 3,808 | Adaptable | Fluid-query, Entity-bounds, Boat-waterline | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0889 | `crates/horizon-world/src/fluid_definitions.rs` | `b1ef89eafd9e99ee7f88b59b8f0d22e6bf37049e` | 6,485 | Adaptable | Fluid-registry, Prepared-data, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0890 | `crates/horizon-world/src/fluid_flow.rs` | `272a51dae2831a85d29f6d16b44ad5fe5b05adc7` | 3,743 | Adaptable | Fluid-flow, Floating-point-order, Neighbor-query | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0891 | `crates/horizon-world/src/fluid_occupancy.rs` | `4432eca3b3337aed1935ce4a2918eeaf14adff45` | 5,690 | Adaptable | Fluid-occupancy, Chunk-sections, Query-budget | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0892 | `crates/horizon-world/src/fluid_shape.rs` | `68f6cb8cd20f7d942c5a7189e4e27cf519b476f3` | 1,860 | Adaptable | Fluid-shapes, Cache-identity, Voxel-geometry | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0893 | `crates/horizon-world/src/food.rs` | `77c931d6f0ef710c78517d9901286ee586529e79` | 4,590 | Adaptable | FoodData, Hunger, Float-order | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0894 | `crates/horizon-world/src/food_properties.rs` | `284179237984d44a6e065fd6d766f54b104e368d` | 2,866 | Unnecessary | Data-components, Post-1.20.1, Consume-listeners | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0895 | `crates/horizon-world/src/food_storage.rs` | `4301e65b4f72eb6b0130ad5657d6636e7327d97a` | 2,004 | Adaptable | Player-NBT, FoodData, Persistence | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0896 | `crates/horizon-world/src/free_space.rs` | `0d0b48d0fdc7255eb37245f255312f77a8f305fd` | 1,495 | Adaptable | Entity-collision, Fluid-occupancy, Query-budget | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0897 | `crates/horizon-world/src/ground_support.rs` | `e3d761d2d5088cea4bca7694022cbefe9e02de29` | 3,583 | Adaptable | Ground-state, Supporting-block, Collision-order | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0898 | `crates/horizon-world/src/heightmap.rs` | `517902dbbb8759b9972a03eafb5956b16ee9f46e` | 9,321 | Adaptable | Heightmap, Packed-storage, Worldgen | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0899 | `crates/horizon-world/src/holder_set.rs` | `48079e2c983abbca11770e6fbd5d3f89e60091d7` | 8,795 | Adaptable | Registry-holder-set, NeoForge-extension, Ordering | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0900 | `crates/horizon-world/src/interaction_shapes.rs` | `21123738bc63cb7c0762a87de92fbd8e76f12a03` | 2,395 | Adaptable | Interaction-shapes, Ray-clipping, Registry-identity | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |

## Architecture discovery materials

- Method: `ARCHITECTURE_DISCOVERY.md`
- Structural inventory: `STARLING_SOURCE_INVENTORY.md`
- Complete path/object manifest: `STARLING_TREE_MANIFEST.tsv`
- Inventory pin: `0e5bb58a44efa8e38ee067172a11e3c573829976` / tree `6acb102d50d80693b093ea955441659e2e438a09`
- Inventory scope: 12,916 Git entries (11,727 blobs, 1,189 trees), complete and not truncated.
- Inventory-creation status: metadata-only structural discovery; no source content was reviewed during that earlier inventory step. Current review progress is tracked below.
- These artifacts are metadata-only structural discovery, not source-content review or runtime evidence.

## Initial readiness snapshot — 2026-11-28 (historical)

| Gate | State | Evidence required |
|---|---|---|
| Project target and device baseline | CONFIRMED | Minecraft 1.20.1 Vanilla; Galaxy A22 4G / 6 GB RAM / 128 GB |
| Source commit/tree pin | REVERIFIED AT GLOBAL QA | Commit SHA, tree SHA, entry count, \`truncated:false\` |
| Structural source inventory | COMPLETE | `STARLING_SOURCE_INVENTORY.md` and `STARLING_TREE_MANIFEST.tsv` |
| Selected source-review scope | HISTORICAL SETUP SNAPSHOT | The initial 200-path freeze was the first tranche only; see Current audit status and the Master Register for current scope |
| Ledger schema | DEFINED | \`AUDIT_LEDGER_TEMPLATE.md\` |
| QA method | DEFINED | \`AUDIT_QA_LOG.md\` and protocol checks |
| Media evidence policy | DEFINED | \`AUDIT_MEDIA_ARCHIVE.md\` |
| Architecture-discovery method | PREPARED | `ARCHITECTURE_DISCOVERY.md`; source review has begun, architecture maps remain unstarted |
| Dependency/runtime/Android maps | NOT STARTED | Authorized source review and evidence-backed traces |
| Architecture-pillar map | NOT STARTED | Discovery evidence and reviewed pillar specifications |
| Branch protection settings | WAIVED BY USER | User inspected Branch protection rules and Rulesets; no rules exist. User explicitly declined creating any. Use only operational safeguards in Protocol §10; do not alter settings. |
| Implementation | NOT AUTHORIZED | Pillar map and explicit implementation approval |

## Initial grant records — historical (0001–0200)

**Historical first-grant Ledger:** `AUDIT_LEDGER_1_200.md` covers the initial 200-file grant only. The current active Ledger is `AUDIT_LEDGER_801_1000.md` for IDs 0801–0900. It contains all records 0001–0200 (200 records) in sequence. All 200 records are COMPLETE_STATIC; all eight 25-file checkpoints passed read-back QA and the global cross-document audit; no selected file remains. No runtime/test claim is made.

| Selection positions | Selected | Reviewed | Status |
|---|---:|---:|---|
| 0001–0025 | 25 | 25 | COMPLETE_STATIC — **PASS** |
| 0026–0050 | 25 | 25 | COMPLETE_STATIC — **PASS** (read-back verified at `2808637d1989310a974a9c995381a9e228dc828a`) |
| 0051–0075 | 25 | 25 | COMPLETE_STATIC — **PASS** (read-back verified at `5799b956be52820347dd4ca84afb4abdf1608f16`) |
| 0076–0100 | 25 | 25 | COMPLETE_STATIC — **PASS** (read-back verified at `4a2759923ddffc39a0ab12d83c34c3d5d418c84b`) |
| 0101–0125 | 25 | 25 | COMPLETE_STATIC — **PASS** (post-correction read-back verified at `fef24d4622468acf708f3f892ffbd6983b7c662c`) |
| 0126–0150 | 25 | 25 | COMPLETE_STATIC — **PASS** (read-back verified at `5430a33499a1bf82d50b5a64c40af97231651b90`) |
| 0151–0175 | 25 | 25 | COMPLETE_STATIC — **PASS** (read-back verified at `a6dc6a191b2578d654799be5a2d5e4e55bffdc0a`) |
| 0176–0200 | 25 | 25 | COMPLETE_STATIC — **PASS** (read-back verified at `09d0824638c1b7d1db002de058841d6e3c578c55`) |
| **Total** | **200** | **200** | **200 recorded; global QA PASS** |

## Decision changes and corrections

Never overwrite an earlier decision without an auditable correction. Add a QA event, update the Ledger, and then update this Index. Keep the Index as a compact summary, not a substitute for source evidence.

## Second authorization — Exceptional 100 (IDs 0201–0300)

User authorization issued 2026-11-29 for exactly 100 additional Starling source files. This authorization continues global IDs after 0200; it does not reset numbering.

- Selection: `STARLING_REVIEW_SELECTION_0201_0300.tsv` — 100 frozen unique paths with source SHA and byte size.
- Register: `STARLING_SELECTION_REGISTER_0201_0300.md`.
- 200-record Ledger: `AUDIT_LEDGER_201_400.md` (this 100-file grant fills IDs 0201–0300, its first half).
- Focus: game entry, core primitives, protocol wire/adapter, world/chunk state, items/assets.
- Source pin remains Starling commit `0e5bb58a44efa8e38ee067172a11e3c573829976`, tree `6acb102d50d80693b093ea955441659e2e438a09`.
- Current status: 100/100 COMPLETE_STATIC; all four 25-file checkpoints read-back QA PASS. The 100-file authorization 0201–0300 is complete. IDs 0301–0400 remain unauthorized pending a separate user grant.
- At the original scope-freeze moment, 0/100 source contents had been reviewed. Subsequent checkpoint records and read-back QA below supersede that historical state.
- Previous grant 0001–0200 remains complete and globally QA PASS. Do not reopen it except for a separately logged correction.


### Checkpoint status — Exceptional 100
| IDs | Count | COMPLETE_STATIC | QA |
|---|---:|---:|---|
| 0201–0225 | 25 | 25 | **PASS** — read-back verified at `b8e42b7f2f44d668dec6c457ba06a29095653db6` |
| 0226–0250 | 25 | 25 | **PASS** — read-back verified at `9edc6e5183aa6027ba662d642c4f24e69e8698d6` |
| 0251–0275 | 25 | 25 | COMPLETE_STATIC — **PASS** (read-back verified at `196fce962f2403bed893a7926cfe23c81d0f533f`) |
| 0276–0300 | 25 | 25 | COMPLETE_STATIC — **PASS** (read-back verified at `d6b514ee8ae2f34dcd2e3066c6bef6eff913d3ae`) |
| **Total** | **100** | **100** | **All 100 records COMPLETE_STATIC; checkpoints 1–4 read-back QA PASS** |


## Third authorization — Exceptional 100 (IDs 0301–0400)

User authorization issued 2026-11-29 for exactly 100 additional Starling source files. This is the second half of the same 200-ID Ledger window 0201–0400; it does not create a new Ledger.

- Selection: `STARLING_REVIEW_SELECTION_0301_0400.tsv` — 100 frozen unique paths with exact pinned-tree SHA and byte size.
- Register: `STARLING_SELECTION_REGISTER_0301_0400.md`.
- Ledger: `AUDIT_LEDGER_201_400.md`; IDs 0201–0300 are complete and preserved; IDs 0301–0400 are the active grant.
- Focus: client-core data structures, keyboard/gamepad input, Android touch/HUD controls, world-to-render data flow, graphics setup and GPU submission.
- Scope freeze: 100 unique paths, none overlapping IDs 0001–0300. At this freeze commit, 0/100 source files in this grant had been read; all remain UNREVIEWED pending the four 25-file checkpoints.
- Checkpoint boundaries: 0301–0325, 0326–0350, 0351–0375, 0376–0400.
- Source pin remains `0e5bb58a44efa8e38ee067172a11e3c573829976` / tree `6acb102d50d80693b093ea955441659e2e438a09`.
- IDs 0401–0500 are outside authorization and must not be inspected.


### Checkpoint 1 — IDs 0301–0325 (review prepared; read-back pending)

| IDs | Selected | COMPLETE_STATIC | QA |
|---|---:|---:|---|
| 0301–0325 | 25 | 25 | **PASS** — independent read-back verified at `5649cee82622f79f3148e55dc8f5099dd38a9069` |
| 0326–0350 | 25 | 0 | UNREVIEWED |
| 0351–0375 | 25 | 0 | UNREVIEWED |
| 0376–0400 | 25 | 0 | UNREVIEWED |
| **New grant total** | **100** | **25** | **25/100 reviewed; checkpoint 1 PASS, three checkpoints remain** |

The 25 source files 0301–0325 were read completely from the pinned source commit and their 15-field records appended to `AUDIT_LEDGER_201_400.md`. This is static review only; the checkpoint's independent GitHub read-back QA is pending.


### Checkpoint 2 — IDs 0326–0350 (review prepared; read-back pending)

| IDs | Selected | COMPLETE_STATIC | QA |
|---|---:|---:|---|
| 0301–0325 | 25 | 25 | PASS |
| 0326–0350 | 25 | 25 | **PASS** — independent read-back verified at `a443d8669491e40b1a37cb7f903617b7f94aa15c` |
| 0351–0375 | 25 | 0 | UNREVIEWED |
| 0376–0400 | 25 | 0 | UNREVIEWED |
| **New grant total** | **100** | **50** | **50/100 reviewed; checkpoints 1–2 PASS, two checkpoints remain** |

The 25 source files 0326–0350 have been read completely from the pinned source commit and their 15-field records appended to `AUDIT_LEDGER_201_400.md`. This is static review only; independent GitHub read-back QA is pending.


### Checkpoint 3 — IDs 0351–0375 (review prepared; read-back pending)

| IDs | Selected | COMPLETE_STATIC | QA |
|---|---:|---:|---|
| 0301–0325 | 25 | 25 | PASS |
| 0326–0350 | 25 | 25 | PASS |
| 0351–0375 | 25 | 25 | **PASS** — read-back verified after TSV header repair at `d7155ba30a4d55abb4511a37541196c908161e89` |
| 0376–0400 | 25 | 0 | UNREVIEWED |
| **New grant total** | **100** | **75** | **75/100 reviewed; checkpoints 1–3 PASS, final checkpoint remains** |

The 25 source files 0351–0375 were read completely from the pinned source commit and their 15-field records appended to `AUDIT_LEDGER_201_400.md`. This is static review only; independent GitHub read-back QA is pending.


### Checkpoint 4 — IDs 0376–0400 (source review completed; read-back pending)

| IDs | Selected | COMPLETE_STATIC | QA |
|---|---:|---:|---|
| 0301–0325 | 25 | 25 | PASS |
| 0326–0350 | 25 | 25 | PASS |
| 0351–0375 | 25 | 25 | PASS |
| 0376–0400 | 25 | 25 | **Read-back pending** |
| **Grant total** | **100** | **100** | **100/100 source reviews complete; final checkpoint read-back pending** |

The final 25 records cover renderer binding cache, boot/surface setup, compositing/culling, flat draw submission, frame/output policy, frustum and in-flight tracking, output configuration, screenshot readback, resident sections, pipeline reuse and specialized terrain paths, upload staging, camera/world-view support, native world primitives, Android custom GPU drivers and graphics settings. All 25 selected files were read through EOF in non-overlapping chunks of at most 400 logical lines; every fetched source SHA matches the frozen selection and pinned Starling tree. Static review only: no tests, builds, APKs or device runs are claimed.

**Current scope boundary:** IDs 0401–0500 are not authorized and were not inspected. Keep main unchanged; work remains on audit/initial-review.


### Final reconciled status — 2026-11-30

| Window | Selected | COMPLETE_STATIC | Read-back QA |
|---|---:|---:|---|
| 0201–0300 | 100 | 100 | All four checkpoints PASS |
| 0301–0400 | 100 | 100 | All four checkpoints PASS; checkpoint 4 verified at review commit `d62d9bd345a3c758da2f7b33e45f384abbebe5e1` |
| **Ledger 0201–0400** | **200** | **200** | **Global structural and TSV cross-check PASS** |

The cumulative Ledger has 200 sequential 15-field records; both frozen TSVs have 100 unique COMPLETE_STATIC rows and 200 distinct source paths combined. No IDs beyond 0400 were reviewed. Static review only; no tests/build/APK/device execution.



## Fourth authorization — Exceptional 100 (IDs 0401–0500)

User authorization issued 2026-11-30 for exactly 100 additional Starling source files at the exceptional tier. This starts the next 200-ID Ledger window after the completed 0201–0400 window.

- Selection: `STARLING_REVIEW_SELECTION_0401_0500.tsv` — 100 frozen unique paths with exact pinned-tree SHA and byte size.
- Register: `STARLING_SELECTION_REGISTER_0401_0500.md`.
- Ledger: `AUDIT_LEDGER_401_600.md`; this grant authorizes only IDs 0401–0500, the first half of the 200-ID window.
- Focus: remaining GPU render-core sources under `crates/horizon-client-render/src/gfx/**`, using the next 100 unreviewed blobs in case-sensitive ordinal path order after subtracting all prior 400 selected paths.
- Scope freeze: 100 unique paths, disjoint from IDs 0001–0400; at this freeze commit, 0/100 files have been source-reviewed and all are UNREVIEWED.
- Checkpoints: 0401–0425, 0426–0450, 0451–0475 and 0476–0500.
- Source pin remains `0e5bb58a44efa8e38ee067172a11e3c573829976` / tree `6acb102d50d80693b093ea955441659e2e438a09`.
- Historical boundary notes saying 0401–0500 were unauthorized describe the state before this new grant and are superseded by this entry.


## Exceptional authorization 0401–0500 — checkpoint 1 (0401–0425)

- Scope: 25/100 source files statically read through EOF; source SHA and byte size matched the pinned tree.
- Ledger: `AUDIT_LEDGER_401_600.md`, the one 200-ID window 0401–0600; currently 25 records 0401–0425 only.
- TSV: 0401–0425 COMPLETE_STATIC; 0426–0500 remain UNREVIEWED. IDs 0501–0600 remain outside current authorization.
- Findings: CPU fallback and bounded GPU work, explicit section invalidation revisions, reusable scratch, diagnostic/pixel-test patterns; shader packs/HDR/OptiFine effects and material tables remain optional or version-bound.
- Long files were read in consecutive chunks of at most 400 logical lines through EOF. Read-back QA is pending the post-commit verification.


- **Checkpoint 1 (0401–0425): PASS.** 25/25 files complete static review, 25 valid 15-field Ledger records and source SHA/size verified; read-back and branch guard passed at commit `29057af5649e90e3caa90184bdbd061e9874de95`.


## Exceptional authorization 0401–0500 — checkpoint 2 (0426–0450)

- 25 sources (0426–0450) read fully through EOF and appended to `AUDIT_LEDGER_401_600.md`; ledger now has 50 consecutive records in the 200-ID window 0401–0600.
- Selection status: IDs 0401–0450 COMPLETE_STATIC (50); 0451–0500 UNREVIEWED (50). IDs 0501–0600 remain unauthorized.
- Findings: CPU/GPU entity-skin path and CPU fallback; GPU culling depends on exact ABI/features; FSR 3.1 and HDR are advanced optional systems; HUD coverage is strictly capability-gated with a plain-path fallback.
- Independent read-back QA pending. No PASS is recorded until the commit and all changed artifacts are re-fetched and checked.


- **Checkpoint 2 (0426–0450): PASS.** 25/25 static reviews, 15-field records, TSV mapping, source SHA/size, read-back and branch ancestry verified at content commit `3d0acd90da90cbf7b832f94f117ac028a72b8d3e`.


## Exceptional authorization 0401–0500 — checkpoint 3 (0451–0475)

- Added 25 fully read source files (0451–0475) to `AUDIT_LEDGER_401_600.md`; cumulative 75 sequential records 0401–0475.
- TSV: IDs 0401–0475 COMPLETE_STATIC (75); 0476–0500 UNREVIEWED (25).
- Architectural findings: deterministic lightning geometry/cache, resource handoff and visibility-graph patterns; shader-pack mod pipelines/material/post/shadow/sky, LOD, OIT and depth readback remain optional/version-bound. Atlas stitch/midpoint/ownership tests offer resource-loading test patterns but require 1.20.1 fixtures.
- Checkpoint read-back QA pending until independent fetch verifies source SHA/size, headings, 15-field records, TSV and commit ancestry.


- **Checkpoint 3 (0451–0475): PASS.** 25/25 source files complete, 15-field Ledger/path/TSV checks pass, source metadata and independent read-back verified at `4adf7040015823307362fc8bf1b7535f45f253d3`.


## Exceptional authorization 0401–0500 — checkpoint 4 (0476–0500)

- IDs 0476–0500: 25/25 source files read completely through EOF and added to `AUDIT_LEDGER_401_600.md`; the 200-ID window now contains exactly 100 consecutive entries 0401–0500 (the current exceptional grant's full 100).
- Selection TSV: IDs 0401–0500 COMPLETE_STATIC (100); no rows remain pending. IDs 0501–0600 remain unauthorized.
- Findings: entity/native-vs-pack separation, per-entity motion and hand/item runs; bounded image/target formats; post-processing clear/flip/depth/mip and buffer ownership; GPU feature limits should disable optional features without discarding core paths. Most pack_post and Iris/OptiFine compatibility tests are not Vanilla APIs.
- Checkpoint 4 read-back QA pending; append PASS only after independent retrieval and cross-check of all 100 records/TSV/source metadata/commit parent/main.


## Exceptional authorization 0401–0500 — final QA

- **100/100 COMPLETE_STATIC; 4/4 checkpoints PASS.** IDs 0401–0425, 0426–0450, 0451–0475 and 0476–0500 independently passed source/ledger/TSV/read-back checks. Final content commit: `ec4a22bb7ab27a34a20c39a890aa7dd1d92aea80`; final PASS entry is committed separately.
- Ledger: `AUDIT_LEDGER_401_600.md` contains exactly IDs 0401–0500 so far. IDs 0501–0600 remain unauthorized.


## Fifth authorization — Exceptional 100 (IDs 0501–0600)

User authorization issued 2026-11-30 for exactly 100 additional source files. This fills the second half of the 200-ID Ledger window `AUDIT_LEDGER_401_600.md`.

- Frozen selection: `STARLING_REVIEW_SELECTION_0501_0600.tsv` — 100 unique paths, SHA and exact byte-size values from the immutable source tree.
- Register: `STARLING_SELECTION_REGISTER_0501_0600.md`.
- Selection rule: first 100 unreviewed blob paths in ordinal order under `crates/horizon-client-render/src/**`, excluding all previous 500 selected paths. The previous grant left 60 paths in `src/gfx/**`; this tranche therefore continues through the remaining gfx paths and broadens to other client-render modules.
- Group: `01-client-integration`; status at freeze 0/100 reviewed, all UNREVIEWED.
- Checkpoints: 0501–0525, 0526–0550, 0551–0575, 0576–0600.
- Source pin remains `0e5bb58a44efa8e38ee067172a11e3c573829976` / tree `6acb102d50d80693b093ea955441659e2e438a09`.
- This authorization does not extend beyond ID 0600, does not alter `main`, and does not authorize implementation.


## Fifth exceptional authorization 0501–0600 — checkpoint 1 (0501–0525)

- 25/25 files (0501–0525) read completely through EOF; source path/SHA/byte-size match frozen TSV and pinned Starling tree.
- Added 25 records to the existing 200-ID window `AUDIT_LEDGER_401_600.md`; cumulative ledger now contains 125 records, IDs 0401–0525.
- Selection TSV `STARLING_REVIEW_SELECTION_0501_0600.tsv`: 0501–0525 COMPLETE_STATIC; 0526–0600 remain UNREVIEWED.
- Findings: Android input state/reset; borrowed lifecycle contexts; versioned asset registry/render-store split; bounded atlas handling; async audio/auth; Unicode shaping; biome persistence; generation-safe block entity leases and attachment lifecycle; section-local render caching and direct/cache parity tests.
- CEM/OptiFine paths, 26.3 registry data and shader/render ABI remain optional or version-specific and are not assumed Vanilla 1.20.1 behavior.
- Checkpoint read-back QA pending until independent fetch validates all five changed files and commit ancestry.


- **Checkpoint 1 of grant 0501–0600 (0501–0525): PASS.** 25/25 files read through EOF, Ledger fields/paths and TSV verified, pinned source SHA/byte sizes matched, and independent read-back passed at content commit `847f478bb2ee98fe389868012441336361acc3a8`.


## Fifth exceptional authorization 0501–0600 — checkpoint 2 (0526–0550)

- IDs 0526–0550: 25 additional sources read completely through EOF; path/SHA/exact byte sizes matched frozen TSV and pinned Starling tree.
- Ledger `AUDIT_LEDGER_401_600.md` now contains 150 consecutive records 0401–0550 in the same 200-ID window.
- Grant TSV: 0501–0550 COMPLETE_STATIC (50); 0551–0600 UNREVIEWED (50).
- Core candidates: block-state snapshots, border and break decal rendering, brewing/potions, chat/command UI, chunk entity schema, collision/containers/clouds. Optional/version-bound systems: BlueMap, CIT/OptiFine and CTM, carrier-transfer fences, shader-pack GLSL conversion. 1.20.1 data/protocol parity remains blocked pending authoritative target evidence.
- Checkpoint read-back QA pending until five artifact SHAs/content, ledger fields/paths, source metadata, commit ancestry and main are independently verified.


- **Checkpoint 2 of grant 0501–0600 (0526–0550): PASS.** 25/25 files read through EOF; Ledger paths/15-field schema, TSV states, source SHA/byte size, exact file change list, parent and independent read-back verified at content commit `dd3a8a69281710f12e96c39908017affea6e9a66`.


## Fifth exceptional authorization 0501–0600 — checkpoint 3 (0551–0575)

- IDs 0551–0575: 25 additional sources read completely through EOF; paths/SHA/exact byte sizes match frozen selection and pinned source tree.
- The same 200-ID ledger `AUDIT_LEDGER_401_600.md` now contains 175 sequential records 0401–0575.
- Current grant TSV: 0501–0575 COMPLETE_STATIC (75); 0576–0600 UNREVIEWED (25).
- Findings: crash diagnostics, dimension/environment/fog transitions, deterministic effect ticks, entity shader/font provider paths, optional Fusion/Polytone/dynamic light/fluid extensions and pack-post image-format/history tests. 1.20.1 simulation/render data must be re-derived; optional pack features remain isolated.
- Checkpoint read-back QA pending until five artifacts, record fields/paths, TSV/source metadata, commit ancestry and main are independently verified.


- **Checkpoint 3 of grant 0501–0600 (0551–0575): PASS.** All 25 source SHAs and byte sizes, Ledger paths and 15-field records, TSV states, unique/disjoint selection paths, exact five-file content commit, parent and independent read-back were verified. Content commit: `0b0476daf6aa646d1753534481b70a5ec2bdd752`.
- **Current grant progress:** 75/100 COMPLETE_STATIC; IDs 0576–0600 (25 files) remain UNREVIEWED. Main remains unchanged at `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`.


## Fifth exceptional authorization — checkpoint 4 (0576–0600)

- IDs 0576–0600: 25 sources reviewed through EOF; metadata matches the pinned Starling tree. Ledger checkpoint content has been staged in `AUDIT_LEDGER_401_600.md`.
- Coverage includes shader-pack regression contracts for packed/SNORM formats, sky/weather/depth, terrain parts and sampler fallbacks; implementation modules for shadow targets, sky geometry, custom textures and GPU timing.
- These files document Horizon/Starling shader-pack and client-render behavior, not proof of Vanilla 1.20.1 parity. Preserve optional shader-pack behavior as an isolated layer; re-derive vanilla rendering, resource formats and target-version interfaces from authoritative 1.20.1 sources.
- **Checkpoint read-back QA pending.** The 100-file authorization 0501–0600 is not complete until IDs 0576–0600 pass independent GitHub read-back.
- Static review only; embedded tests were not executed; no build/APK/install/device gameplay.


## Exceptional authorization 0501–0600 — COMPLETE

- Checkpoint 4 (0576–0600) read-back QA: **PASS**. Content commit: `6e06ac70bc0233b9a30583b5f5a40d5526bec34a`.
- Grant ledger: 200 sequential records 0401–0600. Grant TSV: 100/100 COMPLETE_STATIC.
- Global selection manifests: 600 IDs and 600 paths, all unique and without overlap.
- Branch `audit/initial-review` only. Main remains `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`.
- No authorization beyond ID 0600 is active; a new explicit grant is required before further source review.
- Static review only; tests/build/APK/device execution not performed.


## Active exceptional authorization 0601–0700 — scope frozen (2026-12-01)

- User grant: exactly 100 files, IDs 0601–0700.
- Frozen selection: `STARLING_REVIEW_SELECTION_0601_0700.tsv`; 100 unique paths, all matched to the immutable Starling tree by path/SHA/byte-size.
- Prior global review records: 600 complete records, 600 unique source paths. New grant is selected but has 0 reviewed records at freeze.
- Active 200-ID Ledger window: `AUDIT_LEDGER_601_800.md`. This file covers 0601–0800; only 0601–0700 are currently authorized.
- Checkpoints: 0601–0625, 0626–0650, 0651–0675, 0676–0700.
- Scope remains limited to the frozen manifest; no path outside it may be inspected under this grant.
- Static review only; no tests/build/APK/install/device gameplay are claimed.

## Exceptional authorization 0601–0700 — checkpoint 1 (0601–0625)

- **25/25 sources COMPLETE_STATIC**; all 25 were fully read. Long-file coverage is recorded as contiguous chunks through EOF; no tests were executed.
- New Ledger: `AUDIT_LEDGER_601_800.md`, now 25 records (0601–0625) in the 200-ID window 0601–0800. The remaining half, 0701–0800, is still unauthorized.
- Selection TSV: 0601–0625 COMPLETE_STATIC; 0626–0700 UNREVIEWED.
- Canonical Index rows for the checkpoint (one per detailed Ledger record):

| ID | Source path | Blob SHA | Bytes | Primary decision | Qualifiers | Ledger file | Status |
|---:|---|---|---:|---|---|---|---|
| 0601 | `crates/horizon-client-render/src/gfx/pack_uniforms.rs` | `a3fc6bd3c4d9bcdec701ce2c9156e526c65c033d` | 120,213 | Unnecessary | Version-specific, Shader-pack-specific, Reference | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0602 | `crates/horizon-client-render/src/gfx/pack_uniforms/ftransform_test.rs` | `c9f6e2c365b76ee0149a0e482bc7060dd19a35af` | 9,032 | Unnecessary | Test-only, GPU-dependent, Shader-pack-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0603 | `crates/horizon-client-render/src/gfx/pack_weather.rs` | `69d225293b936473ea69ef8d1337ab9dc0e85b02` | 10,121 | Unnecessary | Optional-future, Shader-pack-specific, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0604 | `crates/horizon-client-render/src/gfx/page_runs.rs` | `b7b04f14b804b1927e2a14f425c8ac94df3bc831` | 7,858 | Adaptable | Renderer-optimization, Version-specific, Reference | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0605 | `crates/horizon-client-render/src/gfx/panorama.rs` | `adf52c353585d0851aed616f341abaffa6d559f6` | 27,015 | Adaptable | Version-specific, Android-memory-bounded, License-review-required, Reference | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0606 | `crates/horizon-client-render/src/gfx/panorama.wgsl` | `63502d0cdde9728e6d01d3f2df383f5d255eaf5b` | 831 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0607 | `crates/horizon-client-render/src/gfx/pass_timing_api.rs` | `1108edb959ed630643897c3931c272bac0ff9c10` | 6,621 | Unnecessary | Optional-future, Diagnostics, GPU-feature-sensitive | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0608 | `crates/horizon-client-render/src/gfx/prepared_model.rs` | `28d3f3345ea9b6530002b7048c23b9ea589e1888` | 28,412 | Adaptable | Optional-future, GPU-resource-sensitive, Version-specific, Reference | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0609 | `crates/horizon-client-render/src/gfx/ray_query.rs` | `c42e3da141d5ebe116a4e53b3d3b46ec9b4fede9` | 5,988 | Unnecessary | Optional-future, Experimental, GPU-feature-sensitive | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0610 | `crates/horizon-client-render/src/gfx/ray_scene.rs` | `2935e91fd019ebfa8c7c1243f85f7aa8e4f9be34` | 20,099 | Unnecessary | Optional-future, Experimental, GPU-memory-sensitive | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0611 | `crates/horizon-client-render/src/gfx/rt.rs` | `85df69325b3c668e85b754be1c117dcb08201c67` | 18,329 | Unnecessary | Optional-future, Experimental, Shader-pack-specific, GPU-memory-sensitive | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0612 | `crates/horizon-client-render/src/gfx/screenshot.rs` | `0b339acf44a9f49016517a7ecfaa10a151eb8d66` | 16,475 | Adaptable | Security-sensitive, Version-specific, Reference | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0613 | `crates/horizon-client-render/src/gfx/screenshot_readback.rs` | `4de6820ceab4e2ce64c90fec0bc83d43c6f506b3` | 9,252 | Unnecessary | Optional-future, GPU-dependent, Threading-sensitive | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0614 | `crates/horizon-client-render/src/gfx/section_fade.rs` | `f18ecb68824c5ece531d0800080a19226c7ba804` | 2,684 | Adaptable | Version-specific, Shader-coupled, Reference | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0615 | `crates/horizon-client-render/src/gfx/solid_paths/tests.rs` | `0773e101d9b1425ee800973e28a72d9dfb840c03` | 28,267 | Unnecessary | Test-only, GPU-dependent, Renderer-optimization | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0616 | `crates/horizon-client-render/src/gfx/sprite_arrays_tests.rs` | `50bed31b356a4dbafe71684cb6659d946a98046a` | 7,199 | Unnecessary | Test-only, GPU-dependent, Fixture-only | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0617 | `crates/horizon-client-render/src/gfx/stars.rs` | `78a984786af6b6251e9dff95491f99ed242556f4` | 9,873 | Adaptable | Version-specific, Reference, GPU-pipeline-coupled | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0618 | `crates/horizon-client-render/src/gfx/stars.wgsl` | `777dc51b09ba1b257352fb9c699ea4d15a814d06` | 1,479 | Adaptable | Version-specific, Shader-coupled, Reference | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0619 | `crates/horizon-client-render/src/gfx/sunrise_fan.rs` | `06aa39dbdadb132f05db10b3c2de7507f6cf183b` | 10,692 | Adaptable | Version-specific, Shader-coupled, Reference | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0620 | `crates/horizon-client-render/src/gfx/terrain_gles.wgsl.inc` | `a8c55fd2e2bc67883fe12f3b97f87ed30c8728cf` | 3,272 | Adaptable | Android-specific, Driver-workaround, Shader-coupled, License-review-required | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0621 | `crates/horizon-client-render/src/gfx/test_gpu.rs` | `fdbb9a41eeb5b7ecabe65e1211f2cf069b9cec2f` | 6,403 | Unnecessary | Test-only, Fixture-only, Platform-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0622 | `crates/horizon-client-render/src/gfx/timing.rs` | `d90cd826b8a65c6f27979e24b88169a9c1006a19` | 15,423 | Unnecessary | Optional-future, Diagnostics, GPU-feature-sensitive | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0623 | `crates/horizon-client-render/src/gfx/translucency.rs` | `4c1ad66839147cd3d3f8824c0d5f5e053e38d534` | 5,356 | Adaptable | Version-specific, Renderer-core, Reference | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0624 | `crates/horizon-client-render/src/gfx/view_frustum.rs` | `71da9ffcf1ace75f7418f06ca80c2d7b37447055` | 10,270 | Adaptable | Renderer-core, Version-specific, Reference | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0625 | `crates/horizon-client-render/src/gfx/visbuffer.rs` | `9a9065b062b45a3b09c4cc674a433cb010adf45d` | 18,181 | Unnecessary | Optional-future, Performance-optimization, GPU-limit-sensitive | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
- Findings: optional Starling shader-pack uniforms and weather, page-run batching, title panorama and sky shaders, GPU timing/profiling, prepared entity instancing, experimental ray-query and two separately structured acceleration-scene paths, screenshot save/readback, section fade encoding, solid-path/sprite GPU regression fixtures, sky stars/sunrise geometry, GLES sprite sampling, translucency sorting, frustum culling and visibility-buffer optimization.
- Highest-value potential follow-ups for the core renderer: recover Minecraft 1.20.1 translucent sorting and frustum/depth semantics; re-derive section fade and sky behavior from the target version; keep optional pack/ray-query/visibility-buffer/timing work out of the first vanilla startup path.
- Risk notes retained for later caller audit: screenshot symlink TOCTOU/root trust; prepared-model vertex/range preconditions; page-run integer/group bounds; environment-driven ray-scene reach bounds; visbuffer page-buffer size and device limits.
- All source metadata was checked against the pinned tree before records were appended. This is static review only; no tests, build, APK, installation, device run or gameplay.

## Exceptional authorization 0601–0700 — checkpoint 2 (0626–0650)

- **25/25 sources COMPLETE_STATIC**; all 25 were fully read. Long files were read in contiguous, non-overlapping chunks of at most 400 lines through EOF; no binary files are in this checkpoint.
- New Ledger `AUDIT_LEDGER_601_800.md` now has 50 records (0601–0650) within its 200-ID window. Only IDs 0601–0700 are authorized; 0701–0800 remain unauthorized.
- Selection TSV: 0601–0650 COMPLETE_STATIC; 0651–0700 UNREVIEWED.
- Canonical Index rows for this checkpoint:

| ID | Source path | Blob SHA | Bytes | Primary decision | Qualifiers | Ledger file | Status |
|---:|---|---|---:|---|---|---|---|
| 0626 | `crates/horizon-client-render/src/gfx/weather.rs` | `a50448e0dc41e6cf16ba1ae0d676e845e4593440` | 22,500 | Adaptable | Renderer-feature, Version-specific, Shader-pack-interop | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0627 | `crates/horizon-client-render/src/gfx/wgsl_prefix.rs` | `03d84a56e41339a37abfce08c95673669c891637` | 4,424 | Unnecessary | Shader-pack-specific, Textual-rewrite, Compatibility-layer | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0628 | `crates/horizon-client-render/src/gfx/world_post.rs` | `0b6c818e3065315a42ed529000236426870bfd7b` | 39,255 | Adaptable | Renderer-core-later, GPU-memory-sensitive, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0629 | `crates/horizon-client-render/src/gfx/world_primitives.wgsl` | `f893d02ff0e452318d8fadf5f7cbef9e154b55c8` | 3,128 | Adaptable | Shader-coupled, Renderer-utility, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0630 | `crates/horizon-client-render/src/gfx/world_text.rs` | `cbe1f8e8171827f896f4aa5278788155aa504744` | 8,720 | Adaptable | Renderer-feature, Depth-order-sensitive, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0631 | `crates/horizon-client-render/src/graphics_preset.rs` | `16d98f5d389d80c142150c354ac2ea2ad28a2535` | 5,819 | Adaptable | Settings-layer, Version-specific, Device-policy | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0632 | `crates/horizon-client-render/src/graphics_style.rs` | `da83d9e9250e14d77253a72f5b4ad7aeaac57586` | 14,443 | Adaptable | UI-only, Theme-coupled, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0633 | `crates/horizon-client-render/src/graphics_ui.rs` | `8eb2c4880ccac8f26357bb4308635214770b55c9` | 137,081 | Rewrite required | Large UI subsystem, Version-specific, Capability-sensitive | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0634 | `crates/horizon-client-render/src/graphics_ui_hdr_tests.rs` | `f275382d612ab65ab9c0f3c393bf00df554177c6` | 15,261 | Unnecessary | Test-only, HDR-specific, Capability-fixture | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0635 | `crates/horizon-client-render/src/hdr.wgsl` | `4e4e971c53353d6416610f294acc286c52473841` | 18,817 | Unnecessary | Advanced-display, Platform-specific, Shader-critical | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0636 | `crates/horizon-client-render/src/hdr_calibration.rs` | `05968d3cb63747f0b1fefedc8a18e8d385edb474` | 21,413 | Unnecessary | Display-calibration, PC-window-specific, HDR-only | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0637 | `crates/horizon-client-render/src/hdr_light.wgsl` | `a8a70aa7289725334e7510d04310992d7377a1e0` | 4,504 | Unnecessary | HDR-only, Shader-contract-coupled, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0638 | `crates/horizon-client-render/src/hdr_stats.wgsl` | `f4ca3aaf9dc9d329db269a2657efed6504339e59` | 3,127 | Unnecessary | HDR-only, GPU-workload, Array-layout-coupled | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0639 | `crates/horizon-client-render/src/hud.wgsl` | `c9067069a80caad5b46008d430518764ede1456c` | 6,565 | Rewrite required | HUD-core-plus-optional, Shader-ABI, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0640 | `crates/horizon-client-render/src/hud/animate.rs` | `3cec883b042c2a9e19cf35a88240525fc7420b5f` | 2,435 | Adaptable | GUI-resource, Animation-state-coupled, Mod-extension | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0641 | `crates/horizon-client-render/src/hud/cit_glint.rs` | `b0754829398448b949906c9567c00da3f28d0064` | 23,485 | Unnecessary | Mod-compatibility, GPU-memory-bounded, API-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0642 | `crates/horizon-client-render/src/hud/coverage_tests.rs` | `5126a471d0853cde78f127e12530d6478d6b3539` | 15,488 | Unnecessary | Test-only, GPU-dependent, Coverage-regression | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0643 | `crates/horizon-client-render/src/hud/gui_sprite.rs` | `9fe0466d9de7f9ad1a5885a09afda65858ab767c` | 1,707 | Adaptable | Resource-lookup, Atlas-contract, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0644 | `crates/horizon-client-render/src/hud/menu_pictures.rs` | `039d8c08a6886a6a723f441381bd6ef847cf750d` | 1,969 | Adaptable | Menu-resource, Hard-coded-policy, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0645 | `crates/horizon-client-render/src/hud/model_reducing.rs` | `e8852a57ec2576f266220cbd4ce72ea92b95316f` | 4,377 | Adaptable | Android-memory-relevant, Quality-fallback, Resource-pack-sensitive | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0646 | `crates/horizon-client-render/src/hud/pack_text.rs` | `df980363ba5d6d660ceaccb5e60c4c8b5dfeaaaa` | 15,226 | Unnecessary | Resource-pack-specific, Shader-translation, GPU-ABI | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0647 | `crates/horizon-client-render/src/hud/pictures.rs` | `c06ce89562b865eda0f6ca3a12918366df231f70` | 7,559 | Adaptable | Lazy-resource, Weak-cache, GPU-limit-sensitive | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0648 | `crates/horizon-client-render/src/hud/pictures/tests.rs` | `4feaaa3242ee48822164c3956c178cbfd1d73cd4` | 3,878 | Unnecessary | Test-only, Resource-lifecycle | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0649 | `crates/horizon-client-render/src/hud/sprite_modifiers.rs` | `0d4fefbbc2717f68ca2fafcc9491692b192383a9` | 11,488 | Unnecessary | Mod-compatibility, Resource-pack-specific, UV/geometry-input | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0650 | `crates/horizon-client-render/src/hud_kit.rs` | `f29fa975bdd6563540917fdf39e53a5d5bac5b31` | 1,704 | Unnecessary | Overlay-toolkit, UI-only, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
- Decision totals for this checkpoint: 11 Adaptable, 12 Unnecessary, 2 Rewrite required.
- Findings span native weather, shader symbol prefixing, world post-processing, world primitives/text, graphics presets and settings UI, PC HDR output/calibration, GUI/HUD shaders, animation, CIT glints, resource-pack text, lazy GUI picture management, sprite modifiers and an optional overlay kit.
- Higher-value Android/Vanilla follow-ups: keep HDR/CIT/Polytone/pack-text and advanced post effects out of the first startup path; prioritize a small 1.20.1 settings surface, correct basic HUD atlas/animation, weather pass and resource lifetime under mobile limits.
- Risks retained for later caller/device audit: quad count invariant in weather; textual shader prefix transform; TAA history on moving geometry and resource allocation fallback; degenerate line inputs; translucent text depth writes; HDR display/format assumptions; sprite-array indices; animation millis/atlas rectangles; weak cache negative entries; atlas reduction arithmetic and alias protection; unbounded sprite modifier UV/offset reliance on parser.
- All source path/SHA/byte-size metadata matches the pinned tree. Static review only; embedded tests were inspected but not run. No build/APK/install/device/gameplay results are claimed.

## Exceptional authorization 0601–0700 — checkpoint 3 (0651–0675)

- **25/25 sources COMPLETE_STATIC.** Eleven text/code sources, one complete MIT license notice and 13 PNG assets were inspected.
- All 13 PNG files were fetched as complete Base64 Git blobs, decoded and visually inspected; binary SHA and exact bytes match the pinned Git tree and TSV. Images are JEI recipe UI controls/backgrounds: button states, config wrench, navigation arrows, list badge, ingredient slot, tooltip tile, recipe preview, scrollbar track/thumb and search background.
- License: jei_recipes/LICENSE.txt contains an MIT notice with copyright mezz (2014–2015), requiring retention of copyright and permission text. The file does not itself prove a separate provenance chain for each PNG.
- Ledger AUDIT_LEDGER_601_800.md now has 75 records in the 200-ID window 0601–0800; IDs 0676–0700 are the only remaining authorized records. IDs 0701–0800 remain unauthorized.
- TSV: 0601–0675 COMPLETE_STATIC (75), 0676–0700 UNREVIEWED (25).
- Canonical Index rows for this checkpoint:

| ID | Source path | Blob SHA | Bytes | Primary decision | Qualifiers | Ledger file | Status |
|---:|---|---|---:|---|---|---|---|
| 0651 | `crates/horizon-client-render/src/hud_kit/fit.rs` | `361fdb3567fcb1d7de0aa282552b8747a12d2bd5` | 11,772 | Adaptable | UI-only, Font/bidi-coupled, Geometry-input | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0652 | `crates/horizon-client-render/src/hud_kit/hint.rs` | `1cfc6c9c6bde434a8a6d3a1d3892ed87b052b93d` | 15,584 | Adaptable | Optional-overlay, Gamepad/UI, Atlas-coupled | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0653 | `crates/horizon-client-render/src/hud_kit/icon.rs` | `6a559ab1ac5046eabb71cc64032a4449f7d67997` | 8,908 | Adaptable | UI-abstraction, Gameplay-trait-boundary, Atlas-coupled | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0654 | `crates/horizon-client-render/src/hud_kit/motion.rs` | `ad2a3a9fa17da296cb121ac255df60c7553de5f8` | 8,527 | Adaptable | UI-animation, Theme-coupled, Time-source | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0655 | `crates/horizon-client-render/src/hud_kit/plate.rs` | `0cf860cc817bd55e1ff63f9e0f630ccab7e239c9` | 2,485 | Adaptable | UI-only, Theme-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0656 | `crates/horizon-client-render/src/hud_kit/room.rs` | `9a47742b4a48d59fd3cf92c7552d6a9ff3b7ac43` | 6,180 | Adaptable | HUD-layout, Caller-invariant, UI-only | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0657 | `crates/horizon-client-render/src/hud_kit/shapes.rs` | `eb977959b89a0c7a8d7a3c002c8b5c92400a673a` | 17,974 | Adaptable | UI-geometry, Vertex-layout-coupled | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0658 | `crates/horizon-client-render/src/hud_kit/tabs.rs` | `d802467786ce41f518d25a066d699d88e069dbf9` | 25,320 | Adaptable | UI-navigation, Theme-coupled, Caller-input | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0659 | `crates/horizon-client-render/src/hud_overlays.rs` | `bc68006c3b28bb14db3cd490f01e1d63a3a2f5c0` | 58,340 | Rewrite required | Gameplay-HUD, Version-specific, Mod-input-sensitive | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0660 | `crates/horizon-client-render/src/inventory_effects.rs` | `ec42fae5d24be4b98fad732237d40671fc7ab308` | 11,642 | Adaptable | Inventory-HUD, Localization, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0661 | `crates/horizon-client-render/src/java_text.rs` | `47a35372999b5bdc5841c06cbd840c16e24ad6d7` | 15,372 | Rewrite required | Compatibility-critical, Parser-correctness, Unicode | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0662 | `crates/horizon-client-render/src/jei_recipes/LICENSE.txt` | `ec2d94f07d3c3772386e0bd018c56861c92ff53b` | 1,076 | Adaptable | License-notice, Provenance-limited | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0663 | `crates/horizon-client-render/src/jei_recipes/button_disabled_v2.png` | `1e36ce40e03150a6fb2a5f4a7b7abbc538b958dd` | 200 | Adaptable | Binary-image, JEI-specific, License-check | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0664 | `crates/horizon-client-render/src/jei_recipes/button_enabled_v2.png` | `f9849151553dcf7c4794ce78913ee6b6e3b0b5e0` | 276 | Adaptable | Binary-image, JEI-specific, License-check | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0665 | `crates/horizon-client-render/src/jei_recipes/button_highlight_v2.png` | `59fbf1025eca727953650ac58e97d8c4d7747c67` | 284 | Adaptable | Binary-image, JEI-specific, Input-state | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0666 | `crates/horizon-client-render/src/jei_recipes/config_button.png` | `cf3b3e54b8f33260581d498d74b87412f785bb1e` | 169 | Adaptable | Binary-image, JEI-specific, License-check | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0667 | `crates/horizon-client-render/src/jei_recipes/icons/arrow_next_v2.png` | `2cf2ce251661cbf7c6c9decddf422653e50b9a96` | 113 | Adaptable | Binary-image, JEI-specific, Low-resolution | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0668 | `crates/horizon-client-render/src/jei_recipes/icons/arrow_previous_v2.png` | `be4a8a66431e4d0b6aad9a131e06ebbdb12f6fad` | 107 | Adaptable | Binary-image, JEI-specific, Low-resolution | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0669 | `crates/horizon-client-render/src/jei_recipes/icons/list_badge.png` | `268e3bd7b146bfb6eb3fb8c43d5f994a495354cc` | 90 | Adaptable | Binary-image, JEI-specific, Low-resolution | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0670 | `crates/horizon-client-render/src/jei_recipes/ingredient_list_slot_background_v2.png` | `5efbd42887bcfb8a5626da2b14f009e728f81b07` | 103 | Adaptable | Binary-image, JEI-specific, Nine-slice-contract | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0671 | `crates/horizon-client-render/src/jei_recipes/interactive_ingredient_tooltip_background.png` | `814a80740a2f6114b92b0d2418ed9cdf4c089a9e` | 147 | Adaptable | Binary-image, JEI-specific, Tiling-contract | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0672 | `crates/horizon-client-render/src/jei_recipes/recipe_preview_background_v2.png` | `ec3be629e6ee8f89f89585a762b1278a2fe98f0b` | 172 | Adaptable | Binary-image, JEI-specific, Nine-slice-contract | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0673 | `crates/horizon-client-render/src/jei_recipes/scrollbar_background_v2.png` | `37205d04c3fad0bdbfb5d002f1f3ba719f07b549` | 133 | Adaptable | Binary-image, JEI-specific, Scrollbar-contract | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0674 | `crates/horizon-client-render/src/jei_recipes/scrollbar_marker_v2.png` | `d6dfe30212a56bf2487643eda6b0553bb1b24566` | 142 | Adaptable | Binary-image, JEI-specific, Touch-target | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0675 | `crates/horizon-client-render/src/jei_recipes/search_background_v2.png` | `a8acffcb409b183f58bdebcbd2d040a852af86ae` | 111 | Adaptable | Binary-image, JEI-specific, Input-state | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
- Decision counts: 23 Adaptable, 2 Rewrite required.
- High-priority correctness findings: JSON parser trailing-input acceptance after top-level null/strict-list termination; surrogate-pair decoding loss; unchecked mod-facing boss enum indices can panic; subtitle multiplier and spyglass viewport inputs require validation.
- UI/Android considerations: custom overlay kit is optional; touch targets, portrait layouts, gamepad glyphs and resource atlas behavior need RustChunk-specific design. JEI assets are not a Vanilla launch prerequisite.
- All source path/SHA/byte-size triples match the frozen manifest and pinned tree. Static review only; tests not executed, no build/APK/install/device/gameplay claimed.

## Exceptional authorization 0601–0700 — checkpoint 4 (0676–0700)

25/25 files source-read through EOF; one PNG (0676) decoded and visually inspected at 18×18 pixels, 103 bytes. The 25 sources cover JEI UI image/registry, jigsaw NBT, far LOD coordinator and cache/bake/mesh/sample modules, Android logging, Horizon branding, menu blur/style, fluid and leaf meshers, lighting/AO, and optional mod geometry/tint APIs.

| ID | Source path | Blob SHA | Bytes | Primary decision | Qualifiers | Ledger file | Status |
|---:|---|---|---:|---|---|---|---|
| 0676 | `crates/horizon-client-render/src/jei_recipes/slot.png` | `5efbd42887bcfb8a5626da2b14f009e728f81b07` | 103 | Adaptable | JEI-specific, License-sensitive | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0677 | `crates/horizon-client-render/src/jei_sprites.rs` | `d8be6036842cc10471544b4dc33d4abcac0f330c` | 1,816 | Adaptable | JEI-specific, License-sensitive | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0678 | `crates/horizon-client-render/src/jigsaw_block.rs` | `b25bc68d9a021183e85c36b978d7430b70a3eaf4` | 5,240 | Adaptable | Version-specific, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0679 | `crates/horizon-client-render/src/lod.rs` | `28ef9b94c6bb4bbe8aaceb2ce319199d889c2031` | 246,267 | Unnecessary | Optional-feature, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0680 | `crates/horizon-client-render/src/lod/bake.rs` | `a19b0999fb27707733d9d02f99886af0e8d5f362` | 19,315 | Unnecessary | Optional-feature, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0681 | `crates/horizon-client-render/src/lod/cache.rs` | `7b5b688f5b77bce9b33c7ae2dec114fe2dd6fa4d` | 12,805 | Unnecessary | Optional-feature, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0682 | `crates/horizon-client-render/src/lod/detail.rs` | `1e74632611c200ac62e5f2b5cedaf5dcda624a10` | 826 | Unnecessary | Optional-feature, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0683 | `crates/horizon-client-render/src/lod/kept.rs` | `cc97261368d56a36c7f8a6303ca69a7449a98f27` | 7,227 | Unnecessary | Optional-feature, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0684 | `crates/horizon-client-render/src/lod/mesh.rs` | `ab6a940cb915d6b307bb4036937b9b8517fdc50c` | 67,610 | Unnecessary | Optional-feature, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0685 | `crates/horizon-client-render/src/lod/packed.rs` | `c62ad33f321b26a477dbd7a9ed490c31ed7ce777` | 16,247 | Unnecessary | Optional-feature, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0686 | `crates/horizon-client-render/src/lod/samples.rs` | `ef02208f0aeaa3f16c490e3d692dd6b5d255aa10` | 3,682 | Unnecessary | Optional-feature, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0687 | `crates/horizon-client-render/src/logging.rs` | `a8529bcd345b20d891807f9a0740f7f61b50fc1a` | 41,463 | Rewrite required | Android-diagnostics, Locking, Memory | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0688 | `crates/horizon-client-render/src/mark_sprite.rs` | `8d5a3f44a8f032c8d8adae8838327cba86e9afc2` | 550 | Unnecessary | Branding, Horizon-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0689 | `crates/horizon-client-render/src/menu_blur.rs` | `ff0a0aab10027a071fa4560fe367546c8d1a69d6` | 23,545 | Unnecessary | Optional-feature, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0690 | `crates/horizon-client-render/src/menu_blur.wgsl` | `d8b15fa94478a46a2dd06f0081ab932b259b10c9` | 1,151 | Unnecessary | Optional-feature, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0691 | `crates/horizon-client-render/src/menu_style.rs` | `4a3f24c9e74a6b339a1d73e40432c1ddc2944068` | 4,756 | Adaptable | Version-specific, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0692 | `crates/horizon-client-render/src/mesher/fluid.rs` | `c49671d01eaeae42936e71b04983ff1054b56d45` | 25,241 | Adaptable | Terrain-core, Parity-unproven | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0693 | `crates/horizon-client-render/src/mesher/leaf_culling.rs` | `bd3585be4e3d719f2a903064da2b8ed0ebef7c3f` | 25,104 | Adaptable | Version-specific, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0694 | `crates/horizon-client-render/src/mesher/leaf_culling_tests.rs` | `1dc93738ca1e70369a5f312a0fba714686299d7b` | 12,529 | Unnecessary | Test-only, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0695 | `crates/horizon-client-render/src/mesher/lighting.rs` | `9aaf1716c9e1aa880e37576057d06698cbb4f280` | 21,576 | Rewrite required | Terrain-core, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0696 | `crates/horizon-client-render/src/mesher/mod_geometry.rs` | `f4ee26dafcdff7854f4da64588dd8cde7e970cb4` | 11,956 | Adaptable | Mod-API, Callback-safety | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0697 | `crates/horizon-client-render/src/mesher/mod_geometry_diagnostic_tests.rs` | `64f925ca927b085c36e758d17e49cb309a6a68c4` | 887 | Unnecessary | Test-only, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0698 | `crates/horizon-client-render/src/mesher/mod_geometry_tests.rs` | `c19b0c06c3fac8813154cdfd7f7d59c24a4fc346` | 12,269 | Unnecessary | Test-only, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0699 | `crates/horizon-client-render/src/mesher/mod_tint.rs` | `c75541e43a7b0f7dae3dc1cc3d2444a2ed6c1c92` | 15,433 | Adaptable | Mod-API, Callback-safety | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0700 | `crates/horizon-client-render/src/mesher/mod_tint_tests.rs` | `e5ca9249d66b8b3efcc9405bf74c8e3bb2e97a6f` | 20,134 | Unnecessary | Test-only, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0701 | `crates/horizon-client-render/src/mesher/opaque_ice_tests.rs` | `ef3e24de459637679af4dd6b0d15cb9b81076373` | 4,939 | Unnecessary | Test-only, Version-specific, Fixture-dependent | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0702 | `crates/horizon-client-render/src/mesher/packed.rs` | `1b75e8e0b06a17e301400066a1f5c15d4117e1a2` | 16,204 | Adaptable | Renderer-optimization, Version-specific, Reference | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0703 | `crates/horizon-client-render/src/mesher/particle_tests.rs` | `353c05a806e6bed283356f28d01d9d388bcb08c3` | 4,142 | Unnecessary | Test-only, Version-specific, Fixture-dependent | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0704 | `crates/horizon-client-render/src/mesher/reuse_tests.rs` | `b118bd6554df98796f7acf4370b7a4bb425c73c8` | 23,592 | Unnecessary | Test-only, Version-specific, Performance-fixture | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0705 | `crates/horizon-client-render/src/mesher/sides.rs` | `42e0954715625405fcb201252fd9b0f1c1a3a147` | 29,915 | Adaptable | Terrain-core, Version-specific, Sorting-invariant | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0706 | `crates/horizon-client-render/src/mesher/source_tests.rs` | `a5db3e9e128d41e587c3ddc034501c0554958626` | 10,375 | Unnecessary | Test-only, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0707 | `crates/horizon-client-render/src/mesher/tint_tests.rs` | `1a732fa7be14f373701e3784a71d68a16f7b26a9` | 14,978 | Unnecessary | Test-only, Version-specific, Optional-feature | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0708 | `crates/horizon-client-render/src/mesher/visibility_tests.rs` | `101406666db2f06558d85a8209b7f5f85d8b1e02` | 11,915 | Unnecessary | Test-only, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0709 | `crates/horizon-client-render/src/minimap.rs` | `b76b11ecc7e28d61c2c86e077bd79b638b401ea4` | 22,986 | Unnecessary | Optional-future, Version-specific, Boundary-risk | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0710 | `crates/horizon-client-render/src/mipmap.rs` | `e1220d8ce8221bc4ad372a37b1f75a1d23ecef5e` | 16,341 | Adaptable | Texture-pipeline, Input-validation, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0711 | `crates/horizon-client-render/src/mod_animations.rs` | `e7786a22f1560bd7142656d40d9b124e7358cbc0` | 21,601 | Unnecessary | Mod-API, Version-specific, Resource-pack-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0712 | `crates/horizon-client-render/src/mod_block_state_models.rs` | `d0ba8897ff23d778e739a52abc671cf56db82674` | 4,883 | Unnecessary | Mod-API, Version-specific, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0713 | `crates/horizon-client-render/src/mod_block_state_models_tests.rs` | `14feda6ac5d809e9f03dcccf50bc96115093ec34` | 10,609 | Unnecessary | Test-only, Mod-API, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0714 | `crates/horizon-client-render/src/mod_browser.rs` | `6ff82d6eb76f7c64f08d8a88c56cbcf767dee734` | 6,191 | Unnecessary | Optional-feature, Network/UI, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0715 | `crates/horizon-client-render/src/mod_chunk_tickets.rs` | `140946d6e7a22b969f11cf2b7237bd91ef40417e` | 9,520 | Unnecessary | Mod-API, Version-specific, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0716 | `crates/horizon-client-render/src/mod_list.rs` | `6dae27b91e9c48f634a8177f002d2bd3f36f9a07` | 100 | Unnecessary | Mod-API, Re-export-only | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0717 | `crates/horizon-client-render/src/mod_model_loaders.rs` | `35a4820ac6b258cecb8ce1ab4ba0ba1d04b1e40a` | 8,603 | Unnecessary | Mod-API, Resource-validation, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0718 | `crates/horizon-client-render/src/mod_pipelines.rs` | `8d211d600ed8c96f8250c483366b4faf6ea59b64` | 22,201 | Unnecessary | Mod-API, WGSL, Version-specific, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0719 | `crates/horizon-client-render/src/mod_sprite_sources.rs` | `777a56929b0bd6f028511ead0e180079efa42366` | 9,106 | Unnecessary | Mod-API, Atlas-extension, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0720 | `crates/horizon-client-render/src/model_library.rs` | `918573a47e27703f29fcded0ea66075e4527365b` | 13,778 | Adaptable | Asset-resolution, Path-safety, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0721 | `crates/horizon-client-render/src/models.rs` | `c2749b5cd5f2706d8c254ff3347d52709d593b35` | 11,865 | Adaptable | Model-preparation, Version-specific, Optional-gallery | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0722 | `crates/horizon-client-render/src/models/catalog.rs` | `5f8698ffa1636e7347a726040ed17f40a66a3eca` | 43,165 | Rewrite required | Renderer-core, Registry-parity, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0723 | `crates/horizon-client-render/src/models/catalog/bounds_tests.rs` | `d44fd182adff2cdd747daffd3dc3bc4c15d1f061` | 4,233 | Unnecessary | Test-only, Renderer-reference, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0724 | `crates/horizon-client-render/src/models/catalog/standalone_tests.rs` | `0400fce8133b48fec1be2f20404f5f7a328bbe71` | 9,361 | Unnecessary | Test-only, Mod-API, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0725 | `crates/horizon-client-render/src/models/cube.rs` | `4d0e18c6d51ca5e8ebc2afcaca0f15e63cb1f3cf` | 5,881 | Unnecessary | Optional-optimization, Version-specific, Enum-order-sensitive | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0726 | `crates/horizon-client-render/src/mods_screen.rs` | `56745d863f8a724b023593865c59e59e357bc9f1` | 58,723 | Unnecessary | Mod-API, Optional-UI, Version-specific, Network-metadata | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0727 | `crates/horizon-client-render/src/monitor.rs` | `b5ef2f9392b81a58ac7b1743b0134cc2a1a63a6d` | 511 | Unnecessary | Desktop-platform, Window-system-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0728 | `crates/horizon-client-render/src/multiline_edit.rs` | `2905795057aaeeaac5eda6999fa8fd2ef3dabe5f` | 28,214 | Adaptable | UI-widget, Text-input, Unicode-parity-required | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0729 | `crates/horizon-client-render/src/native_emissive.rs` | `839bc6b5a5b23b5408c78258d986148543f10211` | 12,138 | Unnecessary | Mod-API, OptiFine-extension, Texture-pipeline, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0730 | `crates/horizon-client-render/src/offline_name.rs` | `762185a442a424dbefe0f581fe6715dd842d8146` | 9,347 | Adaptable | Offline-identity, Account-boundary, Filesystem-state, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0731 | `crates/horizon-client-render/src/oit.wgsl` | `f59cf052d16ac8852253827fd7b56af97b4a48d7` | 7,688 | Unnecessary | OIT, WGSL, Renderer-architecture, Version-specific, Memory-bandwidth | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0732 | `crates/horizon-client-render/src/oit_border.wgsl` | `cc1769e09a474861e3d3e1f3101fdcaa6ee27379` | 578 | Unnecessary | OIT, WGSL, World-border, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0733 | `crates/horizon-client-render/src/oit_clouds.wgsl` | `a6ebc1bcc3a39d4a3192cf3e0744e94315f54782` | 1,830 | Unnecessary | OIT, WGSL, Clouds, HDR-coupled, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0734 | `crates/horizon-client-render/src/oit_features.wgsl` | `80a3cd4e2ae6f28fbf2de583351f35a2ec2baea2` | 3,521 | Unnecessary | OIT, WGSL, Entity-effects, Additive-blend, HDR-coupled, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0735 | `crates/horizon-client-render/src/oit_world.wgsl` | `64e4d765fcff5146a1513dc708706959d2b7cffc` | 4,194 | Unnecessary | OIT, WGSL, Terrain-rendering, Depth-precision, Memory-bandwidth, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0736 | `crates/horizon-client-render/src/options_file.rs` | `fa63694c7a942e69e10c20d5c4747189659533c4` | 34,301 | Adaptable | Settings-persistence, Schema-versioned, Control-API, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0737 | `crates/horizon-client-render/src/options_fixes.rs` | `6999a37a20bc54526334d6f3c11ba8ebc565b2ce` | 9,323 | Rewrite required | DataFixer, Version-specific, Persistence-migration | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0738 | `crates/horizon-client-render/src/options_ui.rs` | `0b794a435284bf5098ca7c02908e77d21e358cb3` | 489,621 | Rewrite required | UI-framework, Version-specific, Android-adaptation, Mod-integration, Optional-feature-surface | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0739 | `crates/horizon-client-render/src/options_ui/draw.rs` | `0cfbda6a405367ba4fdfc77a064f98b2715a61ed` | 26,718 | Adaptable | UI-rendering, Focus/narration, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0740 | `crates/horizon-client-render/src/options_ui/layout.rs` | `d1adb0ca524dcd2e13e8534bb1c8ae15cb33949f` | 44,683 | Adaptable | UI-layout, Fixed-control-geometry, Version-specific, Android-adaptation | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0741 | `crates/horizon-client-render/src/options_ui/pack_drop.rs` | `c7e356b014dcdc25437df6321fdf981551027b1a` | 2,654 | Unnecessary | Desktop-input, Resource-pack, Optional-UI | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0742 | `crates/horizon-client-render/src/options_ui/shell_pages.rs` | `ebed1d79e46fed64e4e36b6f958d09525aa8a517` | 12,560 | Unnecessary | Horizon-extension, Mod/pack-integration, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0743 | `crates/horizon-client-render/src/options_ui_graphics_tests.rs` | `cf9eb351908b0d7fc95e8ce9799dbc8cddf243f3` | 8,998 | Unnecessary | Test-only, Graphics, HDR, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0744 | `crates/horizon-client-render/src/options_ui_pages.rs` | `ca28aeae3be9d838a99cf984c8457fa0ab80d500` | 20,003 | Unnecessary | Extension-registry, Mod-API, Dynamic-callbacks, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0745 | `crates/horizon-client-render/src/options_ui_values.rs` | `b02498f21bf90b24c14c2ba9336d5703175f87dd` | 2,034 | Adaptable | Settings-formatting, Slider-mapping, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0746 | `crates/horizon-client-render/src/options_ui_wheel.rs` | `90b3d4bee1da98bfd76162847b6a69be0b1e11ab` | 2,937 | Adaptable | Input-setting, Logarithmic-slider, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0747 | `crates/horizon-client-render/src/options_ui_widgets.rs` | `c75e1c3edd0bcf30338207e7dfda1784f9bba00d` | 583 | Adaptable | UI-widget, Fixed-dimension, Android-touch-target | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0748 | `crates/horizon-client-render/src/overlay.rs` | `2d27629a594f7513a738b51aeebe4050afcf6385` | 3,382 | Adaptable | Vanilla-rendering, Shader-constants, Version-parity-required | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0749 | `crates/horizon-client-render/src/own_buttons.rs` | `45c6cadb1643d8ddf571d555adbe8030deeb3a97` | 4,349 | Unnecessary | Optional-touch-controls, User-assets, Filesystem, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0750 | `crates/horizon-client-render/src/own_skin.rs` | `e9c65b9b6544a305701cf32081b96290e37ec71a` | 22,226 | Unnecessary | Account-integration, Cloud-upload, User-data, Optional-wardrobe, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0751 | `crates/horizon-client-render/src/pack_browser.rs` | `78ee00d32e884a29a22ef5dabbfec559ed63a0a1` | 23,709 | Unnecessary | Online-service, Modrinth, Optional-UI, Network | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0752 | `crates/horizon-client-render/src/pack_formats/colors.rs` | `9d1be4581e6f28c9bb29ec199629dfdcc54b8656` | 4,395 | Unnecessary | Polytone, Resource-pack-extension, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0753 | `crates/horizon-client-render/src/pack_formats/custom_sky.rs` | `a691db268ef009fdce209cbed0d11121e4789a04` | 9,232 | Unnecessary | OptiFine, Custom-sky, Resource-pack-extension, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0754 | `crates/horizon-client-render/src/pack_formats/item_bars.rs` | `a5aa213e6707c0078840f5950c4b20719aad5e07` | 5,301 | Unnecessary | Polytone, Item-bar-colors, Resource-pack-extension | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0755 | `crates/horizon-client-render/src/pack_formats/mod.rs` | `ca34383465c861e4e4bfd1c72802cffce53d6b97` | 1,419 | Unnecessary | Pack-format-registry, Extension-only, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0756 | `crates/horizon-client-render/src/pack_hooks.rs` | `f1751988c090d2b7b70592e02f69161b0314079e` | 2,107 | Unnecessary | Extension-API, Process-global-OnceLock, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0757 | `crates/horizon-client-render/src/pack_options_ui.rs` | `f806ef59d79d9b37ffd0ffcc8950550820f1fd56` | 16,498 | Unnecessary | Polytone, Configuration-UI, Resource-pack-extension | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0758 | `crates/horizon-client-render/src/pack_options_ui/tests.rs` | `f44affc304d0e6797f64b8ad2121c997e5b31a9f` | 11,003 | Unnecessary | Test-only, Polytone, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0759 | `crates/horizon-client-render/src/pack_palette.rs` | `8ed56f265fb3237dce3a2834c4bcd2653e0d8eb6` | 6,881 | Unnecessary | Polytone, Palette-extension, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0760 | `crates/horizon-client-render/src/pack_screen.rs` | `3e46ac212232fa39ed9686fa5a4fea1469b02a2b` | 109,657 | Rewrite required | Resource-pack-UI, Version-specific, Android-adaptation | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0761 | `crates/horizon-client-render/src/pack_tags.rs` | `149eb77e1d55c8affc183d21d61a9b6eec81cff8` | 4,636 | Adaptable | Resource-pack-tags, Version-specific, Data-loading | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0762 | `crates/horizon-client-render/src/packs.rs` | `fd808ab98bc7015e27f44b60dea6467fc971e288` | 121,158 | Adaptable | Resource-pack-stack, Archive-security, Version-specific, Core-data-loading | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0763 | `crates/horizon-client-render/src/packs/cache.rs` | `92553a80d7abe6dbe259803d117863c70b27c61d` | 53,872 | Adaptable | Resource-cache, Android-filesystem-locking, Atomic-publication | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0764 | `crates/horizon-client-render/src/packs/import.rs` | `a0515580633e1dff7082bc2ca4369b915b3b9cda` | 6,550 | Adaptable | Pack-import, Android-SAF, Archive-validation | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0765 | `crates/horizon-client-render/src/paged_maps.rs` | `567619fdcc1107a43167aba53966dc925ab1d497` | 9,420 | Unnecessary | PBR, Custom-map, GPU-allocation, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0766 | `crates/horizon-client-render/src/par.rs` | `5c7d280c5faf5d5c487d1cff200205e5f9458f6a` | 1,841 | Adaptable | Parallel-work-utility, Android-scheduling, Concurrency | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0767 | `crates/horizon-client-render/src/particles.rs` | `dbded910c14205b6b7b523e138b964364f82f015` | 248,619 | Rewrite required | Core-particles, Version-specific, Registry/protocol-parity, Render-pipeline | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0768 | `crates/horizon-client-render/src/particles/collide.rs` | `356bd105f13df13fb91c2e34308c6c4d49b5c3d2` | 921 | Adaptable | Particle-collision, Collision-shape-parity, Error-fallback | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0769 | `crates/horizon-client-render/src/particles/explosions.rs` | `00d0b7844dc6afd3c9762baa55ee50064c0bebde` | 7,540 | Adaptable | Explosion-particles, Version-specific, Weighted-random | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0770 | `crates/horizon-client-render/src/particles/groups.rs` | `c19b83915fcf1ed371078c44e9972a00368a6540` | 11,780 | Unnecessary | Mod-API, Particle-groups, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0771 | `crates/horizon-client-render/src/particles/mod_behaviour.rs` | `8e58fe02236dc1ad478a10a9bd163c311353d7af` | 4,952 | Unnecessary | Mod-API, Particle-behaviour-JSON, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0772 | `crates/horizon-client-render/src/particles/native.rs` | `8f66b3aaa01068842cf18b15a1b70b52423ce96f` | 18,280 | Unnecessary | Mod-API, Native-provider, Callback-safety, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0773 | `crates/horizon-client-render/src/particles/options.rs` | `c05c469cde6e3ea1735358120623ba00621382ba` | 6,820 | Rewrite required | Particle-protocol, Version-specific, Server-compatibility, Wire/local-separation | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0774 | `crates/horizon-client-render/src/particles/polytone.rs` | `2f4db6c01252aefd11c4f331cfdc89e39b7a3575` | 109,889 | Unnecessary | Polytone, Custom-particle-JSON, Resource-pack-extension, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0775 | `crates/horizon-client-render/src/particles/polytone_gpu.rs` | `f597af7b135c8c1067aeb2377c6d79c487020c45` | 16,087 | Unnecessary | Polytone, GPU-particles, Version-specific, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |

Key concerns: LOD kept tiles nominal 512 MiB budget does not account for all heap overhead; global lock serializes disk cache; append bake storage may grow; direct BlockTintSource callback lacks same panic containment as biome resolver; invalid state/tint-layer ranges need validation; fluid-water corner parity is not fully exact. LOD, HDR, menu blur, ray query and mod/JEI paths remain outside the first Vanilla startup path. All source metadata matches pinned tree. Static review only; no tests/build/APK/device execution.

## Seventh authorization — Exceptional 100 (IDs 0701–0800; scope frozen 2026-12-01)

- User explicitly authorized exactly 100 additional source files, IDs 0701–0800.
- Selection continues the same immutable Starling source pin and prior deterministic case-sensitive ordinal path sequence under `crates/horizon-client-render/src/**`, after subtracting the first 700 frozen source paths.
- 160 blobs remained unselected in the subtree after ID 0700; the next 100 are frozen in `STARLING_REVIEW_MASTER_REGISTER.md` as `UNREVIEWED` before source review.
- File types: 91 Rust source/test files and 9 WGSL shader files. No binary assets are in this tranche.
- Detailed records append to `AUDIT_LEDGER_601_800.md`; four checkpoints: 0701–0725, 0726–0750, 0751–0775, 0776–0800.
- Scope freeze is not source review. At registration: 0/100 source records complete; 0701–0800 are authorized; 0801 onward remains unauthorized.

## Seventh authorization — checkpoint 1 (0701–0725) — PASS

- 25/25 selected sources were fetched at the pinned Starling commit and read through EOF; long files were read in consecutive, non-overlapping chunks <=400 lines.
- 25 Ledger entries have exactly 15 ordered/populated fields. Their IDs, paths, source SHAs, byte sizes and COMPLETE_STATIC status match the master manifest.
- 25 Index rows match the master manifest/Ledger on ID, path, SHA, bytes and decision metadata.
- Content commit `fe5a03311c918ad2ec4ec411e07879ab6cce5312` was read back; no mismatch found.
- Next authorized checkpoint: 0726–0750. 0751–0800 remain frozen but unreviewed.
- Static review only; tests not executed, no build/APK/install/device/gameplay.
## Seventh authorization — checkpoint 2 (0726–0750) — PASS

- 25/25 selected sources were fetched at the pinned Starling commit and read through EOF; long files used consecutive non-overlapping chunks <=400 lines.
- 25 Ledger entries have exactly 15 ordered/populated fields. Their IDs, paths, source SHAs, byte sizes and COMPLETE_STATIC status match the master manifest and source tree.
- 25 Index rows match manifest/Ledger on ID, path, SHA, bytes, decision and status.
- Content commit `54545e27b8ad0dfdd8f5c4fb85df9edf85c354a0` was independently read back; no mismatch found.
- Next authorized checkpoint: 0751–0775. IDs 0776–0800 remain frozen but unreviewed.
- Static review only; tests not executed, no build/APK/install/device/gameplay.
| 0776 | `crates/horizon-client-render/src/particles/polytone_model.rs` | `8f0ce0d9ecff3c72c25b62092f00cdc06e52300e` | 12,496 | Unnecessary | Polytone, custom-model-particles, Optional-future, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0777 | `crates/horizon-client-render/src/particles/simple.rs` | `c5ec86decaf978f421efdff833ffc6869fce43b9` | 7,036 | Adaptable | Parallel-particles, Worker-pool, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0778 | `crates/horizon-client-render/src/particles/spawn.rs` | `8e2fffe3acc3607b75e641867d85cf2f318741dc` | 3,185 | Adaptable | Particles, Network-packet, RNG-order, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0779 | `crates/horizon-client-render/src/particles/tick_bench.rs` | `cb80b4f986cc7b427f96c909cbe501b7589dc830` | 8,750 | Unnecessary | Benchmark-only, Test-only, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0780 | `crates/horizon-client-render/src/particles/view_cull.rs` | `84a1712062c13da5c70dc2959f34733055217a7b` | 4,807 | Unnecessary | Rendering-optimization, Frustum-cache, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0781 | `crates/horizon-client-render/src/perf_capture.rs` | `38d55af23d8dd100cbcbe70cc66cd4a8bd716f7d` | 13,811 | Unnecessary | Performance-diagnostics, Profiling, Non-runtime | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0782 | `crates/horizon-client-render/src/perf_capture/tests.rs` | `2d563574e1172ef6a1fb82779153b0972a8d1e71` | 21,152 | Unnecessary | Test-only, Profiling, Host-dependent | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0783 | `crates/horizon-client-render/src/perf_gpu.rs` | `3dfd1ca9d19f85bd0151d881d2d5fc0ade033246` | 16,062 | Unnecessary | GPU-profiling, Diagnostics, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0784 | `crates/horizon-client-render/src/poi_sections.rs` | `460742792eb6af5a71e8974372793454ff95c24b` | 9,787 | Adaptable | World-data, POI-cache, Concurrency | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0785 | `crates/horizon-client-render/src/polytone_post.rs` | `7655822fab7ede2cc2969e45d51ec4e8dace8c0c` | 9,319 | Unnecessary | Polytone, Resource-pack-extension, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0786 | `crates/horizon-client-render/src/post_chain.rs` | `4bdbc8af8d32117c74072cba9ef1ca462e6f421d` | 102,322 | Rewrite required | Post-processing, WGPU-renderer, Shader-ABI, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0787 | `crates/horizon-client-render/src/post_chain.wgsl` | `69d54ec6820530e90dc4c5de12b2bda2169c2ea8` | 4,911 | Adaptable | WGSL, Post-processing, Shader-ABI | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0788 | `crates/horizon-client-render/src/post_glsl.rs` | `1efa0c8c7252c3d1b1779611be299d4f73d059f8` | 12,921 | Unnecessary | GLSL-translator, Shader-pack-compatibility, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0789 | `crates/horizon-client-render/src/potent_sulfur.rs` | `218d7f112814e6993de3f94977dd4e7d08396a3a` | 5,213 | Unnecessary | Post-1.20.1-feature, Collision, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0790 | `crates/horizon-client-render/src/preedit.rs` | `e938ae9c92708ae0dea6405c78f7f6b9acbb51ab` | 14,851 | Adaptable | Android-IME, Text-input, Platform-bridge | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0791 | `crates/horizon-client-render/src/prepared_model.wgsl` | `7b74f2d4072ce9190286cb1fdac5b46600aded0b` | 1,281 | Unnecessary | GPU-optimization, Prepared-geometry, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0792 | `crates/horizon-client-render/src/providers.rs` | `9e2c0b7b37c184c6161bf0752c7b29a094a7b77b` | 6,337 | Unnecessary | Data-pack-provider, Version-specific, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0793 | `crates/horizon-client-render/src/pvp.rs` | `7cdbc533e33bededc0efdd83d86b006fa6128a9d` | 74,728 | Unnecessary | Horizon-extras, PvP-UI, Non-vanilla, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0794 | `crates/horizon-client-render/src/pvp_hud.rs` | `d1290ba5473ca3acc13da63919a05b9712f6fdd1` | 26,907 | Unnecessary | Horizon-extras, Custom-HUD, Non-vanilla | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0795 | `crates/horizon-client-render/src/random_source.rs` | `5438a62bbb8a9b75c3f94a28554e4ee8d7eeb452` | 12,428 | Adaptable | RNG, Determinism, Threading | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0796 | `crates/horizon-client-render/src/rt_unpack.wgsl` | `58214f120d7406934aa9949f2d5a798874aa81db` | 1,262 | Unnecessary | Ray-tracing, GPU-compute, Optional-future | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0797 | `crates/horizon-client-render/src/screen.wgsl` | `c17074011cfd0d4077a396690b26c5e4ada1a247` | 3,075 | Adaptable | Screen-overlays, WGSL, Shader-ABI | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0798 | `crates/horizon-client-render/src/screen_draw.rs` | `21d9b257e8ff4fe7a686d2452c4cd39a73cf4ebe` | 55,663 | Adaptable | GUI, Text-layout, Android-touch, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0799 | `crates/horizon-client-render/src/screen_effects.rs` | `047ca6a0a99045f2a01f09244e1529f960202c9e` | 21,871 | Adaptable | Vanilla-overlays, Camera-space, Mod-hooks, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
| 0800 | `crates/horizon-client-render/src/sculk.rs` | `fb32102c44192808582557c5cc5c7b6cb61e2c3c` | 37,406 | Rewrite required | Sculk, Game-events, NBT, Version-specific | `AUDIT_LEDGER_601_800.md` | COMPLETE_STATIC |
