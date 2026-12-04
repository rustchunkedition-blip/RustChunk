# RustChunk — Fresh Source-Study Index

## Clean-start declaration

This Index belongs only to the new RustChunk project. It does not continue or import Old-account audit IDs 1–3700. Historical Old records remain in Old and are read-only.

The initial scope and source pin were approved before ID 0001. Each 200-ID window uses exactly one cumulative Ledger; the 0801–1000 window is recorded in `AUDIT_LEDGER_801_1000.md`. IDs 0801–1000 are complete and QA-verified; the 0951–1000 authorization is closed.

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

## Current audit status — 2026-12-05

- IDs 0001–1000: 1000/1000 `COMPLETE_STATIC`; all 40 completed 25-file checkpoint read-back QA gates passed.
- Completed Exceptional 100-file authorization: IDs 0801–0900; 100/100 sources reviewed and all four checkpoints PASS.
- Completed Ordinary 50-file authorization: IDs 0901–0950; 50/50 reviewed and both checkpoints PASS.
- Completed Ordinary 50-file authorization: IDs 0951–1000; 50/50 reviewed and both checkpoints PASS.
- Master Register: 1,000 contiguous unique selected IDs; all 1,000 are `COMPLETE_STATIC`. Paths/SHA/byte sizes remain frozen in the canonical manifest.
- Current Ledger window: `AUDIT_LEDGER_801_1000.md`; all 200 records 0801–1000 are complete and independently QA-verified.
- Backup: the user explicitly authorized the 1,000-ID milestone backup after the global review. No backup branch exists yet; create it only after final review and read-back QA. Keep `main` untouched.
- Global cross-document review: the live pinned Starling tree and all 12,916 Manifest entries match exactly (11,727 blobs, 1,189 trees; zero path/type/SHA/size mismatches). All 1,000 Ledger records, Index rows and Master Register rows reconcile; all 1,000 source identities match the pinned Manifest. Decision totals: 3 Essential, 520 Adaptable, 83 Rewrite required, 342 Unnecessary, 52 Undetermined. The 52 Undetermined rows comprise 46 preserved noncanonical legacy decisions and 6 explicit Undetermined decisions; all 46 legacy phrases remain in Qualifiers. Two literal `undefined` values in Ledger fields 13/14 (IDs 0175 and 0923) were replaced with explicit evidence-based text; the primary decisions and source identities did not change. A deeper Codespace rerun remains pending because its local checkout is behind GitHub at `4ba4077f...` and the test workspace has temporary untracked artifacts. `main` remains unchanged at `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`.

## New review-record format

Each row represents one selected source blob and must map to exactly one detailed Ledger record. Use these columns:

| ID | Source path | Blob SHA | Bytes | Primary decision | Qualifiers | Ledger file | Status |
|---:|---|---|---:|---|---|---|---|
| 0001 | `.dockerignore` | `458330c93359f503d2f949860f658ff2e82ca46b` | 114 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0002 | `.gitattributes` | `ae97404660fb263913ce6a26ddaa9939f122feed` | 768 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0003 | `.gitignore` | `c9bb14614bd392a8b4f9dfa3125e83ba159ea300` | 913 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0004 | `AGENTS.md` | `7ab63069408d12dbca4177ed187a5c13f4efd4c9` | 34,339 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0005 | `CONTRIBUTING.md` | `8acb4bd28417ee11b4d90d7e0e87807117ec56ff` | 6,223 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0006 | `Cargo.lock` | `a67b95bb421ff11bda5b34bba18c49489ffe8f68` | 175,263 | Rewrite required | Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0007 | `Cargo.toml` | `27cb2dca9d5b037dcf5f03c32e9d12abcce97c3d` | 7,855 | Rewrite required | Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0008 | `GOVERNANCE.md` | `d7c946df17da5b6ef61b9f58c7ad7f38f30be3e6` | 44,250 | Unnecessary | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0009 | `LICENSE` | `e959a076e9fa4b8c1fcf990b2253a935da5bb5f4` | 1,099 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0010 | `README.md` | `aeecda92c6fba75b39577b271cab731ee4854715` | 17,570 | Undetermined | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0011 | `ROADMAP.md` | `2f7ca2ce8f07a6ef0c798b40a8655f17a0898c44` | 63,741 | Unnecessary | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0012 | `SYNC.md` | `0099cec64f07a65d9050a3709fd871ec275d9096` | 2,545 | Unnecessary | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0013 | `THIRD_PARTY_NOTICES.md` | `41447943ece1582ebb10722ef9e9c85cb4f6fe7d` | 40,249 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0014 | `clippy.toml` | `48e66193deb6fa1951d0b717df793b3b8902d9e4` | 2,098 | Adaptable | Test-only | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0015 | `flake.lock` | `04b5a1a0941fa6b9cb80d6e65bad2ebf6992c373` | 567 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0016 | `flake.nix` | `25949cc492396dabb797c89c482e5d7d0d975452` | 6,636 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0017 | `research-lock.json` | `5944ee9267c71588ddc2b1cad10d03a7f16a1935` | 3,444 | Rewrite required | Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0018 | `.cargo/config.toml` | `9dd12797839d34a0382dfa78bd3aa7f67b8215c7` | 224 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0019 | `.github/CODEOWNERS` | `42e869e40b9ad91ea81b615a97d20b365f606e7f` | 1,206 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0020 | `.github/ISSUE_TEMPLATE/bug_report.yml` | `1c0aa78a7cc60a1ff30d62c69e361bc56d7db834` | 1,717 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0021 | `.github/ISSUE_TEMPLATE/config.yml` | `c24e7816f4876a8d172ddf0645e97ee50e1e472f` | 205 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0022 | `.github/ISSUE_TEMPLATE/native-build.yml` | `f98b500a428848fb48516388fee38e4f6ba71f9e` | 716 | Unnecessary | Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0023 | `.github/actionlint.yaml` | `816852b909742bc5347b1f5932c9f220deaed49a` | 289 | Unnecessary | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0024 | `.github/pull_request_template.md` | `9140e432f9f87c62c5201cfd9491099bd9eaeb95` | 2,220 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0025 | `.github/release-line.txt` | `3b04cfb60da13a716867848ebeb2191a164887d9` | 4 | Unnecessary | Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0026 | `.github/scripts/board-sync.js` | `ea7fd44ac3978f7ee9c60d65a161150ad3ead404` | 8,813 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0027 | `.github/scripts/roadmap-progress.js` | `42112d4e8051ee1325bf8bc4cc15b1056cb02bfd` | 3,879 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0028 | `.github/trusted-reviewers.txt` | `9f1c062025d94cd1010e8b08c03ab6c84302bf70` | 1,427 | Unnecessary | Security-sensitive | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0029 | `.github/workflows/android-sdk.yml` | `b340b057ae8c6665a77a0baac1d78dcd402eea82` | 10,043 | Adaptable | Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0030 | `.github/workflows/android.yml` | `f5a43b390b516575a01011a07c384137eeb4c361` | 11,403 | Adaptable | Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0031 | `.github/workflows/cancel-on-close.yml` | `6e170f2c9398935ac9b7841e18360227159252dc` | 1,669 | Adaptable | Security-sensitive | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0032 | `.github/workflows/ci.yml` | `7213202a382f49e54beb53b1ecc1f643f9817cfe` | 8,852 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0033 | `.github/workflows/claim-command.yml` | `40f162fda0a85228fb08ca97c03af24c47c8aad5` | 4,556 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0034 | `.github/workflows/hnmod-compat.yml` | `302a055478411b770a3bcfaf69b0daf1add65a0b` | 4,655 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0035 | `.github/workflows/mod-registry.yml` | `234d12588a0ec862bef43f796ead0cf125b68ef8` | 1,689 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0036 | `.github/workflows/mojang-republish.yml` | `c7eebbd37947505c017b14edf9247bc1c130ebe3` | 1,269 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0037 | `.github/workflows/native-mods.yml` | `2f6da8856ea0449b842ab2936fc1721b43a8f876` | 12,692 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0038 | `.github/workflows/overlap-note.yml` | `d52ec9e4bc3c327323c514ddc0eb53d2887119af` | 1,947 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0039 | `.github/workflows/pack-bench.yml` | `c14845fd5e652a97b6849bbcaf9c38c914c3c38b` | 3,372 | Adaptable | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0040 | `.github/workflows/parity-main.yml` | `a402e74e6ae40d28859a9e28e62da618a389c7b3` | 3,600 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0041 | `.github/workflows/pr-labels.yml` | `3269d6db9150890150ba736b8034cb1fd08ba8aa` | 1,960 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0042 | `.github/workflows/sync-check.yml` | `93b584d5e6f49d08c1acefb9920cca9587f1aff9` | 9,153 | Unnecessary | Temporary | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0043 | `crates/cargo-horizon-mod/Cargo.toml` | `52d772ee39446ee8e7cbb870b17e73517ee8a66c` | 2,171 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0044 | `crates/horizon-addresses/Cargo.toml` | `ef47cc6f0ab4b0e68116a70727651e64d7239cae` | 279 | Undetermined | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0045 | `crates/horizon-android/Cargo.toml` | `b2bee86a507edeae1da4503235d227b5c2f2917c` | 1,969 | Adaptable | Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0046 | `crates/horizon-anticheat/Cargo.toml` | `b6c2159e7d5fb3978e0e0b10dcf014f0e3879870` | 394 | Unnecessary | Server-side | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0047 | `crates/horizon-assets/Cargo.toml` | `e0717d87bb278a032d0f46c26d5c5965436864ff` | 672 | Adaptable | Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0048 | `crates/horizon-bench/Cargo.toml` | `51a64f3513537d98d35c64ecc6497ce026bad731` | 582 | Adaptable | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0049 | `crates/horizon-bots/Cargo.toml` | `5a3e5e5c7b349e7add8a4dc70b3c54f2217fc14b` | 346 | Unnecessary | Server-side | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0050 | `crates/horizon-chat-filter/Cargo.toml` | `2b23cc344f762ec99c36fbc8814a6796de8c67d7` | 548 | Unnecessary | Server-side | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0051 | `crates/horizon-client-core/Cargo.toml` | `ebb60626ac9a6f2dbe68ffd19b53b5476f1d3e0d` | 687 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0052 | `crates/horizon-client-input/Cargo.toml` | `4e583d03d31f7ea129d4b427a94b356b2798924e` | 1,033 | Rewrite required | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0053 | `crates/horizon-client-lib/Cargo.toml` | `2d3ab08b196f0f813ea1c2fbf01273f2fd40feed` | 11,938 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0054 | `crates/horizon-client-render/Cargo.toml` | `e42e6cde776c819c7ad32f4662eaee0b501219a0` | 5,280 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0055 | `crates/horizon-client/Cargo.toml` | `13680d1fe1f1d7f1381880cf0df5181b5c2d6ccf` | 12,171 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0056 | `crates/horizon-command/Cargo.toml` | `fd3d3a43012ec4316314dc609b02383e15154b7f` | 566 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0057 | `crates/horizon-core/Cargo.toml` | `d00f81c969cdd700f719672bbbfab9bc63cfb21b` | 928 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0058 | `crates/horizon-cosmetics/Cargo.toml` | `be76c8d0c39acf77cdf11e3c1037818c8e618d8a` | 593 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0059 | `crates/horizon-discord/Cargo.toml` | `68d06f62cadf4bfb933460caeed01d5643e8232f` | 377 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0060 | `crates/horizon-dualsense/Cargo.toml` | `9574e40ffd5ae1b469946034f1c2ddf9c63614c3` | 912 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0061 | `crates/horizon-engine-slots/Cargo.toml` | `5c711deb9ca8f6b204ef5533ad0bd826b75bfe68` | 433 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0062 | `crates/horizon-friends/Cargo.toml` | `a3885dcc3d1c24add7671a0c8c123f46c43ed43e` | 1,227 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0063 | `crates/horizon-game-discovery/Cargo.toml` | `af7c34975d7023d8205585763c21a2f7ce6399a6` | 243 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0064 | `crates/horizon-game/Cargo.toml` | `7ab932decc66ded735f483dc3fce08b9042fc054` | 1,458 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0065 | `crates/horizon-guest-stack/Cargo.toml` | `5ab0f447b4294285e4bfa9dfb2f63eb31f324c0b` | 306 | Undetermined | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0066 | `crates/horizon-hdr/Cargo.toml` | `bd16669b020a256a275cd5d31769caa0974ba1a5` | 904 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0067 | `crates/horizon-heartbeat/Cargo.toml` | `8c88c9ea84ee2639d53b0a286509cd3aa651b259` | 453 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0068 | `crates/horizon-hooks/Cargo.toml` | `d7f094c3a11df1df1146a4ddf0744924362cf9c5` | 281 | Undetermined | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0069 | `crates/horizon-hot-paths-game/Cargo.toml` | `514a1aa25a63703bd19aba7124cff558fd557c85` | 692 | Unnecessary | Test-only | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0070 | `crates/horizon-internals/Cargo.toml` | `9aff606b6cd66924186814dbaeb29efb63887065` | 157 | Undetermined | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0071 | `crates/horizon-items/Cargo.toml` | `8d21f171cb63b6f92d1f05c28ad8e971c2449098` | 946 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0072 | `crates/horizon-java-properties/Cargo.toml` | `27e24c9fbe0895ddc0f4a0037df4693d716ae068` | 540 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0073 | `crates/horizon-mcp/Cargo.toml` | `520a5d88be1b76931f1dc5bb433d7ac5ccfa84d1` | 339 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0074 | `crates/horizon-mod-api-gen/Cargo.toml` | `2208183b121ebae1324e2959ec7c24c9cbc407d7` | 1,256 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0075 | `crates/horizon-mod-api-macros/Cargo.toml` | `1d107055379f6028e16f9a4f7a41234746e740bc` | 356 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0076 | `crates/horizon-mod-api/Cargo.toml` | `0e8126e6594b6c5415c2e6c55737eef500c2029e` | 1,266 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0077 | `crates/horizon-mod-deps/Cargo.toml` | `84fc46d4e236dd9333867e806e7a7ffa5df3adf9` | 2,815 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0078 | `crates/horizon-mod-dimension-game/Cargo.toml` | `f7a2eb8b69e1f0031810b3334c4dabd0153ca572` | 667 | Unnecessary | Test-only | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0079 | `crates/horizon-mod-host/Cargo.toml` | `51c0c53685f23bd38d388c20e7a019ccf5f7fafe` | 1,515 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0080 | `crates/horizon-mod-package/Cargo.toml` | `291348658571d7871b83b1db33bfd9e2301fc885` | 3,136 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0081 | `crates/horizon-mod-point-emit/Cargo.toml` | `677378ae1ae5a3650063dd0ab31d9369613c97c8` | 393 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0082 | `crates/horizon-mod-point-shape/Cargo.toml` | `29264b7ec5ac0063b68d44a18a4bbc42dc72e7a6` | 454 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0083 | `crates/horizon-mod-points/Cargo.toml` | `bde34c1f3ddb2908b372901f52c9b6e2d37cfff8` | 1,323 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0084 | `crates/horizon-mod-registry/Cargo.toml` | `39f22b0bfbaa2a975a1103504ab848131f9c84e5` | 1,546 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0085 | `crates/horizon-mod-render/Cargo.toml` | `9be272bbe3d417e7b03b0663526a9c96d937317d` | 803 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0086 | `crates/horizon-mod-runtime/Cargo.toml` | `0d4f603ca50db4550691ae81dc5c1cbb90a33741` | 438 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0087 | `crates/horizon-mod-source/Cargo.toml` | `653a8c3a4fe397697fb24fea0db76bdf7efb68e1` | 549 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0088 | `crates/horizon-mod-surface/Cargo.toml` | `1ea99648e3fe3d91b53b67b4d7809d21e952c8c9` | 732 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0089 | `crates/horizon-mod-vocab/Cargo.toml` | `a441f14dd57656f6cccf244a922a69ed185e283e` | 1,332 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0090 | `crates/horizon-mod-wasm/Cargo.toml` | `69480aba013808fcbdef0eea78792d600e9be38f` | 2,813 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0091 | `crates/horizon-narrator/Cargo.toml` | `757a89a446a17495035697c082afcf4b609b34f0` | 1,167 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0092 | `crates/horizon-official-servers/Cargo.toml` | `2b69019702615aa10b47c7c61322d8296671e8dc` | 460 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0093 | `crates/horizon-official/Cargo.toml` | `00bd1520581d93ef32f4eec3c446269647eca3ef` | 890 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0094 | `crates/horizon-optifine/Cargo.toml` | `07ddd069dbb7c652b47fce7910f1c20e290f1815` | 801 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0095 | `crates/horizon-perf-format/Cargo.toml` | `ba5b917ce993bcba636aa2cc7982ffb0c1d7fc62` | 514 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0096 | `crates/horizon-perf-share/Cargo.toml` | `04f59daf3f6495baf0003acb024013e8eedb6c94` | 600 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0097 | `crates/horizon-perf/Cargo.toml` | `0f76756748b2199fb81e5f06dbe2658d51c10bfc` | 1,136 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0098 | `crates/horizon-platform/Cargo.toml` | `e6b8cae188037a68337bdb046295f59e14f5ff7c` | 1,870 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0099 | `crates/horizon-polytone/Cargo.toml` | `9f473a4a68c89c6b113f943556a6a4ce246d471a` | 423 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0100 | `crates/horizon-port-pack/Cargo.toml` | `c9c5afa5f910cfe58c33fcd343a1c17a609bfa95` | 1,081 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0101 | `crates/horizon-prepare/Cargo.toml` | `4eb7f57a39a5e1b530b987153109700e551098e8` | 822 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0102 | `crates/horizon-protocol/Cargo.toml` | `90decc58f84ba06d496fe00fb1d6fdab95f0024e` | 1,457 | Rewrite required | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0103 | `crates/horizon-relay/Cargo.toml` | `f6d3edb40d3c56673e61c7233d32b8dc6c393271` | 471 | Unnecessary | Optional-future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0104 | `crates/horizon-release-sign/Cargo.toml` | `94f875baa7e03fa794030a30e8109f08028e0129` | 438 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0105 | `crates/horizon-server-files/Cargo.toml` | `6692a74b2007f60e88bc9d80592743e38bf2aa01` | 1,121 | Unnecessary | Optional-future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0106 | `crates/horizon-server-launch/Cargo.toml` | `abbbbe1a6a88cc3e7620f8ba5f93a8b436cfca4b` | 774 | Unnecessary | Optional-future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0107 | `crates/horizon-server/Cargo.toml` | `3e97e6e9797b8dde4deb8427958b69b96b976835` | 2,763 | Unnecessary | Optional-future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0108 | `crates/horizon-shader-api/Cargo.toml` | `9bbd42804c1d96aa9dfead1fcd90ceff91c33761` | 741 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0109 | `crates/horizon-shaders/Cargo.toml` | `6c1a2217c91d18499211e9ff866b7dbf9e9e9d51` | 724 | Unnecessary | Optional-future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0110 | `crates/horizon-system/Cargo.toml` | `be4e624ab9fe44ce680b2118765bc7a9824edf7b` | 280 | Unnecessary | Optional-future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0111 | `crates/horizon-telemetry-server/Cargo.toml` | `a6ed4812612267762eb2bb8b8a0b001bb1a69c62` | 1,411 | Unnecessary | Optional-future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0112 | `crates/horizon-telemetry/Cargo.toml` | `808155a32d9e9475b6161f8e0d658c092e845487` | 1,134 | Unnecessary | Optional-future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0113 | `crates/horizon-theme/Cargo.toml` | `57932339f88fa7072b5a65d9b015019a28826ef1` | 245 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0114 | `crates/horizon-threads/Cargo.toml` | `6d86d1f23e77f58051d8bac8ee9cbfa530856963` | 1,983 | Undetermined | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0115 | `crates/horizon-world/Cargo.toml` | `61fa5984344185f89d15d288662887448976a0bb` | 1,363 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0116 | `crates/starling-account/Cargo.toml` | `65ffb123011d8b4e968584856b5896d8f890eca0` | 764 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0117 | `crates/starling-catalog/Cargo.toml` | `010b80a92ec90cfbd843a45e739ded3b423b8a96` | 914 | Unnecessary | Optional-future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0118 | `packaging/android/AndroidManifest.xml` | `e2a80670c25fb32096f01cffc89849fd08984d5d` | 9,424 | Rewrite required | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0119 | `packaging/android/bedrock-controls.json` | `2f97af93b8a6e96d1c36b1c2cb1a2ecfc7eb83b9` | 15,723 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0120 | `packaging/android/build-server.txt` | `8f2b19fbd8903144696a7f00b0bdd9611ddcffad` | 53 | Unnecessary | Optional-future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0121 | `packaging/android/build_apk.py` | `3cc95699758969ae6d189fe16a08a5569038577f` | 30,659 | Rewrite required | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0122 | `packaging/android/java/io/github/juanluci/starling/DiagnosticsActivity.java` | `a08a736b379cdf96f484c12af91894cc18f35364` | 17,464 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0123 | `packaging/android/java/io/github/juanluci/starling/DisplayPreferences.java` | `c22687016bab695f38ee38e215360a653a4774e6` | 8,186 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0124 | `packaging/android/java/io/github/juanluci/starling/GameActivity.java` | `75a2b5ef05b1605de430fc04c8338854897c2d5d` | 185 | Unnecessary | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0125 | `packaging/android/java/io/github/juanluci/starling/GameFolder.java` | `587ac00b14a85cbe4cd931cb70f8c7f1e2a8f3d5` | 10,880 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0126 | `packaging/android/java/io/github/juanluci/starling/GameFolderProvider.java` | `0716f977a7a8434748abca7de88f38c2dcb6ed73` | 9,420 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0127 | `packaging/android/java/io/github/juanluci/starling/HorizonImport.java` | `4d42e4d2b81ee29c680a064c6cff5b8332ca733a` | 11,402 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0128 | `packaging/android/java/io/github/juanluci/starling/LauncherActivity.java` | `ffdd5623c1b8fdf24a4091c4eb6fe7393e707bf8` | 15,240 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0129 | `packaging/android/java/io/github/juanluci/starling/NativeMods.java` | `30d7c46dc06572c0708a75ffa9227a8a86e26b05` | 7,392 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0130 | `packaging/android/java/io/github/juanluci/starling/StarlingActivity.java` | `b51c9fcc4af3356a22ee08b000b52c3f3d0430f7` | 47,164 | Rewrite required | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0131 | `packaging/android/java/io/github/juanluci/starling/StartupRecovery.java` | `1c35bed686462463dcf64cb8eb84eba46f3571c0` | 2,474 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0132 | `packaging/android/java/io/github/juanluci/starling/TextMirror.java` | `06c46b53382981b64bc0da6174f3a91ae4845f0d` | 13,224 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0133 | `packaging/android/java/io/github/juanluci/starling/UpdateProvider.java` | `f564a65403f43acf4c54386008200ccf9101a9aa` | 3,411 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0134 | `packaging/android/java/io/github/juanluci/starling/WorkService.java` | `5dcf3bd4c3b849a21e68e39ff3c0673ab665294d` | 4,380 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0135 | `packaging/android/mod_build_gateway.py` | `5283430a3047d72e50dc6595f449342b0d506c9e` | 39,128 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0136 | `packaging/android/mod_build_once.py` | `1c6f116e6d95310edd4f2bf22d32681ad037390d` | 2,762 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0137 | `packaging/android/mod_build_sandbox.sh` | `2abbd7aa2ad3e7951eb776b2e61330f6b005f565` | 3,119 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0138 | `packaging/android/mod_build_server.py` | `317c8053a58864fdccee755f5af4138180cf2b3a` | 13,930 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0139 | `packaging/android/native-hooks-0.8.json` | `12163a3bb5551046fe622f959b382e61556fbecc` | 123,749 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0140 | `packaging/android/native/java_launcher.c` | `746233c33abd3af4a2f1bcf26d1eca1c1cad4dc3` | 2,953 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0141 | `packaging/android/native_build.sh` | `244c4381e6607526e6ea3ec6f2ced41711f8018f` | 8,486 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0142 | `packaging/android/native_mixins_source.py` | `5b5c905cd4ffded1b584a5c74309a7e3e6dfd813` | 4,828 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0143 | `packaging/android/native_mod_adapt.py` | `58befd37e3317e76cfc5708691a6d09eaf919e6a` | 41,803 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0144 | `packaging/android/native_mod_permissions.py` | `b043eccdf8fa7ec2ce0e1412dfc8c356180382e9` | 2,255 | Unnecessary | Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0145 | `packaging/android/release-notes.md` | `220fa9a20e5800df1583ba374a5460da5e9f3e76` | 4,763 | Unnecessary | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0146 | `packaging/android/release_assets.py` | `49de32baa084f5535a1d884db0616f90e38eb816` | 944 | Unnecessary | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0147 | `packaging/android/res/values-v31/themes.xml` | `e009fd3b8005a5f9192bb62bef3c8b0b7de510c6` | 503 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0148 | `packaging/android/res/values/diagnostics.xml` | `877260537f84808a8cc72f46ea9a932733f7eddc` | 1,615 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0149 | `packaging/android/res/values/folders.xml` | `df72f7b6e950ad21913fe886144aac69b33663ee` | 163 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0150 | `packaging/android/res/values/themes.xml` | `e5ed0b8c627d200b19b471324299da438ce98917` | 236 | Adaptable | Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0151 | `packaging/android/res/xml/shortcuts.xml` | `dda4f27994351c2079928f35fae4cf2f1e3d076d` | 474 | Adaptable | Android-specific, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0152 | `packaging/android/wasm-probe/.gitignore` | `64202817ba6c81d8c3420ef63e83e1e444391fa9` | 131 | Unnecessary | Test-only, Optional/future | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0153 | `packaging/android/wasm-probe/Cargo.toml` | `9651e79459f777d00941e93b4c0ca2a7bc871173` | 636 | Adaptable | Reference, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0154 | `packaging/android/wasm-probe/horizon-mod.toml` | `30605724107a7fbd9732f507621bca7e0325a4af` | 420 | Adaptable | Reference, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0155 | `packaging/android/wasm-probe/src/lib.rs` | `abfc4ca19f454b9459f22d6605a61f1f2f6063f8` | 1,657 | Unnecessary | Example-only, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0156 | `crates/horizon-prepare/build.rs` | `fa2ef8a11a266835200d2de00bcb31c0dd2ce4cb` | 1,479 | Adaptable | Build-tooling, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0157 | `crates/horizon-prepare/output-versions.txt` | `681d29a54960c1057ba0868e33842e628cbcf767` | 470 | Unnecessary | Reference, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0158 | `crates/horizon-prepare/src/artifacts.rs` | `9b204ca7a5a9fb80eba70f018cda3ab2caf7d09f` | 95,094 | Adaptable | High-relevance, Version-specific, Rewrite-required-for-1.20.1 | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0159 | `crates/horizon-prepare/src/check.rs` | `f7f4fbbef78689263fa91c59e1494559c13e415a` | 11,843 | Adaptable | High-relevance, Rewrite-required-for-target | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0160 | `crates/horizon-prepare/src/exporters.rs` | `8e5977774a66d2eecca3dac602a9b635e2b933af` | 8,700 | Adaptable | Reference, Java-tooling, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0161 | `crates/horizon-prepare/src/files.rs` | `484c7bf7bd65b0042cfb13392e5fe26a6d7f9b80` | 6,611 | Adaptable | High-relevance, Security-sensitive | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0162 | `crates/horizon-prepare/src/inventory.rs` | `826623c767a6bdec4dc14dc69bf98c5fed186934` | 6,420 | Adaptable | Specialized, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0163 | `crates/horizon-prepare/src/java.rs` | `1788fe553a2c8fd6bca92b2bc037e919abb72e68` | 26,273 | Adaptable | High-relevance, 64-bit-memory-risk, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0164 | `crates/horizon-prepare/src/launch_api.rs` | `b1e5649a4a3fa318dd06fac9e917f1cbf2ec0098` | 4,463 | Adaptable | Reference, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0165 | `crates/horizon-prepare/src/lib.rs` | `e5e883e497c416df46562573d4ff30ea8232a6db` | 79,633 | Rewrite required | Core-reference, Version-specific, Security-sensitive | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0166 | `crates/horizon-prepare/src/main.rs` | `0ad91063efe3f92eccbc91e61bb9b7c20468014d` | 16,566 | Adaptable | Reference, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0167 | `crates/horizon-prepare/src/pool.rs` | `017dde877f6049b3a28e185eaf6be87876d42213` | 5,601 | Adaptable | High-relevance, Memory-sensitive | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0168 | `crates/horizon-prepare/src/pyjson.rs` | `f8e98787ced084196bec50931268e5594241f2b5` | 18,223 | Adaptable | Reference, Correctness-edge-case | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0169 | `crates/horizon-prepare/src/sounds.rs` | `894f6dd21f8d121287a20d74cdba1ddad7502c64` | 40,615 | Adaptable | Optional/future, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0170 | `crates/horizon-prepare/src/survival.rs` | `16c451c3265c1d7f3dc1d47f698376de35cec126` | 5,523 | Unnecessary | Version-specific, Reference | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0171 | `crates/horizon-prepare/src/worker.rs` | `d2fef5949a8a43116f3770ff208d5dbc63185600` | 2,686 | Adaptable | Process-management, Security-sensitive | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0172 | `crates/horizon-prepare/tests/java_selection.rs` | `ceed747f617197e22595f28fec534682b7669ccf` | 5,602 | Adaptable | Test-only, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0173 | `crates/horizon-prepare/tests/support/java_probe.rs` | `607c837cc359c8f5330cc9b9a6e37f3f873c70a0` | 779 | Unnecessary | Fixture-only | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0174 | `native-mods/prebuilt.txt` | `6346d2a528ed76504aea2d5c7bac673ca1b13c7d` | 194 | Unnecessary | Optional/future, License-review-required, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0175 | `native-mods/wrench/horizon-native.json` | `3b74f67e640d04873322903a1f57def99e273de9` | 132 | Unnecessary | Optional/future, Version-specific, License-review-required | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0176 | `native-mods/wrench/mixins/wrench/click.rs` | `bb369892710f30646c0d4b99c06f68dc6f7d3f4a` | 301 | Unnecessary | Optional/future, Version-specific, License-review-required | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0177 | `native-mods/wrench/mixins/wrench/horizon-mixin.toml` | `9f08c84af68bab904a08e03442e1638c48e897b0` | 2,264 | Unnecessary | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0178 | `native-mods/wrench/mixins/wrench/list.rs` | `485ef8f278cd26edfb915d5ed6477f5128d14228` | 406 | Unnecessary | Optional/future, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0179 | `native-mods/wrench/mixins/wrench/native.rs` | `73d1a59752c9e38372c9cc2ad7f1fcd9353589ca` | 8,415 | Unnecessary | Optional/future, Version-specific, Security-sensitive, License-review-required | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0180 | `native-mods/wrench/mixins/wrench/runtime.rs` | `45ecadef8071b9f4520bb5b9773378f1ad136840` | 11,897 | Unnecessary | Optional/future, Version-specific, Security-sensitive, License-review-required | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0181 | `native-mods/wrench/mixins/wrench/settings.rs` | `54f314f44b2e285d2aff8f54e7d455d112315138` | 274 | Unnecessary | Optional/future, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0182 | `native-mods/wrench/mixins/wrench/use.rs` | `ad9dde8244d48878a2609d096b16ecc97333b319` | 470 | Unnecessary | Optional/future, Version-specific, Security-sensitive | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0183 | `xtask/Cargo.toml` | `1724506d38b04ca27f462e3c47390d0a1b39fafd` | 639 | Adaptable | Build-tooling, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0184 | `xtask/src/main.rs` | `2f52218684875b739fd364f43c017fa35b565d83` | 28,326 | Rewrite required | Security-critical, Build-tooling, Destructive-side-effect | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0185 | `xtask/src/mod_api.rs` | `d426ba5cc5a1568b5f9eb4ed86fe3f6cf860e41e` | 1,305 | Unnecessary | Build-tooling, Mod-only | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0186 | `xtask/tests/book_chapters.rs` | `b7a1efb8b26f19181ec48375f51989cb19e8c63d` | 1,125 | Unnecessary | Test-only | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0187 | `xtask/tests/packaging.rs` | `ebdb6aacff0844d75a6f62c6784388fce15022f0` | 3,520 | Adaptable | Test-only, Security-sensitive | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0188 | `launcher/Cargo.toml` | `3d870ec8c6e712830eaed5502333c0ff0e0b7bb6` | 7,565 | Unnecessary | Desktop-only, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0189 | `launcher/build.rs` | `5f008cb9ee4767553781686d4475cd3acde1fb00` | 1,953 | Unnecessary | Desktop-only, Build-tooling | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0190 | `crates/horizon-client-input/src/gamepad/android.rs` | `493a81f5afe27accf2d7cec4adb93fdeda63a1bf` | 12,201 | Adaptable | High-relevance, Android-input, Lifecycle-risk | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0191 | `crates/horizon-client-input/src/input.rs` | `f278785c80cba4b72e29b65894e149ad90410514` | 3,729 | Adaptable | High-relevance, Android-input, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0192 | `crates/horizon-client-render/src/android_display.rs` | `2f6eccbc645822d54ba9cbd103a88bffe325bd2e` | 5,494 | Adaptable | High-relevance, Android-rendering, Device-dependent | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0193 | `crates/horizon-client-render/src/android_runtime.rs` | `377aa2c5161de607831ebbd9375ceaccc940bc3c` | 5,846 | Adaptable | High-relevance, Android-runtime, Device-dependent | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0194 | `crates/horizon-client-render/src/lib.rs` | `d0c32c9bc3150586194ad35d6ed742e4b87f436c` | 5,183 | Adaptable | Architecture-reference, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0195 | `crates/horizon-client/src/android.rs` | `249293f8c31476bca19ea2f19067a99314b6083b` | 65,839 | Adaptable | High-relevance, Android-runtime, Input-risk, Storage-integrity-risk | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0196 | `crates/horizon-client/src/android_lib.rs` | `cd0f365f37ecf5baf67a41d644bd0592f70ca0ac` | 9,621 | Adaptable | High-relevance, Android-ABI, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0197 | `crates/horizon-client/src/entry.rs` | `8ff18284e13ea4d25a148c40ed42a3a0d6a2b92a` | 21,482 | Adaptable | High-relevance, Startup-sequencing, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0198 | `crates/horizon-client/src/ha_launcher/device_runtime.rs` | `aaf7d0faf0ae06801ff80b209ee6ee1c9d277f03` | 7,837 | Adaptable | Optional/future, Device-dependent | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0199 | `crates/horizon-client/src/ha_launcher/platform.rs` | `628476b9df9effc1a8723e82aee3b0a8d3629451` | 27,115 | Adaptable | Android-platform, Security-boundary, Device-dependent | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0200 | `crates/horizon-client/src/lib.rs` | `1556762f1da73eb7b642eed46d3023024bc3b171` | 1,293 | Adaptable | Architecture-reference, Version-specific | `AUDIT_LEDGER_1_200.md` | COMPLETE_STATIC |
| 0201 | `crates/horizon-game/build.rs` | `a809ee5fef749fc59afc70ee4b7aab67c87822a3` | 238 | Unnecessary | Desktop-only, Build-tooling, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0202 | `crates/horizon-game/src/lib.rs` | `4b9cb3ab4ae6a2ca260ac8dba111a0917a3b6631` | 1,556 | Adaptable | High-relevance, Startup-sequencing, Version-specific, Mod-host-dependent | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0203 | `crates/horizon-game/src/main.rs` | `0f61f26c1a3e7c41a45c2adc7bb95fa2788eaae3` | 509 | Adaptable | High-relevance, Startup-sequencing, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0204 | `crates/horizon-game/tests/busy_launch.rs` | `e7bdcdfe822b358b37a91cbd88e1a62eac38e4cc` | 2,360 | Adaptable | Test-only, Build-dependent, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0205 | `crates/horizon-game/tests/compile_child.rs` | `f4dbb43277dedfd81601f999da48bdcf465719d9` | 754 | Unnecessary | Test-only, Mod-only, Build-dependent, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0206 | `crates/horizon-game/tests/dedicated_walk.rs` | `656851000fe9a414562d2c6a1dc6d950ae7bf3ef` | 10,096 | Adaptable | Test-only, High-relevance, Resource-dependent, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0207 | `crates/horizon-game/tests/launch_api.rs` | `aa100f7947a739e76283b9627378658fe8c560dd` | 6,683 | Adaptable | Test-only, Filesystem-risk, Build-dependent, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0208 | `crates/horizon-core/src/biome.rs` | `b316c59ced6fb7b88dc72e43437d9f36293b38c1` | 12,313 | Adaptable | High-relevance, Worldgen, Version-specific, Daily-test-only | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0209 | `crates/horizon-core/src/biome/seed_hash.rs` | `e88d67ae1ddc37507f074f3498bd0763ff3b901b` | 2,780 | Adaptable | Worldgen, Version-specific, Cryptographic-primitive | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0210 | `crates/horizon-core/src/density/graph/compiler.rs` | `253571c56e7856710e4d25fb6a97a8e05c8ce5f3` | 20,204 | Adaptable | High-relevance, Worldgen, Performance-sensitive, Version-specific, Incomplete | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0211 | `crates/horizon-core/src/density/graph/mod.rs` | `5ef38e91ca2ee0cdda93db3058369d2591f67c41` | 27,096 | Adaptable | High-relevance, Worldgen, Incomplete, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0212 | `crates/horizon-core/src/density/mod.rs` | `7338e1c74e13072f4cffb14bab19996376043a90` | 19,196 | Adaptable | High-relevance, Performance-sensitive, Numerical-edge-risk, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0213 | `crates/horizon-core/src/density/terrain_noise.rs` | `908a0657621a80f10f7e2ddfdfb0a535cfe5bba9` | 7,260 | Adaptable | High-relevance, Worldgen, Numerical-edge-risk, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0214 | `crates/horizon-core/src/dimension.rs` | `0b95d0fca85897035ed8dccc64f64066a0e09113` | 815 | Adaptable | Core-model, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0215 | `crates/horizon-core/src/game_mode.rs` | `3bcb433ed3e1c5d5bcee05b4fab031ad8a910118` | 2,424 | Adaptable | Core-model, Gameplay, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0216 | `crates/horizon-core/src/geometry/mod.rs` | `f0dda7aeb85400b79dea3e7647151ee463ad2f18` | 23,364 | Adaptable | High-relevance, Numerical-edge-risk, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0217 | `crates/horizon-core/src/geometry/movement.rs` | `21ed18302ce729502c4a02075f2f77970f2dce22` | 20,319 | Adaptable | High-relevance, Performance-sensitive, Integration-boundary, Test-cost-risk, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0218 | `crates/horizon-core/src/identifier.rs` | `04c7f371cc22e10a64b1a38ee7b94c7b6e8a0da0` | 4,960 | Adaptable | High-relevance, Registry-boundary, Validation-edge-risk, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0219 | `crates/horizon-core/src/json_nbt.rs` | `433a861137eca7f7d120f4eeb4529c8bc8330bbe` | 26,506 | Adaptable | High-relevance, Data-boundary, Lossy-conversion, Fuzzing-needed, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0220 | `crates/horizon-core/src/lib.rs` | `8f856e33eef77c36b26c4ae4acd430863e75e751` | 1,131 | Adaptable | Architecture-reference, Incomplete, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0221 | `crates/horizon-core/src/nbt.rs` | `cb195d932397b0decb9bee13e1192d307fef334e` | 71,560 | Adaptable | High-relevance, Security-sensitive, Data-integrity-risk, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0222 | `crates/horizon-core/src/noise/mod.rs` | `c211801caa623065d651a1ffd1f510af8d9089c2` | 10,604 | Adaptable | High-relevance, Worldgen, Determinism-sensitive, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0223 | `crates/horizon-core/src/noise/normal.rs` | `1a0b8b85317eb10afecdb2042227c5cca1689225` | 13,116 | Adaptable | High-relevance, Worldgen, Allocation-bound, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0224 | `crates/horizon-core/src/noise/perlin.rs` | `ba554eaf2a6658868fb7d3bf7e718db279427554` | 22,014 | Adaptable | High-relevance, Performance-sensitive, Numerical-edge-risk, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0225 | `crates/horizon-core/src/noise/simplex.rs` | `abfb2eb9c2fce6c7b67ce2a48e3f4526ea4cd999` | 4,648 | Adaptable | Worldgen, Numerical-precision, Version-specific, Limited-local-tests | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0226 | `crates/horizon-core/src/noise/volume.rs` | `61f87b848f388e47ed563dc053b727a601b9859a` | 3,474 | Adaptable | High-relevance, Worldgen, Bounds-sensitive, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0227 | `crates/horizon-core/src/paletted.rs` | `8a6957ead1cc8411bbed8ace7f1a21d2c57de65d` | 65,629 | Adaptable | High-relevance, Protocol-boundary, Data-integrity-risk, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0228 | `crates/horizon-core/src/position.rs` | `500a0dd9a24eb5ac36bf53fac5e090c9a6f4f23a` | 5,644 | Adaptable | High-relevance, Coordinate-contract, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0229 | `crates/horizon-core/src/position/iter.rs` | `58385753848bbe1257e5709e5da725738d1abbbe` | 5,430 | Adaptable | High-relevance, Bounds-sensitive, Determinism-sensitive, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0230 | `crates/horizon-core/src/prepared_files.rs` | `cf6eec93085b71ee7fbc07a5be0a545ba7086801` | 27,508 | Rewrite required | Security-critical, Filesystem-boundary, Storage-integrity-risk, Android-relevant | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0231 | `crates/horizon-core/src/random.rs` | `76030d148ac5a286e55d787030ea701d3a0af775` | 14,143 | Adaptable | High-relevance, Determinism-critical, Numerical-edge-risk, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0232 | `crates/horizon-core/src/random/hash.rs` | `15cd501744758e242037a067ea6006124784962f` | 5,788 | Adaptable | Determinism-critical, Cryptographic-primitive, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0233 | `crates/horizon-core/src/random/ordered.rs` | `b5220ff698487b64172ec661721a8e6837fb1561` | 19,760 | Adaptable | Concurrency-sensitive, Determinism-critical, Panic-path-risk, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0234 | `crates/horizon-core/src/random/positional.rs` | `100bc672ba2d29ccb37ff38b3b7cddd3f601feda` | 6,149 | Adaptable | High-relevance, Determinism-critical, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0235 | `crates/horizon-core/src/random/worldgen.rs` | `8115835d116a93b113f5c89cfb18f5831de5b2c7` | 6,801 | Adaptable | High-relevance, Determinism-critical, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0236 | `crates/horizon-core/src/storage.rs` | `62e0ef8e01bd15b4b10919333766a0b828437d74` | 15,684 | Adaptable | High-relevance, Performance-sensitive, Bounds-contract, Android-relevant, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0237 | `crates/horizon-core/src/version.rs` | `29994823ce19c7c531b3456dc4727c4501ea97b1` | 1,141 | Essential | High-relevance, Version-mismatch, Release-blocker | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0238 | `crates/horizon-protocol/src/adapter.rs` | `94100d22c772665162d61da36fbf3a577f1a580e` | 22,774 | Adaptable | High-relevance, Protocol-boundary, Version-mismatch, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0239 | `crates/horizon-protocol/src/adapter/client_session.rs` | `e3fb3683283d432b45f0f8543a801e12266b4c17` | 55,566 | Adaptable | Protocol-state-risk, Version-specific, Server-compatibility-only | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0240 | `crates/horizon-protocol/src/adapter/session.rs` | `d9be459ff75156857eca3cd3bdf6685d79ea6835` | 19,858 | Adaptable | Protocol-state-risk, Validation-gap, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0241 | `crates/horizon-protocol/src/adapter/translate.rs` | `369e338c6da1511d8ca1517749655d52244896c2` | 123,142 | Adaptable | High-relevance, Protocol-boundary, Incomplete, Security-sensitive, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0242 | `crates/horizon-protocol/src/adapter/v1_20_2.rs` | `b73ac2a19019fad8aadcd752d01bf13aa1715eaa` | 3,907 | Unnecessary | Protocol-data, Version-specific, Version-mismatch | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0243 | `crates/horizon-protocol/src/adapter/v1_20_2_ids.rs` | `a32ca9195085b2fadf849107a5112de638da9b09` | 196,158 | Adaptable | Protocol-data, Registry-boundary, Version-specific, Non-bijective-alias | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0244 | `crates/horizon-protocol/src/adapter/v1_20_3.rs` | `4d7a66630a68b6f6ad61257bf169f5b1490c97cc` | 3,962 | Unnecessary | Protocol-data, Version-specific, Version-mismatch | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0245 | `crates/horizon-protocol/src/adapter/v1_20_6.rs` | `913a9340c352052f8fd1e1c1676205ced7c577b5` | 4,097 | Unnecessary | Protocol-data, Version-specific, Version-mismatch | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0246 | `crates/horizon-protocol/src/buf.rs` | `61218d64d0753db90bcb9d04631bebfb1570e472` | 31,941 | Rewrite required | Security-critical, Protocol-boundary, Data-integrity-risk, Validation-gap | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0247 | `crates/horizon-protocol/src/connection.rs` | `399771f9337fb27e452e1ed0f43446fce8b1b8e9` | 44,416 | Adaptable | High-relevance, Network-boundary, Resource-bound-risk, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0248 | `crates/horizon-protocol/src/frame.rs` | `d3769c0bfd54d6f92184c099ec2e1d0b1ebd4ede` | 16,288 | Adaptable | High-relevance, Security-sensitive, Compression-boundary, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0249 | `crates/horizon-protocol/src/ids.rs` | `892b6af9a53c105ad663c56c07db9fe3714a61b8` | 22,066 | Unnecessary | Protocol-data, Version-specific, Version-mismatch | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0250 | `crates/horizon-protocol/src/lib.rs` | `85f8ef203744c5af05196b97824565c17e7e9612` | 4,336 | Adaptable | Architecture-reference, Mod-only, Server-oriented, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0251 | `crates/horizon-protocol/src/packets/configuration.rs` | `f66cd14b1ee522c59eaef4bfa3929e809655e188` | 15,735 | Adaptable | Version-specific, Network-boundary, Validation-sensitive | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0252 | `crates/horizon-protocol/src/packets/handshake.rs` | `69a6c4d0d495e91f5a170dd5761454b80997241f` | 3,113 | Adaptable | High-relevance, Network-boundary, Proxy-specific, Version-sensitive | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0253 | `crates/horizon-protocol/src/packets/login.rs` | `e39ce3dd3eb63f8402eed8e97d8fc92c4365b2a5` | 7,300 | Adaptable | High-relevance, Security-sensitive, Network-boundary, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0254 | `crates/horizon-protocol/src/packets/mod.rs` | `99b69fcc1db6a041b18257f642edec3af94fa6aa` | 6,044 | Adaptable | High-relevance, Version-specific, Parser-boundary | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0255 | `crates/horizon-protocol/src/packets/play.rs` | `9b43f818bf4a1e3c86efc853655f9b441b176912` | 148,503 | Undetermined | Legacy decision: Primary: Do not port wholesale; Critical, Protocol-data, Version-mismatch, Parser-boundary, Resource-limit-risk | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0256 | `crates/horizon-protocol/src/packets/status.rs` | `b4ec4c5ae81ad9ec4c621a472c3c86c6401bc08f` | 1,438 | Adaptable | Low-complexity, Network-boundary, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0257 | `crates/horizon-protocol/src/registry.rs` | `460d61cb019f10de5d39d0c51b0897e7084a8f99` | 30,484 | Adaptable | Registry-boundary, Version-specific, 32-bit portability-risk, Data-validation | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0258 | `crates/horizon-world/src/block_collision.rs` | `4da45b341f1b9117949c3e648e1d5e682bb6e0da` | 13,671 | Adaptable | Collision-critical, Error-suppression, Dynamic-world-dependency, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0259 | `crates/horizon-world/src/block_properties.rs` | `15d59ea4ed05ede05f0bbf5b2442a5ffa4d3dcf1` | 8,815 | Adaptable | Physics-critical, Cache-derived, Heuristic-risk, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0260 | `crates/horizon-world/src/block_state_properties.rs` | `56e959ca0464f4ff660da8dbe7ff6a29522dbe53` | 14,206 | Adaptable | Memory-lifetime-risk, Global-state, Mobile-performance | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0261 | `crates/horizon-world/src/chunk.rs` | `b7e05cc524d90f4672d71748f9d545ec16ac15f7` | 54,891 | Adaptable | Persistence-critical, Data-version-gate, Storage-only, Version-mismatch | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0262 | `crates/horizon-world/src/chunk_status.rs` | `d74fbd11224b82e6fa60bb99dd5cd16424c99685` | 3,306 | Adaptable | Version-specific, Generation-pipeline, Data-table | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0263 | `crates/horizon-world/src/level/classes.rs` | `216bf6b4c370f908783ec136ed8d1bfdffd74a41` | 20,413 | Adaptable | Version-specific, Mod-surface, Fixed-capacity-table | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0264 | `crates/horizon-world/src/level/data.rs` | `d63b41f63ce55ee9182cfd11c2aabd8c402e3c46` | 41,643 | Adaptable | Data-integrity-critical, Cache-dependency, Narrowing-cast-risk, Version-mismatch | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0265 | `crates/horizon-world/src/level/fluids.rs` | `7c6a00c1a3e81f930a13878d44244490abe784b7` | 42,672 | Adaptable | Simulation-critical, Shape-error-fallback, Host-world-dependency, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0266 | `crates/horizon-world/src/level/mod.rs` | `66cf6707c5d0b9dca6ac35cc604f4c858f17e060` | 83,722 | Undetermined | Legacy decision: Primary: Do not import as a standalone engine; Integration-critical, Large-interface, Default-hook-risk, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0267 | `crates/horizon-world/src/level/pistons.rs` | `714d576ee0c6d7a70cc3d9c2ffe670ba9d4057fd` | 42,448 | Adaptable | Simulation-critical, Ordering-sensitive, Client-server-asymmetry, Block-entity-lifecycle | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0268 | `crates/horizon-world/src/level/place.rs` | `25f151f0f3340af85620121c602d6285ef5d3d47` | 76,468 | Adaptable | Interaction-critical, Multi-block-state, Host-hook-dependency, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0269 | `crates/horizon-world/src/level/query.rs` | `5b09b202a930643121e57efdf22d31d0b54b5877` | 18,260 | Adaptable | Collision/support-critical, Dynamic-world-dependency, Fallback-semantics | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0270 | `crates/horizon-world/src/level/states.rs` | `8d2544953e51ed2db08fcf0d2ea44925050e6972` | 13,403 | Adaptable | Registry-order-critical, Narrowing-cast-risk, Silent-fallback | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0271 | `crates/horizon-world/src/level/tick.rs` | `ae8eb0d07ad99838c2f269c8aef3395a4587add7` | 91,560 | Undetermined | Legacy decision: Primary: Do not port before implementing target tick owner; Simulation-critical, Error-suppression, Scheduler-ordering, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0272 | `crates/horizon-world/src/level/update.rs` | `3a1bc4be1a4c640ae0d59b50265e42e0383fde98` | 27,160 | Adaptable | Mutation-critical, Ordering-sensitive, High-cap, Silent-drop-risk, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0273 | `crates/horizon-world/src/level/weather.rs` | `8fd0d1c59864e913a5badb1becd8a868642b23bb` | 5,428 | Adaptable | Worldgen-data-dependency, Lighting-dependency, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0274 | `crates/horizon-world/src/lib.rs` | `70f73e7bd3ef94ae965f2bbba3a76b22372511f3` | 3,746 | Undetermined | Legacy decision: Primary: Do not import wholesale; Architecture-map, Scope-expansion-risk, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0275 | `crates/horizon-world/src/main.rs` | `90de49cdf3b40db325bcab12aaa205d5a1661651` | 7,972 | Unnecessary | CLI-only, Storage-only, No-game-loop, Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0276 | `crates/horizon-world/src/registry.rs` | `9ad697be3d21b072c722faff5036d024904341db` | 24,992 | Undetermined | Legacy decision: Primary: Foundational to block-state and chunk decoding.; Adapt after regenerating all data for 1.20.1. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0277 | `crates/horizon-world/src/registry/data.rs` | `1d434643f43d5a62138985da269cff2c62f2a260` | 997 | Undetermined | Legacy decision: Primary: Moderate: generic indexing pattern for compact state maps.; Adapt only the generic index design. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0278 | `crates/horizon-world/src/registry/json.rs` | `834d1f205cb922bfa379f7168f64d270ce947d6d` | 4,128 | Undetermined | Legacy decision: Primary: Useful for resource/data ingestion.; Adapt with strict diagnostics and target schema. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0279 | `crates/horizon-world/src/worldgen.rs` | `d36608dac69c766c345dd2668e8b462c99d1cc32` | 10,063 | Undetermined | Legacy decision: Primary: Useful subsystem inventory.; Reference only. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0280 | `crates/horizon-world/src/worldgen/biome.rs` | `7847d679ba15de8d304d08213fc3a15fa8414598` | 5,105 | Undetermined | Legacy decision: Primary: High for biome selection and world identity.; Adapt after target data rebuild. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0281 | `crates/horizon-world/src/worldgen/biome_source.rs` | `8120b5d58d2a593985fa778347282a1e7312c793` | 3,202 | Undetermined | Legacy decision: Primary: Useful small algorithm components.; Adapt after target codecs/data. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0282 | `crates/horizon-world/src/worldgen/generator.rs` | `f26aa10831841ca71af27cd33997209ac2337a80` | 183,731 | Undetermined | Legacy decision: Primary: Very high for generation workload understanding; Do not port wholesale | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0283 | `crates/horizon-assets/src/bake.rs` | `8aaa29e2d75be965fdfdd247e8e64c87bd2936ea` | 25,762 | Undetermined | Legacy decision: Primary: High for asset-to-mesh architecture.; Adapt after renderer and 1.20.1 resources. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0284 | `crates/horizon-assets/src/blockstate.rs` | `1e0c304a52a178dde34579a77b9f7562c834bd3a` | 9,862 | Undetermined | Legacy decision: Primary: High for connecting states to models.; Adapt with target resource set. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0285 | `crates/horizon-assets/src/item_model.rs` | `6a68b2559b579bbbe760b6a2fe6437fbb7930381` | 82,104 | Undetermined | Legacy decision: Primary: High for inventory/held-item rendering architecture.; Adapt selected 1.20.1 subset only. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0286 | `crates/horizon-assets/src/lib.rs` | `387bc1beefb56d804e2f425c78dbacd02b1e7d1b` | 386 | Undetermined | Legacy decision: Primary: Useful module inventory.; Reference only. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0287 | `crates/horizon-assets/src/model.rs` | `214548b03cc537a6c56f3fe53b91b24620f79187` | 24,388 | Undetermined | Legacy decision: Primary: High for generic JSON-to-model step.; Adapt with strict target parser and loader allowlist. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0288 | `crates/horizon-assets/src/model_loaders.rs` | `57143f57cc10f92823b73ec9988568b1af64a6fe` | 1,937 | Undetermined | Legacy decision: Primary: Extension framework, not needed by Vanilla; Low initially. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0289 | `crates/horizon-assets/src/resolve.rs` | `9cd763548a33966853ef824ff862c71a383e9f57` | 36,889 | Undetermined | Legacy decision: Primary: High for dependency resolution.; Adapt with narrow target loader set and cache hardening. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0290 | `crates/horizon-assets/src/resource_source.rs` | `1be6c0ac97b38a75fc04eb616c7b660dda7c314e` | 38,376 | Undetermined | Legacy decision: Primary: Very high for Java assets and resource packs.; Adapt with explicit errors/mobile limits. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0291 | `crates/horizon-assets/src/zip.rs` | `9606bb5f47b93d2c38f1d30dc76cc3be01d96401` | 36,859 | Undetermined | Legacy decision: Primary: High for loading Java assets.; Adapt only after hardening. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0292 | `crates/horizon-items/src/blocks.rs` | `f0bf529d89a3053d345aaffbda681f1ef5478f30` | 25,895 | Undetermined | Legacy decision: Primary: High for rendering/collision queries.; Adapt after target data export. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0293 | `crates/horizon-items/src/enchant.rs` | `49ce5a98c285dc0c280f1d427399483ea5e1ccc8` | 90,597 | Undetermined | Legacy decision: Primary: Useful model of enchant/loot semantics but not MVP rendering/network.; Adapt only after target registry/schema rebuilt. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0294 | `crates/horizon-items/src/equipment.rs` | `3288b3f31a1d4a51ee68486a052c9460172ef01c` | 4,868 | Undetermined | Legacy decision: Primary: Moderate for entity/inventory presentation.; Adapt against target entity slot schema. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0295 | `crates/horizon-items/src/item_data.rs` | `4bee9de8889eafb98f5c41aad39b4fbfac4f06b9` | 151,996 | Undetermined | Legacy decision: Primary: High reference for persistence concepts, not directly compatible.; Do not port wholesale | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0296 | `crates/horizon-items/src/item_data/component_values.rs` | `ec7cbedccb63490faaeb55d9b3f4970bb372d1c8` | 5,191 | Undetermined | Legacy decision: Primary: Strict membership is useful; Generic validation pattern. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0297 | `crates/horizon-items/src/item_nbt.rs` | `57e9f69e1f1e162d538d3361db6fee7a6ea7e773` | 22,216 | Undetermined | Legacy decision: Primary: Coupled to newer Data Components; High architectural relevance for persistence. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0298 | `crates/horizon-items/src/items.rs` | `be6785da0db9e0b3e9713cf9b8f784cec8390827` | 205,636 | Undetermined | Legacy decision: Primary: Version-bound later components/mod hooks. location_check defaults true without host callback (fail-open). Numeric conversions/ranges sometimes unchecked. max_stack accepts zero while loot split subtracts it in a loop, risking non-termination. Loot roll/candidate counts and RNG bounds need limits.; Very high for inventory/loot understanding, but not wholesale portable. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0299 | `crates/horizon-items/src/lib.rs` | `69875701063e85e0ab495603fae04f2f22828b9c` | 889 | Undetermined | Legacy decision: Primary: Includes broad gameplay/mod helpers not all needed in Vanilla Android; Module inventory only. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0300 | `crates/horizon-items/src/mining.rs` | `59720d750f4a515231b721046c1a29b644b8fd76` | 9,539 | Undetermined | Legacy decision: Primary: Compact portable math, but inputs are trusted. hardness zero intentionally yields instant progress; High for block interaction once player/world state exists. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0301 | `crates/horizon-client-core/examples/nbt_path_reader_probe.rs` | `2e24857763a6d03586d11a97c54bdfb050f17921` | 929 | Unnecessary | Test-only, Fixture-only, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0302 | `crates/horizon-client-core/src/block_entity_nbt.rs` | `538f67adf124ae16f549f27f650b9f0b6d84700d` | 45,685 | Rewrite required | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0303 | `crates/horizon-client-core/src/block_entity_types.rs` | `edc386b0d00e89f6aae532e2e3e02715c0222e8d` | 12,368 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0304 | `crates/horizon-client-core/src/bossbar.rs` | `f5d8031bdd7d902eb41105341600d54b3ab4f87d` | 7,724 | Rewrite required | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0305 | `crates/horizon-client-core/src/component.rs` | `ed3569e607ba058c951ba90d00a669fb89454202` | 58,862 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0306 | `crates/horizon-client-core/src/fastutil_order.rs` | `05e12af79bdad68c2939d99026d08b49078ea00a` | 8,555 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0307 | `crates/horizon-client-core/src/gamerules.rs` | `fcfe79b7670f2fb805a49f02550e6a6410f9571a` | 31,267 | Rewrite required | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0308 | `crates/horizon-client-core/src/identifier.rs` | `a2fe1cd1327223aada1f4a3afced8e0b037c0963` | 1,351 | Adaptable | Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0309 | `crates/horizon-client-core/src/key_display.rs` | `04631ad2c2cc52f0bd64144a1754bda7ed80883b` | 10,942 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0310 | `crates/horizon-client-core/src/lang.rs` | `7b24fd84906140aa560971673804a26bf23ac660` | 59,164 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0311 | `crates/horizon-client-core/src/lib.rs` | `fe29bd4011962217e326cd64df320479a71f0c94` | 915 | Adaptable | Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0312 | `crates/horizon-client-core/src/nbt_path.rs` | `a120b47234920d316562aa3596dd36774cf5149a` | 38,970 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0313 | `crates/horizon-client-core/src/nbt_value.rs` | `3cafe957300843abbf5d964b4da48a4a18a3a98b` | 1,056 | Adaptable | Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0314 | `crates/horizon-client-core/src/particle_type.rs` | `6d5ba7b8befd571f8e0b1a2ca7ede39323ee9cbb` | 8,687 | Rewrite required | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0315 | `crates/horizon-client-core/src/pattern.rs` | `0ddd3b826195dd440f066271b88c96804ced2cc5` | 4,735 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0316 | `crates/horizon-client-core/src/potions.rs` | `403759b53feb7517360a470672df49d6ec74c86c` | 15,805 | Rewrite required | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0317 | `crates/horizon-client-core/src/registries.rs` | `52e1d3d815953cfbc43da4c9025a004ecc58cef9` | 17,021 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0318 | `crates/horizon-client-core/src/scoreboard.rs` | `ce6ff504baa7537fff8053e4aebcbdb0a7fabbd1` | 59,645 | Rewrite required | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0319 | `crates/horizon-client-core/src/snbt.rs` | `e9e764afc63bc0e60372ae945eb9b4984663a69d` | 19,495 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0320 | `crates/horizon-client-core/src/sound_source.rs` | `d181d6ac5aae9abd6bcbc519cc4ac03bdb622a4e` | 243 | Rewrite required | Version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0321 | `crates/horizon-client-core/src/suggestion.rs` | `06adb7385c46a3bd904c59b29f680ce634c448ac` | 586 | Adaptable | Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0322 | `crates/horizon-client-core/src/text.rs` | `012abb1e3b51363f72d68f0ab81530ad7f90f0ff` | 74,503 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0323 | `crates/horizon-client-core/src/uuid.rs` | `a91b5e38f8fd699a95b0b102be01abdfae0a9167` | 1,766 | Adaptable | Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0324 | `crates/horizon-client-core/src/who.rs` | `34a6d0fa4a2d9c14e87b15b28143018ab00524fa` | 899 | Adaptable | Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0325 | `crates/horizon-client-input/src/actions.rs` | `ea178ce7b8c5bfb56a9b37039f00f1c3d19bfa67` | 6,480 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0326 | `crates/horizon-client-input/src/clipboard.rs` | `ba9d4e9aef6e6a2fe498f2907821d8855cc666ba` | 19,294 | Adaptable | Platform-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0327 | `crates/horizon-client-input/src/gamepad.rs` | `4479590a22e37c57296a5358578d8b00058764f5` | 108,858 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0328 | `crates/horizon-client-input/src/gamepad/radial_file.rs` | `19ead0c4efcfdb82572eca8cea60916eac1dbf4b` | 14,149 | Unnecessary | Optional-future, Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0329 | `crates/horizon-client-input/src/gameplay_guide.rs` | `5ac3a5a8c89d4bb8b93b1653dee70f4a3427c92c` | 35,926 | Unnecessary | Optional-future, Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0330 | `crates/horizon-client-input/src/held.rs` | `ce77d3f21c9ff53fd336bf86e5b5681214751e91` | 6,220 | Essential | Adaptable | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0331 | `crates/horizon-client-input/src/input_mode.rs` | `24dc84c50a2abe43ef0391c3f649c191ef2a7233` | 5,349 | Adaptable | Platform-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0332 | `crates/horizon-client-input/src/input_queue.rs` | `a04bd214f0fbc5d669c70dc108ad55ba1160b57f` | 5,723 | Adaptable | Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0333 | `crates/horizon-client-input/src/input_source.rs` | `a9a7b7d8c99b74025e078e37013954829bbc2869` | 677 | Adaptable | Optional-future, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0334 | `crates/horizon-client-input/src/interaction_input.rs` | `de6274d3f4386687deee68a0e116814e55065d0d` | 14,979 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0335 | `crates/horizon-client-input/src/key_names.rs` | `c6ba9d634bf247c73ba80a5e8f11b23a2c0b7599` | 9,297 | Adaptable | Platform-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0336 | `crates/horizon-client-input/src/keybinds.rs` | `d9e0553e1848ac90a2bef6044716f2a00ff5010b` | 33,891 | Rewrite required | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0337 | `crates/horizon-client-input/src/keymapping.rs` | `fd10c0a824868b7cf78625f02111cfd6c06c9fcd` | 24,122 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0338 | `crates/horizon-client-input/src/lib.rs` | `1795ad2c53ef376c1995b45ed348784636bdd563` | 625 | Adaptable | Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0339 | `crates/horizon-client-input/src/modifiers.rs` | `f5e183660f04ceabc63923e5c4ddcfa5f0daae65` | 8,020 | Adaptable | Platform-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0340 | `crates/horizon-client-input/src/mouse.rs` | `7e60b81c16afed63139f36ec416bd1a4f0791c57` | 19,239 | Adaptable | Version-specific, Platform-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0341 | `crates/horizon-client-input/src/radial.rs` | `c68fa1e383b46be293aa1619e3c09dc19b73a567` | 84,510 | Unnecessary | Optional-future, Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0342 | `crates/horizon-client-input/src/snap.rs` | `45e3683a31d908c03276949640410f6727881986` | 7,283 | Adaptable | Optional-future, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0343 | `crates/horizon-client-input/src/window.rs` | `71da85ed9dc98e6c6aff2f82283976c0509bd0ad` | 39,151 | Adaptable | Version-specific, Platform-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0344 | `crates/horizon-client-render/src/android_controls.rs` | `e98a45bc185f816bb5fd47931d8550dd8588b660` | 117,638 | Adaptable | Platform-specific, Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0345 | `crates/horizon-client-render/src/android_controls/custom.rs` | `e86488805a617125dcfc16567684c2ecedce7d68` | 25,723 | Unnecessary | Optional-future, License-review-required, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0346 | `crates/horizon-client-render/src/android_controls/editor.rs` | `28b5c4a4b7565248a3b0b0ded6c6695cd502578b` | 37,427 | Unnecessary | Optional-future, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0347 | `crates/horizon-client-render/src/android_controls/layout.rs` | `a11c2507201917d5febbe7b8deac8b1cde13df82` | 93,819 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0348 | `crates/horizon-client-render/src/android_gamepad.rs` | `8ede578e1807cdfda5ac965050572936d6f2e6c7` | 12,967 | Adaptable | Platform-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0349 | `crates/horizon-client-render/src/controller_ui.rs` | `1ee711e6acb9fa963f58d8f42cfdf7e8a6950b7a` | 45,498 | Unnecessary | Optional-future, Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0350 | `crates/horizon-client-render/src/hud.rs` | `e67abc4fdce2aba0eac9321d3bb1d2b5f37a3915` | 256,721 | Rewrite required | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0351 | `crates/horizon-client-render/src/hud_layout.rs` | `314ff99691c9571cf0c006b0523083bcfdecee58` | 30,759 | Adaptable | Version-specific, Reference, License-review-required | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0352 | `crates/horizon-client-render/src/keypad.rs` | `fe35f5f20aae885c0cc33d186f302e36ac20bf70` | 18,085 | Adaptable | Platform-specific, Optional-future, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0353 | `crates/horizon-client-render/src/pad_cursor.rs` | `25a7e2586566091a5a70ef2c11fa01902036c3be` | 1,465 | Unnecessary | Optional-future, License-review-required, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0354 | `crates/horizon-client-render/src/pad_glyph.rs` | `e79c734e7c4531c5876332884139c619c0de7fd2` | 24,746 | Adaptable | Optional-future, Version-specific, License-review-required | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0355 | `crates/horizon-client-render/src/radial_editor.rs` | `527799ab95a7d7fce9f7e31425949b580b359834` | 33,891 | Unnecessary | Optional-future, Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0356 | `crates/horizon-client-render/src/radial_overlay.rs` | `e46d16162adc8290f1b37234d9323b0ea401a1ee` | 66,893 | Unnecessary | Optional-future, Version-specific, License-review-required, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0357 | `crates/horizon-client-render/src/touch.rs` | `b38a955a6118d76ca284c411b23e4f26dd84cc79` | 23,471 | Essential | Platform-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0358 | `crates/horizon-client-render/src/widgets.rs` | `41cf22b36738bde1dff135359864222cdb87499f` | 54,150 | Adaptable | Reference, Optional-future | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0359 | `crates/horizon-client-render/src/camera.rs` | `45bac78b7738b1169dc68071bc0cd7874e9a6da3` | 49,424 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0360 | `crates/horizon-client-render/src/chunk.rs` | `ff1884628868f75e26c1be79189c70f89411b6e9` | 58,503 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0361 | `crates/horizon-client-render/src/chunk_map.rs` | `39a5c6a2804c55d9cad8ec83f6585a807c945709` | 28,871 | Adaptable | Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0362 | `crates/horizon-client-render/src/level_loading.rs` | `5f13ef068e128eb98dcc8af418494f95e18bf1c7` | 34,276 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0363 | `crates/horizon-client-render/src/light.rs` | `265bc03bb00f681e46c8633485cf3024596ecacf` | 113,598 | Rewrite required | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0364 | `crates/horizon-client-render/src/mesher.rs` | `9c87aecdaed8b44b4f7e5f913294019a64f7a120` | 119,520 | Rewrite required | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0365 | `crates/horizon-client-render/src/render_geometry.rs` | `92febc8a5669ee94473c8f30ab65fd9f0376dc88` | 3,003 | Adaptable | Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0366 | `crates/horizon-client-render/src/render_slots.rs` | `a9c24d8ca7575d5949c41cc34e21e9861f59b9fe` | 3,164 | Adaptable | Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0367 | `crates/horizon-client-render/src/render_views.rs` | `b76639c3741537e98a04b5e4bf30b0bb2ba6d4ea` | 29,739 | Unnecessary | Optional-future, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0368 | `crates/horizon-client-render/src/section_mask.rs` | `7a0e2e52894383644164a9acacdaf39ac867de08` | 4,933 | Adaptable | Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0369 | `crates/horizon-client-render/src/server_terrain.rs` | `f7e03b61580f4396472457943f32cb85adcc63a1` | 37,158 | Unnecessary | Optional-future, Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0370 | `crates/horizon-client-render/src/terrain_model.rs` | `c7c9b1b60edcb72b4a76ed8ce06447cede76d019` | 7,906 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0371 | `crates/horizon-client-render/src/terrain_model_tests.rs` | `8106b3882de30fa2981d4cf33209892b3b3b6cf7` | 5,188 | Adaptable | Test-only, Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0372 | `crates/horizon-client-render/src/world.rs` | `d0d31dfc472e945aad830c08b0a06084faadab06` | 41,640 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0373 | `crates/horizon-client-render/src/worldborder.rs` | `12991b4723a6b65529bc2aff32b56105e7861532` | 9,236 | Adaptable | Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0374 | `crates/horizon-client-render/src/gfx.rs` | `44fd07903050220730a8476fb9cefe9409e78507` | 705,292 | Rewrite required | Platform-specific, Version-specific, Reference, License-review-required | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0375 | `crates/horizon-client-render/src/gfx/arena.rs` | `9105b196835ca06478ebbf5a2bf66f4d25f78433` | 79,863 | Adaptable | Platform-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0376 | `crates/horizon-client-render/src/gfx/binding_cache.rs` | `9cf23efc17475dcd81472d7d77a02d60116b4143` | 1,207 | Adaptable | Platform-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0377 | `crates/horizon-client-render/src/gfx/boot.rs` | `e9a794bc88d9aa557bf77304baffb3f06d42c288` | 16,834 | Adaptable | Platform-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0378 | `crates/horizon-client-render/src/gfx/compositor.rs` | `e3b929d48f08001b292ab048f0e42ce1eef403ac` | 8,218 | Undetermined | Legacy decision: Primary: Defer; Platform-specific, Optional, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0379 | `crates/horizon-client-render/src/gfx/cull.rs` | `d23f756605d73dd6d53179d2e5f96f7d9a0e6b82` | 32,773 | Undetermined | Legacy decision: Primary: Defer; Platform-specific, Optional, Performance-sensitive, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0380 | `crates/horizon-client-render/src/gfx/flat.rs` | `65368c2d859bd26c1c28f21c41b178e493a4d57a` | 67,859 | Undetermined | Legacy decision: Primary: Defer; Platform-specific, Performance-sensitive, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0381 | `crates/horizon-client-render/src/gfx/frame_policy.rs` | `f519900ed17d68c88866c2d48da95f6072a4b35e` | 2,836 | Undetermined | Legacy decision: Primary: Defer; Optional, Platform-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0382 | `crates/horizon-client-render/src/gfx/frustum.rs` | `1fe649c045ef8174eed36bfafc0d4e397afa7708` | 11,475 | Adaptable | Platform-independent, Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0383 | `crates/horizon-client-render/src/gfx/in_flight.rs` | `38a560088ce5fded1b5d99b416646a70bc39f63b` | 5,504 | Adaptable | Platform-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0384 | `crates/horizon-client-render/src/gfx/output.rs` | `d66c45b731f3c79275e57aa631e389469c9f4f8c` | 32,761 | Undetermined | Legacy decision: Primary: Defer; Optional, Platform-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0385 | `crates/horizon-client-render/src/gfx/output_apply.rs` | `5b9ada05594556aad54d1214b9913e176d4e5b6f` | 38,018 | Undetermined | Legacy decision: Driver fingerprints, HDR marker and output state are Starling-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0386 | `crates/horizon-client-render/src/gfx/readback.rs` | `48b48c3e3fd794a5501e390c078e3f3f4476598d` | 19,102 | Adaptable | Platform-specific, Optional, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0387 | `crates/horizon-client-render/src/gfx/resident.rs` | `91e78f980b95824647c900f0aae8f3ce88963f03` | 40,720 | Adaptable | Platform-independent, Version-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0388 | `crates/horizon-client-render/src/gfx/reuse.rs` | `dc606d668bfd97e7e5e71dd64a51aaa981d52a1c` | 9,651 | Adaptable | Platform-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0389 | `crates/horizon-client-render/src/gfx/solid_paths.rs` | `1ab9ee737e02a10b9a05c31be4ba63a4ca94d745` | 7,871 | Undetermined | Legacy decision: Primary: Defer; Platform-specific, Performance-sensitive, Reference, License-review-required | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0390 | `crates/horizon-client-render/src/gfx/submit.rs` | `fce6c300752cbdf9bf4bf6c57e8749d82116cbcd` | 9,339 | Undetermined | Legacy decision: Android Vulkan/GLES performance must be measured independently | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0391 | `crates/horizon-client-render/src/gfx/surface_setup.rs` | `d3eed158650d1c2fe1695001f296e301c1bdb43a` | 13,181 | Rewrite required | Platform-specific, Reference | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0392 | `crates/horizon-client-render/src/gfx/terrain_model.rs` | `72695de8eda098827529535c4140f3c7982321ea` | 2,940 | Undetermined | Legacy decision: Model formats, alpha cutoff, shader constants, sprite behavior and vertex payload are version-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0393 | `crates/horizon-client-render/src/gfx/terrain_source.rs` | `d61979c588320162fdcc21bb679dddddc9882075` | 5,616 | Undetermined | Legacy decision: Terrain shader declarations/emissive registry/include are Starling 26.3-specific | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0394 | `crates/horizon-client-render/src/gfx/upload.rs` | `66a79065f8a4d6a03621daeeb98c92e62790cc2e` | 15,670 | Undetermined | Legacy decision: Texture formats, mip layout and sprite atlas must be rebuilt for Vanilla 1.20.1 | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0395 | `crates/horizon-client-render/src/gfx/view.rs` | `a62b1b9092ee13b79ef365ceca92d90254841a78` | 6,060 | Undetermined | Legacy decision: Camera FOV, pose/bobbing, projection depth convention and far distance must match 1.20.1 | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0396 | `crates/horizon-client-render/src/gfx/view_sections.rs` | `53c67deb237a40a892911e08de973d2d2b6d5a62` | 12,640 | Undetermined | Legacy decision: Hook APIs, MAX_WORLD_VIEWS, clipping and native draw ordering are Horizon-specific, not Vanilla behavior. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0397 | `crates/horizon-client-render/src/gfx/world_primitives.rs` | `cb41fd441bb8c480b17bccc7638adfb2d9f5b948` | 38,458 | Undetermined | Legacy decision: Native callbacks, stage identifiers, atlas glyphs and shader ABI are Horizon-specific. Only generic batch validation can transfer. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0398 | `crates/horizon-client-render/src/gfx/world_views.rs` | `0c04a9b033bff4943d0d126388f81922d3069901` | 22,404 | Undetermined | Legacy decision: Native world-view callbacks and composition are Horizon-specific. Reversed-Z/camera rules must independently match 1.20.1. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0399 | `crates/horizon-client-render/src/gpu_drivers.rs` | `2113887c5b3f3928fd09e9fd50ec20f73013db5c` | 22,454 | Undetermined | Legacy decision: Package schema, adrenotools hook and vendor policy are not Minecraft functionality | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0400 | `crates/horizon-client-render/src/graphics.rs` | `481f8737a989126270fd84e6816e0efe6aea62b4` | 95,785 | Undetermined | Legacy decision: Option names/defaults, presets, LOD, BlueMap, shader packs, HDR, frame generation, ray tracing and pack rules must be rebuilt for Minecraft 1.20.1. | `AUDIT_LEDGER_201_400.md` | COMPLETE_STATIC |
| 0401 | `crates/horizon-client-render/src/gfx/adreno.rs` | `f533c275fdaff59dff18506f992edeb3486f6a73` | 3,946 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0402 | `crates/horizon-client-render/src/gfx/animate.rs` | `2929a1a1e336c1afe658c5989eae8019dd33d56a` | 42,550 | Rewrite required | Reference, Version-specific, Optional-future | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0403 | `crates/horizon-client-render/src/gfx/animate.wgsl` | `8998a1aa1c69ad4ad428969f9b330ce2e9d17676` | 2,023 | Rewrite required | Reference, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0404 | `crates/horizon-client-render/src/gfx/arena/source_tests.rs` | `ca64dcf0f78bbcd7aa52542aef51f706ff088b5d` | 4,917 | Adaptable | Test-only, Reference | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0405 | `crates/horizon-client-render/src/gfx/block_entity_positions.rs` | `411fd52218597aa9291b7ebc0dfe09738b2f1fd9` | 3,324 | Adaptable | Reference, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0406 | `crates/horizon-client-render/src/gfx/block_light.rs` | `cac568d3c973725e37a65d5788d32843a3d842e8` | 8,384 | Unnecessary | Optional-future, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0407 | `crates/horizon-client-render/src/gfx/capture.rs` | `c857236bb11b4f39eafd0c433dd42dc1869c11bb` | 20,985 | Adaptable | Optional-future, Test-only, Reference | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0408 | `crates/horizon-client-render/src/gfx/census.rs` | `a83060332c4e2d452b7267fead735bab847cf47b` | 6,700 | Adaptable | Reference, Optional-future | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0409 | `crates/horizon-client-render/src/gfx/core_lines.rs` | `5ff4682f44693a6b3729e4a2b9276b0c11f6f11a` | 21,819 | Unnecessary | Optional-future, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0410 | `crates/horizon-client-render/src/gfx/core_sky.rs` | `9a02f62f06a0f8094ddc4254b17c54d4f051cfd1` | 17,869 | Unnecessary | Optional-future, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0411 | `crates/horizon-client-render/src/gfx/core_text.rs` | `010566824cce842ce9a1ae7439bf59e022771f2d` | 11,521 | Unnecessary | Optional-future, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0412 | `crates/horizon-client-render/src/gfx/core_text/tests/mod.rs` | `68923fc3b8cb1cf5afae1fb1a8e07b07529a1482` | 7,826 | Adaptable | Test-only, Reference, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0413 | `crates/horizon-client-render/src/gfx/crumbling_tests.rs` | `e31ceeb3708abba2c739d3303d75b95b567eb16c` | 7,570 | Adaptable | Test-only, Reference, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0414 | `crates/horizon-client-render/src/gfx/cull.wgsl` | `ccc6b6185c223960ab446e0e29ed47ed8f8dcda5` | 5,700 | Adaptable | Reference, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0415 | `crates/horizon-client-render/src/gfx/custom_sky.rs` | `f07f6c23ad8032211cbc17cce1ec38ac4bce882e` | 36,268 | Unnecessary | Optional-future, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0416 | `crates/horizon-client-render/src/gfx/custom_sky.wgsl` | `b6b291a13e97d35b1189d2c2c8792ac2420228f4` | 3,401 | Unnecessary | Optional-future, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0417 | `crates/horizon-client-render/src/gfx/displace.rs` | `0104100c3d2950957b86baf8125deddf0b84ecbd` | 27,931 | Unnecessary | Optional-future, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0418 | `crates/horizon-client-render/src/gfx/dx12_compiler.rs` | `65c61d1daf34b6110a202867741039e0fab98a3b` | 5,249 | Unnecessary | Reference, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0419 | `crates/horizon-client-render/src/gfx/emissive_lookup.rs` | `a6e6678c725746f9250cf6577b1879bedea49e07` | 2,118 | Adaptable | Reference, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0420 | `crates/horizon-client-render/src/gfx/end_sky.rs` | `d74e053df3cd380a2676a747e3bd4866aa225c4c` | 2,996 | Adaptable | Reference, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0421 | `crates/horizon-client-render/src/gfx/end_sky/tests.rs` | `65acbf515649d21665b6c56410c56e76d20a2271` | 13,401 | Adaptable | Test-only, Reference, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0422 | `crates/horizon-client-render/src/gfx/entity_batch.rs` | `adeced226f3def3b39055dbc3577f8353f2c983e` | 29,344 | Rewrite required | Reference, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0423 | `crates/horizon-client-render/src/gfx/entity_outline.rs` | `d7d8d805a47248e51d897aff17bde9cbd4bb7518` | 13,313 | Adaptable | Reference, Optional-future, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0424 | `crates/horizon-client-render/src/gfx/entity_outline.wgsl` | `bd723f11eed7a844cceb6a1939929b1c6f61d9ff` | 2,427 | Adaptable | Reference, Optional-future, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0425 | `crates/horizon-client-render/src/gfx/entity_pixel_test.rs` | `7edaf55aa6d9d7e213c68676f0d388fac7c63723` | 38,285 | Adaptable | Test-only, Reference, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0426 | `crates/horizon-client-render/src/gfx/entity_skin.rs` | `b3d359c5a47e8b37066b9c4910a5317bbfa06c9a` | 30,580 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0427 | `crates/horizon-client-render/src/gfx/entity_skin.wgsl` | `3fc7b99468840b0508604cb622af2e4663e4b66e` | 5,886 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0428 | `crates/horizon-client-render/src/gfx/entity_source.rs` | `72271a47ccd3c47ac0630ca52cf74cff7600a225` | 2,152 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0429 | `crates/horizon-client-render/src/gfx/external.rs` | `3f3deb67be25d792d6d341b29401f5373c141ecf` | 7,712 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0430 | `crates/horizon-client-render/src/gfx/flatten.wgsl` | `d722d7b9fc7bb4967047260b1a8d78c63003962f` | 2,605 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0431 | `crates/horizon-client-render/src/gfx/fluid.rs` | `bf93d64e6d3d2fddff33ec4114df762ae660ff2f` | 2,686 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0432 | `crates/horizon-client-render/src/gfx/frame_gen.rs` | `e205068e7a3f3985bb3dc777fc9e30110dc3dbe0` | 21,506 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0433 | `crates/horizon-client-render/src/gfx/frame_gen/interpolation.rs` | `2cf5d9de5593e8599af94542e39d0cfab6724672` | 34,360 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0434 | `crates/horizon-client-render/src/gfx/frame_gen/interpolation.wgsl` | `6aa3cc60fbd79705583663a0e8c0ff12299b4211` | 31,593 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0435 | `crates/horizon-client-render/src/gfx/frame_gen/motion.rs` | `205c5d4c3e8126e843116b7746ec11cdf1d4a108` | 12,029 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0436 | `crates/horizon-client-render/src/gfx/frame_gen/motion.wgsl` | `300ffc470021120285eed695b6dd514ac2a941dd` | 2,434 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0437 | `crates/horizon-client-render/src/gfx/frame_gen/optical_flow.rs` | `dca53ce70f4759a6bce9d463a62bdf84595be903` | 27,144 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0438 | `crates/horizon-client-render/src/gfx/frame_gen/optical_flow.wgsl` | `34ecccc8af97954b70711168efe8353dd82fc5ec` | 21,013 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0439 | `crates/horizon-client-render/src/gfx/frame_policy_tests.rs` | `c031146411916009fc61356559eac6086b6aafe9` | 5,163 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0440 | `crates/horizon-client-render/src/gfx/gpu_culling.rs` | `4572ccf3f76a933ce5b9b19c33bcb6961620f7a6` | 156,596 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0441 | `crates/horizon-client-render/src/gfx/gpu_culling.wgsl` | `6f38a3663e001b6f858e3870268b51b2975f7b77` | 20,796 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0442 | `crates/horizon-client-render/src/gfx/gpu_occlusion.wgsl` | `ea5a629653f0bf1b1b06a1b037d9fc2d57775486` | 4,009 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0443 | `crates/horizon-client-render/src/gfx/hdr.rs` | `e940fcb38d6f3b8272250314326c13f78689fd29` | 97,652 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0444 | `crates/horizon-client-render/src/gfx/hdr_dither_tests.rs` | `dbf09b699bcd6df60467dad5ed025cb691f7b753` | 13,556 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0445 | `crates/horizon-client-render/src/gfx/hdr_icc.rs` | `5b4f3f5c00d0ffc6173b4df4717b9d2bea45412b` | 8,003 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0446 | `crates/horizon-client-render/src/gfx/hdr_light_reference.txt` | `05f3525bebbb1b6943743744c3ccf4ba3b75852c` | 3,091 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0447 | `crates/horizon-client-render/src/gfx/hdr_start.rs` | `ec6aea4b2c11a3713dc51a610a2a9d840ccf773a` | 2,868 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0448 | `crates/horizon-client-render/src/gfx/hdr_stats.rs` | `61c3aee02a0453cae2b33c66f55ee3704a489bfb` | 8,090 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0449 | `crates/horizon-client-render/src/gfx/hdr_written_tests.rs` | `a17269fdffe9a050095014294a87cddaf635151d` | 48,312 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0450 | `crates/horizon-client-render/src/gfx/hud_coverage.rs` | `5c49de7ba3cf39154b064f0ecdc2e2a2460ceb5a` | 16,405 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0451 | `crates/horizon-client-render/src/gfx/inter_stage_tests.rs` | `2b49db5cf8ec4cedf1351e9343bedbf66f9ef129` | 9,347 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0452 | `crates/horizon-client-render/src/gfx/late_sky.rs` | `59fe2ec2b5b4449f3c301abc1376ed69fee10eb4` | 4,042 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0453 | `crates/horizon-client-render/src/gfx/late_sky/tests.rs` | `5c6e188694f9a43859e5dc823a79c0d1b9e59010` | 22,688 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0454 | `crates/horizon-client-render/src/gfx/lightning.rs` | `a5adab0464df24333d5cac749d78634c66e987f0` | 8,054 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0455 | `crates/horizon-client-render/src/gfx/lightning/tests/mod.rs` | `3b19283cad7e4cee99da6f1b48f87eeb4bfb6084` | 29,744 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0456 | `crates/horizon-client-render/src/gfx/linear_blend.rs` | `74af7b6645db908b1a4fd4c4806069a7cb3bc907` | 2,228 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0457 | `crates/horizon-client-render/src/gfx/linear_blend_tests.rs` | `ebf3e6fd86e858a2c1899b993860091756fab8ce` | 16,270 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0458 | `crates/horizon-client-render/src/gfx/lod.rs` | `3e40988a621fadc5c3c164bd0f02677f6c82905f` | 23,966 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0459 | `crates/horizon-client-render/src/gfx/mod_pipelines.rs` | `a9d99877ef5e597f7bd8ec23d298841fcd36cec4` | 33,134 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0460 | `crates/horizon-client-render/src/gfx/native_material.rs` | `0d08a4f04e865a1f0960bd47c817e054f9e84b01` | 42,319 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0461 | `crates/horizon-client-render/src/gfx/native_pack.rs` | `8bb024e306628595efc6c48ef9f446b4c801e1e9` | 17,628 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0462 | `crates/horizon-client-render/src/gfx/native_post.rs` | `53a3d8f177d4f8bc2813abb6fb3fd38de1a04283` | 118,441 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0463 | `crates/horizon-client-render/src/gfx/native_shadow.rs` | `aa86ad373b2a3be9f9d7b38a25fc104f3e5e5edb` | 35,564 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0464 | `crates/horizon-client-render/src/gfx/native_sky.rs` | `6c47f13df8a5a96fc437310a74d8c5b05b7fc591` | 16,024 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0465 | `crates/horizon-client-render/src/gfx/occlusion.rs` | `c49e61fb4a7f660fe270437ca00d63c91590d026` | 73,088 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0466 | `crates/horizon-client-render/src/gfx/off_page.rs` | `e7dd3bac7368dc40bc3e9851fa7b49b4b10ee8b0` | 2,403 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0467 | `crates/horizon-client-render/src/gfx/oit.rs` | `8b5ef3249fcb18aceaa541e87af71835f4011214` | 39,783 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0468 | `crates/horizon-client-render/src/gfx/oit_features.rs` | `5dca66b19616b4c6dd6587ce31a9ab630079202a` | 10,560 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0469 | `crates/horizon-client-render/src/gfx/pack_atlas.rs` | `24e7525d9e99eb21a497287eb46f3f677e1df815` | 54,914 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0470 | `crates/horizon-client-render/src/gfx/pack_atlas/fade_test.rs` | `db907ec7a86241eac4b40c65bdb2e0b88b8a87ce` | 21,650 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0471 | `crates/horizon-client-render/src/gfx/pack_atlas/midpoint_test.rs` | `3ef22af2057e67bb584fb1beea06d61fb3025de3` | 24,668 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0472 | `crates/horizon-client-render/src/gfx/pack_atlas/source_ownership_test.rs` | `e74fe9b458deb41c17c6d41a42dfe1690c2f249f` | 16,765 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0473 | `crates/horizon-client-render/src/gfx/pack_atlas/stitch.rs` | `333b0a7238d2fa9601d14639c94d660e1ae9d240` | 6,095 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0474 | `crates/horizon-client-render/src/gfx/pack_center_depth.rs` | `b498b273ba083a98cf9e26d952eb0bab62b4ad94` | 19,362 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0475 | `crates/horizon-client-render/src/gfx/pack_draw.rs` | `583dc6a711e00ee6588b04506a9b38f430fba69f` | 3,967 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0476 | `crates/horizon-client-render/src/gfx/pack_entities.rs` | `40facb393acc23f77496efe91cb45f788226f1a1` | 72,393 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0477 | `crates/horizon-client-render/src/gfx/pack_entities/material_route_tests.rs` | `b802d3c741628207b25a47b95529ec3a87f68733` | 1,712 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0478 | `crates/horizon-client-render/src/gfx/pack_hand.rs` | `5449c2a7d7195fe630cac76d5cfad5e340bacfc7` | 14,068 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0479 | `crates/horizon-client-render/src/gfx/pack_images.rs` | `40754638456ad07d6000eb3b7767b1391ff33891` | 24,199 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0480 | `crates/horizon-client-render/src/gfx/pack_lines.rs` | `be1d0e0bac31c7df25482484687149a071a78e13` | 3,480 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0481 | `crates/horizon-client-render/src/gfx/pack_material_tests.rs` | `2082fc5146e1885316c45b8006225b2bff163ace` | 11,371 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0482 | `crates/horizon-client-render/src/gfx/pack_paged_maps_tests.rs` | `62420d549f19679bf1f39e432879924bf6044fec` | 7,909 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0483 | `crates/horizon-client-render/src/gfx/pack_post.rs` | `b6b455949e7f3f65f75fe1c3a6212d2ac209caeb` | 270,907 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0484 | `crates/horizon-client-render/src/gfx/pack_post.wgsl` | `0f7d4221a7c7b38702417392bdbbeb8a421d9c36` | 3,748 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0485 | `crates/horizon-client-render/src/gfx/pack_post/atlas_mip_tests.rs` | `53dccfdab67306b713cc9ddbf0ba1b52ffb59de9` | 4,103 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0486 | `crates/horizon-client-render/src/gfx/pack_post/atlas_name_post_tests.rs` | `d9293142548e139d653a417550d04cabc55fee21` | 3,513 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0487 | `crates/horizon-client-render/src/gfx/pack_post/celestial_blend_tests.rs` | `8ca74884eaf46f89b3d0806b01b125ceca539da6` | 3,555 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0488 | `crates/horizon-client-render/src/gfx/pack_post/clear_budget_tests.rs` | `1256ff0a2c8fa702057d46d123e6fa6da865d2a8` | 5,049 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0489 | `crates/horizon-client-render/src/gfx/pack_post/clear_false_tests.rs` | `7aadbe62008fa49c95cd812e60c792e4c4cddc99` | 4,824 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0490 | `crates/horizon-client-render/src/gfx/pack_post/colortex_mip_blend_tests.rs` | `6a26f9f069938b8ca3f3c572ed5f29c2653a6b05` | 2,668 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0491 | `crates/horizon-client-render/src/gfx/pack_post/const_offset_tests.rs` | `ae84e75fa657c25690df44074caf7cc24bbdd3d9` | 2,904 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0492 | `crates/horizon-client-render/src/gfx/pack_post/custom_type_tests.rs` | `553f7969535fba3b4a84e7b5b1c13bfdcd006915` | 3,416 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0493 | `crates/horizon-client-render/src/gfx/pack_post/depth_copy_tests.rs` | `aa8f3cfdafa9ffa809961cbb67543a9d624bfbff` | 11,932 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0494 | `crates/horizon-client-render/src/gfx/pack_post/depth_test.rs` | `57ba10f2eb8a798a80df31ec285c955e000f9fb5` | 32,833 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0495 | `crates/horizon-client-render/src/gfx/pack_post/destination_tests.rs` | `5252ea3588862f4e2461190efb8e05c12c5fdc7f` | 20,473 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0496 | `crates/horizon-client-render/src/gfx/pack_post/end_fan_tests.rs` | `4a95b67eb40bb8117809b958a8e2203bd33f1421` | 6,575 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0497 | `crates/horizon-client-render/src/gfx/pack_post/float_into_integer_tests.rs` | `6ef19a909c91ef29e464944d7aa9af7c1d4c0661` | 2,728 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0498 | `crates/horizon-client-render/src/gfx/pack_post/forced_flip_tests.rs` | `f07e4647266800e8e9023221725a8f012a35cf3b` | 3,147 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0499 | `crates/horizon-client-render/src/gfx/pack_post/full_outputs_tests.rs` | `e3f4e72732a2a36dc159628b969891cd4d51bb56` | 4,290 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0500 | `crates/horizon-client-render/src/gfx/pack_post/higher_shadowcolor_tests.rs` | `16da0bf79099e40f357d12b545c68a1218945cb1` | 3,451 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0501 | `crates/horizon-client-render/src/android_runtime/tests/mod.rs` | `a4eef3977de5a0edfe5c86e5655000957d35d95f` | 5,300 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0502 | `crates/horizon-client-render/src/api_context.rs` | `561e7ecc213fbc437ef9014003bddf2ec0524229` | 6,418 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0503 | `crates/horizon-client-render/src/api_context/recipe_properties_tests.rs` | `b3108231821f5268eb323f9c5ce4338884b91aec` | 1,248 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0504 | `crates/horizon-client-render/src/assets.rs` | `946d081b03fe9e180e7e870c2143478e8d5c8b10` | 28,406 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0505 | `crates/horizon-client-render/src/assets_registry_tests.rs` | `80b9519cab457d17a05249c71e29230e20a0d59c` | 2,970 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0506 | `crates/horizon-client-render/src/atlas_sources.rs` | `e69a840e136151d084f5954a91eed526defdf793` | 27,691 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0507 | `crates/horizon-client-render/src/audio.rs` | `c1bea4717335c852a3008289534ae4ea91420126` | 138,300 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0508 | `crates/horizon-client-render/src/auth.rs` | `6dcab552e2f7a368026f041d6e10f3fb674a60ab` | 39,783 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0509 | `crates/horizon-client-render/src/autotune.rs` | `c87da975cc24278937df73792e008c762c496ff8` | 11,620 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0510 | `crates/horizon-client-render/src/ban_notice.rs` | `f915bb4bdb4ad706d3af39e1e8c80655ed84ee7e` | 15,603 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0511 | `crates/horizon-client-render/src/bidi.rs` | `42f7d2154c94c10fe025851e430dcec685c57144` | 12,738 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0512 | `crates/horizon-client-render/src/bidi/sequence.rs` | `74112027e3ec8b3efc363ab691149f6d1967d973` | 1,594 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0513 | `crates/horizon-client-render/src/bidi/sequence_tests.rs` | `2eb5aeaa148344f0ab5c4d4b4e3da383ca1d5481` | 2,075 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0514 | `crates/horizon-client-render/src/biome.rs` | `8889d6f5b16c37525727ce85061420010303a871` | 50,218 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0515 | `crates/horizon-client-render/src/block_edit.rs` | `57382c21a70209f1703c5c4466041c157a6a62bc` | 11,617 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0516 | `crates/horizon-client-render/src/block_entities.rs` | `be9fe5481a46bb614c517cd3e162fd346acf2f02` | 54,142 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0517 | `crates/horizon-client-render/src/block_entities/attachment_tests.rs` | `084af68bcd570801c61a61533e38c1d328c70007` | 8,492 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0518 | `crates/horizon-client-render/src/block_entities/carry.rs` | `9ef054373bb3cc9a70c7a1f8393a62df4f5b6182` | 5,963 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0519 | `crates/horizon-client-render/src/block_entities/lease_tests.rs` | `085aa49c53a0e51144c1bc8a471917bac45c9cdf` | 5,296 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0520 | `crates/horizon-client-render/src/block_entities/on_load_tests.rs` | `ed2a114fb139087f23f231d821850af661715b83` | 2,352 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0521 | `crates/horizon-client-render/src/block_entity_anim.rs` | `2a4c0513697c32dab816ad92db2d56a27db9a517` | 36,288 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0522 | `crates/horizon-client-render/src/block_entity_cem.rs` | `4a87143d10548cdd4ae69341f801260630737bc4` | 26,547 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0523 | `crates/horizon-client-render/src/block_entity_render.rs` | `d7fde20aa6a29132ad4c240c76bc9533d6e5b586` | 186,713 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0524 | `crates/horizon-client-render/src/block_entity_render_tests.rs` | `eeb319b97a912e1afeb74b55fc8d2dcdf3eda0ec` | 52,959 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0525 | `crates/horizon-client-render/src/block_sprites.rs` | `90563d83fca1ae77227a7e812bb1beae4b4fc445` | 18,026 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0526 | `crates/horizon-client-render/src/block_states.rs` | `fa3212e8350d6a05943e8349e82f899dd25cdfe9` | 9,946 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0527 | `crates/horizon-client-render/src/bluemap.rs` | `b1afc89211f67e214f2cd2884a56a73a593e4029` | 81,429 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0528 | `crates/horizon-client-render/src/bluemap_detect.rs` | `fc0390b8f7b0068db3531174e3f967733dfe6eb5` | 15,990 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0529 | `crates/horizon-client-render/src/border.wgsl` | `d9d767a1d40002e28054a5da31b4f48da4af3792` | 1,217 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0530 | `crates/horizon-client-render/src/border_render.rs` | `ff3e7c8b3b611ac76c21bfc26a52de2d8ead2794` | 9,875 | Rewrite required | Core, Version-specific, Floating-point parity-sensitive | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0531 | `crates/horizon-client-render/src/breaking.rs` | `ba056ab17b993e350069807105b3c5a39bed2084` | 7,360 | Rewrite required | Core, Version-specific, Geometry-parity-sensitive | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0532 | `crates/horizon-client-render/src/brewing.rs` | `3feaf1c4ceb61b81ba50e1c8d061d1bb09c8bd22` | 40,672 | Rewrite required | Core, Data-version-specific, Simulation-sensitive | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0533 | `crates/horizon-client-render/src/carrier_fences.rs` | `1150992c354a4d059689a005d5768be712f7598d` | 3,040 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0534 | `crates/horizon-client-render/src/chat.rs` | `a5644f897e01d2f1d900bbb94ae6bc282a21071b` | 90,227 | Rewrite required | Core, Protocol-sensitive, Unicode-sensitive | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0535 | `crates/horizon-client-render/src/chat_tests.rs` | `de5a9a455910d72c7be456dff13d37fbd85b1df4` | 53,041 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0536 | `crates/horizon-client-render/src/chunk/block_entity.rs` | `0d534bf4fb14b7f2620c0dc86b8e6e3585b14ee3` | 21,863 | Rewrite required | Core, Data-version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0537 | `crates/horizon-client-render/src/chunk/block_entity/mod_models.rs` | `104e3e666703197f93b6f8785d697ccc973e913d` | 10,252 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0538 | `crates/horizon-client-render/src/cit.rs` | `e208e8c8ff0f044b834e0b84a8521208417bf5ad` | 31,970 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0539 | `crates/horizon-client-render/src/cit_armor.rs` | `4fd382248f00f162b0ffececb35cc247e097ffdd` | 12,334 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0540 | `crates/horizon-client-render/src/cit_assets.rs` | `557d6666c8828612e351a38fa7cdfd5c73915850` | 13,538 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0541 | `crates/horizon-client-render/src/cit_glint.rs` | `2b88f647618d483e7ab301da81a409d0faef3956` | 16,139 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0542 | `crates/horizon-client-render/src/client_resources.rs` | `0c55e475b81fca89b18bfac98f76c5b096cc93de` | 5,534 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0543 | `crates/horizon-client-render/src/clouds.rs` | `af76ba8c6741e19816bf3718d188ceebc9482c27` | 21,158 | Rewrite required | Core, Version-specific, Performance-sensitive | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0544 | `crates/horizon-client-render/src/collisions.rs` | `99416c267577ddb9385c46d7912e1aa637cbcfc5` | 48,411 | Rewrite required | Core, Simulation-critical, Version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0545 | `crates/horizon-client-render/src/command_block.rs` | `381bbdb55355feec2eb836405da8dd6f4ce1ce5c` | 9,662 | Rewrite required | Core, Protocol-sensitive | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0546 | `crates/horizon-client-render/src/connected.rs` | `34603fa69d289687313d84a6dc483b4419fdb084` | 54,267 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0547 | `crates/horizon-client-render/src/containers.rs` | `382a2754c4c97690b96b696148eb28c2a33f2f7e` | 46,050 | Rewrite required | Core, Data-version-specific | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0548 | `crates/horizon-client-render/src/core_shader.rs` | `31d6b9d5850881484dafcdca11e1187bae0447a2` | 44,061 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0549 | `crates/horizon-client-render/src/core_shader/glsl_fixups.rs` | `5cedb1cf19ea4dab83e7b8d5ce9491a3efb7ac07` | 27,882 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0550 | `crates/horizon-client-render/src/core_shader/glsl_fixups/tests/mod.rs` | `3f701307844c778c3e3e97aec1af3d289c35824c` | 15,899 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0551 | `crates/horizon-client-render/src/crash.rs` | `a157fdb2892e65ccec466341311442ed65d718d4` | 53,469 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0552 | `crates/horizon-client-render/src/custom_sky.rs` | `382cf4bcecb0c098310cd75a2d2f99b05e45c9bf` | 3,318 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0553 | `crates/horizon-client-render/src/datapack.rs` | `a483ca64f13cc0f32bee635ccb0e03196e37e333` | 89,498 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0554 | `crates/horizon-client-render/src/datapack/slot_sources.rs` | `f906f6ee914b81b45ed122fa0d785edd1175439d` | 6,833 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0555 | `crates/horizon-client-render/src/dimension_transition.rs` | `60b7e0cae3826e8c54322f6044c3b4418b081257` | 10,740 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0556 | `crates/horizon-client-render/src/dynamic_light.rs` | `840c029a74a7bb33cc9813b7fc8c08164aac4cf7` | 11,830 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0557 | `crates/horizon-client-render/src/dynamic_resolution.rs` | `feaf80277340dc48e8ec72721e98a3897f083dc1` | 8,806 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0558 | `crates/horizon-client-render/src/effects.rs` | `d85c8a77d963dafb920acd0c317269a65ac07eb8` | 37,441 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0559 | `crates/horizon-client-render/src/elyby.rs` | `febf2f5fb7a6b1d1a7a838493cd1d4038917913e` | 11,334 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0560 | `crates/horizon-client-render/src/entity.wgsl` | `1f235cc5db6361577548e551d29d4a455e1aea9a` | 34,281 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0561 | `crates/horizon-client-render/src/environment.rs` | `69e5a99fcdf017abe6dab30da10d5729e3fec6ee` | 65,242 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0562 | `crates/horizon-client-render/src/environment/noise.rs` | `53204329d25b1f6501ec1ce38abda0944f1a6784` | 4,979 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0563 | `crates/horizon-client-render/src/extras.rs` | `e13406744826738d512cc590fecc244031709643` | 44,970 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0564 | `crates/horizon-client-render/src/extras_ui.rs` | `aac583cac88b64d887f61c2e7537425fa69444f2` | 21,279 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0565 | `crates/horizon-client-render/src/fast_hash.rs` | `a9062a352dbfb76d84f9ccb25936e4fa22002bf0` | 190 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0566 | `crates/horizon-client-render/src/fluid_models.rs` | `ac572e79a2c6139539a94ff07ae85ed687d67e1f` | 20,695 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0567 | `crates/horizon-client-render/src/fluid_render.rs` | `f4881cf571ea0694c6940560a02e2b012df1e5b9` | 8,108 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0568 | `crates/horizon-client-render/src/fog.rs` | `4aed707a9c51d5d0b8e4f5f444056c15af6c10df` | 34,530 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0569 | `crates/horizon-client-render/src/font.rs` | `87d94dee29732468c857013357e9beccb7c8bf65` | 77,805 | Rewrite required | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0570 | `crates/horizon-client-render/src/fusion.rs` | `7ad30dfb22387ec9539e7911a9e2fb43e10fc300` | 25,542 | Unnecessary | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0571 | `crates/horizon-client-render/src/gfx/pack_post/history_reset_tests.rs` | `e93f42995d0ca6509266f432bd8eaf74997180a3` | 4,662 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0572 | `crates/horizon-client-render/src/gfx/pack_post/image_formats.rs` | `863bb824f795d758fa7460655b2df0d9cf796b58` | 3,445 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0573 | `crates/horizon-client-render/src/gfx/pack_post/integer_colortex0_tests.rs` | `e1fb4007d460087d9813d5d549d507c10a300ea6` | 4,052 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0574 | `crates/horizon-client-render/src/gfx/pack_post/material_route_tests.rs` | `972d679dea2219029e42e6aac01c3b68205ca5c8` | 5,666 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0575 | `crates/horizon-client-render/src/gfx/pack_post/mipmap_box_tests.rs` | `edf7ef1e74c8cebee9cd14ead9393b43adbe76de` | 3,064 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0576 | `crates/horizon-client-render/src/gfx/pack_post/mixed_size_tests.rs` | `6cb5e53ddfacfab9ffc71a502a1662e596d951fa` | 3,843 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0577 | `crates/horizon-client-render/src/gfx/pack_post/noise_resolution_tests.rs` | `c3e7c7b19b3c9d1b43f4c38cf888a4960108e9ea` | 2,322 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0578 | `crates/horizon-client-render/src/gfx/pack_post/packed.rs` | `417a4c1d5caccaf2537e56dda2ca1fdc0ac17816` | 13,076 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0579 | `crates/horizon-client-render/src/gfx/pack_post/packed_tests.rs` | `452e64ea1aa3d1e38279e5b5b4b0c9271c531e8f` | 4,485 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0580 | `crates/horizon-client-render/src/gfx/pack_post/r11f_image_tests.rs` | `b358bcfc520ce6773306dbb534c20a038c304ce7` | 2,376 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0581 | `crates/horizon-client-render/src/gfx/pack_post/rgb_alpha_tests.rs` | `eeaeb172432b41c4626f088d076d0a6af24bad12` | 4,589 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0582 | `crates/horizon-client-render/src/gfx/pack_post/runtime_length_tests.rs` | `aa049488627de3c7d41dc9dc5db9112d0fa07536` | 1,908 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0583 | `crates/horizon-client-render/src/gfx/pack_post/shadow_faces_tests.rs` | `12f86447a6355b999132169535f7fbc331b293bc` | 5,004 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0584 | `crates/horizon-client-render/src/gfx/pack_post/single_side_tests.rs` | `a4d96f401f129aa80b52a6ebb7b7a1fd5df0e703` | 4,057 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0585 | `crates/horizon-client-render/src/gfx/pack_post/sky_depth_tests.rs` | `9a663d34e98f910e71fd72298b52c0fcece399af` | 7,891 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0586 | `crates/horizon-client-render/src/gfx/pack_post/sky_disc_blend_tests.rs` | `12e62f40911de318cdd5052292818f0f96325194` | 3,910 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0587 | `crates/horizon-client-render/src/gfx/pack_post/snorm_tests.rs` | `3432c5a1b9db650bf18bd2eb4779df0cbf896cf7` | 4,922 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0588 | `crates/horizon-client-render/src/gfx/pack_post/terrain_parts_tests.rs` | `bb7c8a13c5a6a652af5779af710965536a97a56e` | 16,204 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0589 | `crates/horizon-client-render/src/gfx/pack_post/translucent_color_tests.rs` | `7442b527d543627445693092882ee5f71465f490` | 6,909 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0590 | `crates/horizon-client-render/src/gfx/pack_post/trinary_tests.rs` | `17daf8cd1a215faf2ce1f5a906ac2cca3440f3ef` | 3,493 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0591 | `crates/horizon-client-render/src/gfx/pack_post/undrawn_terrain_tests.rs` | `2be178922241c8994d7e93962d64e3d25af68888` | 2,072 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0592 | `crates/horizon-client-render/src/gfx/pack_post/unknown_sampler_terrain_tests.rs` | `63c4271b5c91f520adb2e6570173750261f5484f` | 5,210 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0593 | `crates/horizon-client-render/src/gfx/pack_post/weather_depth_tests.rs` | `dc83349922481b7218c54e8e5bce4b61b3dbd8c9` | 10,870 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0594 | `crates/horizon-client-render/src/gfx/pack_post/work_group_fold_tests.rs` | `b3ce0c42c1fc76200e7e2a3f657b7fbfe0122256` | 2,574 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0595 | `crates/horizon-client-render/src/gfx/pack_post/world_target_tests.rs` | `4d795712b66c858d2c30974c5db6e6c38f9c1170` | 14,602 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0596 | `crates/horizon-client-render/src/gfx/pack_post/wrong_type_uniform_tests.rs` | `d2304fc07503cb24ac25c3a6d0d3a89474efb816` | 2,570 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0597 | `crates/horizon-client-render/src/gfx/pack_shadow.rs` | `ea9db58ee7a93a8e61453358f365dc2d73b7f5aa` | 10,856 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0598 | `crates/horizon-client-render/src/gfx/pack_sky.rs` | `b63bb803c96479a6eac04a5479955398c3f4093d` | 15,955 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0599 | `crates/horizon-client-render/src/gfx/pack_textures.rs` | `115c79c708ea4ca23fc0846c52cd9bb4f5c97df1` | 15,000 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
| 0600 | `crates/horizon-client-render/src/gfx/pack_timing.rs` | `6454bd24ab30c3d6d7a7a3476fb89cb97cfa4526` | 72,375 | Adaptable | — | `AUDIT_LEDGER_401_600.md` | COMPLETE_STATIC |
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
| 0951 | `crates/horizon-world/src/level/signal_access.rs` | `85816d88b87acd0a903474414aa6e12aae3fc391` | 3,633 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0952 | `crates/horizon-world/src/level/signals.rs` | `95b7130d7532ae06d41b0aa2330a06b116625fd1` | 1,610 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0953 | `crates/horizon-world/src/level/speleothem.rs` | `b736484454544247002b48309a42d7eaf5de1650` | 14,694 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0954 | `crates/horizon-world/src/level/survive.rs` | `3e7b6c7dec919e82b7f7856d9dc0d25c5cb566c8` | 28,043 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0955 | `crates/horizon-world/src/level/survive_tests.rs` | `1a739cef244995418502ca76b79ca76f46ac3848` | 6,486 | Unnecessary | Test-only, Fixture-only, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0956 | `crates/horizon-world/src/level/tests.rs` | `2d07b5b9cf03f15c07f2e76f59ccd0e48eb79244` | 161,883 | Unnecessary | Test-only, Fixture-only, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0957 | `crates/horizon-world/src/level/tests/barrel.rs` | `621198768d771a505d06e3e5fd6a7a825222c7ca` | 1,549 | Unnecessary | Test-only, Fixture-only | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0958 | `crates/horizon-world/src/level/tests/connections.rs` | `07efb06c70b3dcfae9cc82c2324a279976be8cd6` | 4,658 | Unnecessary | Test-only, Fixture-only, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0959 | `crates/horizon-world/src/level/tests/fluid_tick.rs` | `58ddc54d061a4d40e6dfb3ae3e4962f636c43367` | 1,812 | Unnecessary | Test-only, Fixture-only | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0960 | `crates/horizon-world/src/level/tests/interact.rs` | `737124f19224c515d18d431959230c51b2be06cd` | 1,728 | Unnecessary | Test-only, Fixture-only | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0961 | `crates/horizon-world/src/level/tests/pistons.rs` | `a0443291434bdf4bcf10d9ffcd76f4699fa98a39` | 19,042 | Unnecessary | Test-only, Fixture-only, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0962 | `crates/horizon-world/src/level/tests/redstone.rs` | `ea57f964725f0e2ae74d834fd206e5614f917d69` | 60,749 | Unnecessary | Test-only, Fixture-only, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0963 | `crates/horizon-world/src/level/tests/removal.rs` | `9f01de70b2def00894fecadf1bd16962379994d1` | 2,298 | Unnecessary | Test-only, Fixture-only | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0964 | `crates/horizon-world/src/level/tests/respawn_anchor.rs` | `283c79f7dd7ba95e6d65428e1b9d5f1632de0541` | 3,300 | Unnecessary | Test-only, Fixture-only | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0965 | `crates/horizon-world/src/level/tests/state_change.rs` | `776be293c090ef7d6f65bd80f5000437282f0a29` | 8,222 | Unnecessary | Test-only, Fixture-only | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0966 | `crates/horizon-world/src/level/tests/sticky.rs` | `086b66875f5ba405caaaf98bbebedba8e72ecabf` | 15,268 | Unnecessary | Test-only, Fixture-only, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0967 | `crates/horizon-world/src/level/ticks.rs` | `2e98c70a4b4e25f4b1e0af7c180df8bb31b8f123` | 16,212 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0968 | `crates/horizon-world/src/level/timeline.rs` | `a0e11769840219abcdfe86079af5815a8983f25a` | 9,413 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0969 | `crates/horizon-world/src/liquid_collision.rs` | `89bc88f624f449e033a1e837798ef22381d3a9d8` | 2,214 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0970 | `crates/horizon-world/src/live_attribute_updates.rs` | `632a414385532fe13226da13d3ad77c62fba6353` | 3,544 | Unnecessary | Reference, Version-specific, Optional-future, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0971 | `crates/horizon-world/src/living_air.rs` | `83e3f1a6541ed9c826ae31f29c32b30919e6f879` | 6,767 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0972 | `crates/horizon-world/src/living_damage.rs` | `6e66959d7b318cea48d087ad278e41271e81111b` | 29,450 | Rewrite required | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0973 | `crates/horizon-world/src/living_fall.rs` | `df44dd9e5edcd431cca4e35358b2e4da101b3cc0` | 8,040 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0974 | `crates/horizon-world/src/living_fluid.rs` | `efde153eba5737da3059920e2948c9718262e63f` | 5,314 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0975 | `crates/horizon-world/src/living_health.rs` | `5b071e93f931f43df4a6217f583cc063eee64063` | 3,646 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0976 | `crates/horizon-world/src/living_hurt.rs` | `8c95e6c3a95557e2467a954d164bc407bd220ec4` | 12,536 | Rewrite required | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0977 | `crates/horizon-world/src/living_landing.rs` | `cb28df84ca899cb4d5ebddcf6d0114d62aea97a0` | 2,901 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0978 | `crates/horizon-world/src/living_motion.rs` | `0708f099bab3839c7f140b2b4099c3773d70d799` | 8,355 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0979 | `crates/horizon-world/src/living_use_flags.rs` | `ae1ecb31ed5a10661beea44be4c3300fe6e00652` | 869 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0980 | `crates/horizon-world/src/loot.rs` | `9f9574e9789acd342750e36e7f302ba339357129` | 158,681 | Rewrite required | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0981 | `crates/horizon-world/src/loot/fill.rs` | `f94541dc64be1a698555035816f14dabbbee690f` | 3,348 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0982 | `crates/horizon-world/src/loot/holder_sets.rs` | `e3cedba4cc05ffb5bf7342a27effa5676a5e3067` | 15,671 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0983 | `crates/horizon-world/src/loot/load_resources.rs` | `592bb1d50226dac4f15981a35e1bce81aa93ebe0` | 1,997 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0984 | `crates/horizon-world/src/loot/query.rs` | `8adb2bf628b1cd330e750fb9e9e7e992f3b36eb1` | 3,488 | Unnecessary | Reference, Version-specific, Optional-future | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0985 | `crates/horizon-world/src/loot/tags.rs` | `5f867ca66217bb46cd984a5cc5423d81c354db89` | 5,801 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0986 | `crates/horizon-world/src/loot_conditions.rs` | `ca44e1c4a4eb62129a409ab30d8d35233c7ff515` | 579 | Unnecessary | Reference, Version-specific, Optional-future | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0987 | `crates/horizon-world/src/loot_fill_tests.rs` | `177c1c8a6043f7efff2b2fa8838061b5992f22fd` | 6,854 | Unnecessary | Test-only, Fixture-only | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0988 | `crates/horizon-world/src/loot_query.rs` | `254d6a1d10007c432dbe97a166f599338a8171e4` | 3,004 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0989 | `crates/horizon-world/src/loot_query_tests.rs` | `a8aa879a6cdf128ac5d726157c1495352cc63565` | 7,606 | Unnecessary | Test-only, Fixture-only, Version-specific | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0990 | `crates/horizon-world/src/move_gate.rs` | `0b710a4d0e7c5dc5ed7c12c8eb3847710d018bae` | 3,790 | Unnecessary | Reference, Version-specific, Optional-future | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0991 | `crates/horizon-world/src/movement_emission.rs` | `f762ced22f08f7e9cc801e16ad71758ae93e5d72` | 5,607 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0992 | `crates/horizon-world/src/movement_properties.rs` | `b4dcfb8e2eb38fb411db68b5ebb200dc96588cca` | 8,260 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0993 | `crates/horizon-world/src/movement_restitution.rs` | `7006d05ccd929866ff4b2f0adb107e12e29fd432` | 3,820 | Unnecessary | Reference, Version-specific, Optional-future | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0994 | `crates/horizon-world/src/movement_statistics.rs` | `39385cc18631514bdc8e8a925b34cbea34470c22` | 4,514 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0995 | `crates/horizon-world/src/movement_support.rs` | `d42f5d00896ecfe1150a70a08ef0b95cce41e9ef` | 3,597 | Adaptable | Reference, Version-specific, License-review-required | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0996 | `crates/horizon-world/src/native_load_context.rs` | `88e15465730c1059a1a3b1b56193d0d628513a9e` | 28,221 | Unnecessary | Reference, Version-specific, Optional-future | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0997 | `crates/horizon-world/src/native_load_context/recipe_properties.rs` | `c80e4574564944fe681b7ce8519abeed91448f5c` | 1,915 | Unnecessary | Reference, Version-specific, Optional-future | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0998 | `crates/horizon-world/src/native_load_hook_fixtures.rs` | `4522ef0b3ffcb124d4fc5239bcfe2b40f8fbf3d9` | 2,847 | Unnecessary | Test-only, Fixture-only | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 0999 | `crates/horizon-world/src/native_load_hooks.rs` | `17645ab7099c358163b41a7fa824c015d679f1e6` | 2,538 | Unnecessary | Reference, Version-specific, Optional-future | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |
| 1000 | `crates/horizon-world/src/native_worldgen_hooks.rs` | `d36f919a2c83e8e86d2a2003b9cf2a96ba83e37d` | 6,669 | Unnecessary | Reference, Version-specific, Optional-future | `AUDIT_LEDGER_801_1000.md` | COMPLETE_STATIC |

## Ordering and selection

All authorization and frozen source-selection data now live in one file: `STARLING_REVIEW_MASTER_REGISTER.md`. It contains the authorization histories, tranche-specific selection rationale/group rules, and one merged TSV manifest with IDs 0001–1000. No per-grant Markdown Register or TSV files are active.

Current verified state: IDs 0001–1000 are 1,000 contiguous unique reviewed source paths, each with 15 populated, ordered Ledger fields. All 40 completed checkpoint gates are recorded in `AUDIT_QA_LOG.md`. The Ordinary 50-file grant 0951–1000 is closed, with checkpoints 0951–0975 and 0976–1000 both PASS. A prior Index audit found only 350 rows despite the old 950-row claim; this table has been reconstructed from the five cumulative Ledgers and cross-checked against the frozen Master Register. The 52 `Undetermined` rows comprise 46 legacy noncanonical decision phrases and 6 explicit `Undetermined` decisions. The 46 legacy phrases are preserved in Qualifiers; no primary decision was invented.

The former six Markdown Register files and six TSV manifests are superseded by the master file. A temporary `backup/pre-master-register-20261201` ref was created during consolidation, then deleted by the user; the current GitHub lookup for `heads/backup/` returns no refs. No backup ref currently exists. Earlier event sections below may mention the former backup name because it existed at that historical point; the event log is intentionally preserved.

Selection metadata does not prove a source was reviewed. A source is complete only when its matching 15-field Ledger record and QA evidence are present. IDs 0001–1000 are `COMPLETE_STATIC`; all ten source-review authorizations are closed. No source-review authorization is currently active, and IDs after 1000 remain outside scope until a new explicit grant.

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
