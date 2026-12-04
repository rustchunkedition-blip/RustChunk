# Starling — Master Review Authorization & Selection Register

**Created:** 2026-12-01  
**Status:** Canonical single register for user authorizations, frozen selection rationales, and all selected source rows.

## Purpose and authority

This is the only active Register/selection manifest for Starling source review. It replaces the former per-grant Markdown Register and TSV pairs. Every authorization and every frozen selected source row from ID 0001 onward belongs in this file. Do not create a separate Register or TSV file for each later 50-, 100-, or 200-file grant.

This file records what the user authorized and which exact source blobs were selected. It does **not** substitute for source review evidence or review findings:
- `AUDIT_INDEX.md`: project review index, decisions, findings, and checkpoint status.
- `AUDIT_LEDGER_1_200.md`, `AUDIT_LEDGER_201_400.md`, `AUDIT_LEDGER_401_600.md`, `AUDIT_LEDGER_601_800.md`, `AUDIT_LEDGER_801_1000.md`: detailed 15-field source-review evidence, one file per 200-ID window.
- `AUDIT_QA_LOG.md`: append-only checkpoint and independent read-back QA history.
- `AUDIT_PROTOCOL.md`: operating rules and review method.

## Immutable source and repository identity

| Field | Value |
|---|---|
| RustChunk repository | `rustchunkedition-blip/RustChunk` |
| Working branch | `audit/initial-review` |
| Main branch | Must remain unchanged until explicit user approval |
| Starling source repository | `rustchunkedition-blip/starling-fork` |
| Immutable Starling commit | `0e5bb58a44efa8e38ee067172a11e3c573829976` |
| Recursive source tree | `6acb102d50d80693b093ea955441659e2e438a09` |
| Source tree completeness | 12,916 entries: 11,727 blobs and 1,189 trees; `truncated=false` |
| Current selected rows | 1000, IDs 0001–0950 |
| Current selected status | 950 `COMPLETE_STATIC`; 50 `UNREVIEWED` among selected IDs 0001–1000; the 0901–0950 authorization is closed |
| Unselected source blobs | 10,777 of 11,727 |

Revalidate the immutable commit/tree before any future source selection. A selection row is a frozen metadata record, not proof by itself that the source was read.

## Authorization model

| Tier | Authorized source files | 25-file checkpoints |
|---|---:|---:|
| Ordinary | 50 | 2 |
| Exceptional | 100 | 4 |
| Global | 200 | 8 |

Authorization boundaries are explicit. A checkpoint is a commit/read-back/QA boundary, not a new authorization. Finish the full granted amount unless a genuine blocker or explicit stop occurs. Never infer the next grant, review outside the exact granted range, reuse IDs, renumber rows, or replace a selected source silently.

## Authorization history

| Global IDs | Authorization tier | Authorization date | Files | Result |
|---|---|---|---:|---|
| 0001–0200 | Global | 2026-11-28 | 200 | `COMPLETE_STATIC`; 8/8 checkpoints PASS |
| 0201–0300 | Exceptional | 2026-11-29 | 100 | `COMPLETE_STATIC`; 4/4 checkpoints PASS |
| 0301–0400 | Exceptional | 2026-11-29 | 100 | `COMPLETE_STATIC`; 4/4 checkpoints PASS |
| 0401–0500 | Exceptional | 2026-11-30 | 100 | `COMPLETE_STATIC`; 4/4 checkpoints PASS |
| 0501–0600 | Exceptional | 2026-11-30 | 100 | `COMPLETE_STATIC`; 4/4 checkpoints PASS |
| 0601–0700 | Exceptional | 2026-12-01 | 100 | `COMPLETE_STATIC`; 4/4 checkpoints PASS |
| 0701–0800 | Exceptional | 2026-12-01 | 100 | `COMPLETE_STATIC`; 4/4 checkpoints PASS |
| 0801–0900 | Exceptional | 2026-12-01 | 100 | `COMPLETE_STATIC`; 4/4 checkpoints PASS |
| 0901–0950 | Ordinary | 2026-12-04 | 50 | COMPLETE; 50/50 reviewed; 2/2 checkpoints PASS |

Checkpoint boundaries:

- 0001–0200: 0001–0025, 0026–0050, 0051–0075, 0076–0100, 0101–0125, 0126–0150, 0151–0175, 0176–0200 (8/8 PASS).
- 0201–0300: 0201–0225, 0226–0250, 0251–0275, 0276–0300 (4/4 PASS).
- 0301–0400: 0301–0325, 0326–0350, 0351–0375, 0376–0400 (4/4 PASS).
- 0401–0500: 0401–0425, 0426–0450, 0451–0475, 0476–0500 (4/4 PASS).
- 0501–0600: 0501–0525, 0526–0550, 0551–0575, 0576–0600 (4/4 PASS).
- 0601–0700: 0601–0625, 0626–0650, 0651–0675, 0676–0700 (4/4 PASS).

## Frozen selection rationale by authorization

### IDs 0001–0200 — initial Global 200-file tranche

The first 200 were deliberately selected as an Android-startup/build/runtime discovery tranche, not as the first 200 paths in global alphabetical order. The scope prioritizes the workspace build/dependency map, Android packaging, Java/native bridge, runtime preparation, Android-facing client entry points, rendering, and input integration.

| Group | Frozen selection rule | Files |
|---|---|---:|
| 01 | All root-level blobs except the 9-byte `CLAUDE.md` placeholder | 17 |
| 02 | Cargo configuration | 1 |
| 03 | All `.github/**` files, including CI workflows | 24 |
| 04 | Every immediate workspace crate manifest `crates/<crate>/Cargo.toml` | 75 |
| 05 | Every file under `packaging/android/**` | 38 |
| 06 | Remaining files under `crates/horizon-prepare/**` (manifest counted in group 04) | 18 |
| 07 | Every file under `native-mods/**` | 9 |
| 08 | Every file under `xtask/**` | 5 |
| 09 | `launcher/Cargo.toml` and `launcher/build.rs` | 2 |
| 10 | Explicit Android client, launcher-runtime, rendering, and input trace files in frozen manifest | 11 |
| **Total** |  | **200** |

`CLAUDE.md` was not discarded; it remained queued in the full source inventory. The frozen order is group order first, then case-sensitive ordinal path order within each group. The TSV row sequence, now preserved in the global manifest below, is authoritative; never regenerate IDs from Git tree order or by sorting all source paths together.

### IDs 0201–0300 — second Exceptional 100-file tranche

This tranche broadened the first grant's Android launcher/bootstrap, platform services, rendering entry points, and packaging study into the engine gameplay/data path: game launch orchestration; Java-compatible core primitives and world-generation math; protocol framing and version adapters; world/chunk/level state; and item/resource/model loading. This is architecture evidence from Starling 26.3, not proof of compatibility with Minecraft 1.20.1.

| Group | Coverage | Files |
|---|---|---:|
| 01-game-entry | Game crate entry/build and launch tests | 7 |
| 02-core-primitives | Identifiers, positions, NBT, palettes, storage, Java-compatible random/noise/density and geometry | 30 |
| 03-protocol-wire | Adapter/session boundaries, 1.20.x adapters, framing, connection, packet states and registry | 20 |
| 04-world-state | Chunk/level state, block collision/properties, registries and world-generation entry points | 25 |
| 05-items-assets | Item/block data, equipment/enchantment/mining, resource loading, zip, model and blockstate baking | 18 |
| **Total** |  | **100** |

The deterministic group order is 01 through 05; paths inside each group are case-sensitive ordinal ascending. This tranche is disjoint from IDs 0001–0200.

### IDs 0301–0400 — third Exceptional 100-file tranche

This tranche examined client-facing structures required to render and control a playable game on Android. It spans the client data model, input abstraction, mobile controls/HUD, client world-to-render path, and low-level GPU pipeline. These selected Starling 26.3 files are architectural evidence, not proof of target compatibility.

| Group | Frozen selection rule | Files |
|---|---|---:|
| 01-client-core | Every blob under `crates/horizon-client-core/**`, excluding the already-reviewed Cargo manifest | 24 |
| 02-client-input | Remaining blobs under `crates/horizon-client-input/**`, excluding its Cargo manifest, `src/input.rs` and `src/gamepad/android.rs` (IDs 0190–0191) | 19 |
| 03-mobile-controls | Explicit Android touch/control, gamepad bridge, controller UI, HUD, keypad, radial and widget paths | 15 |
| 04-world-render-path | Explicit camera, chunk, lighting, meshing, terrain, section and world-render paths | 15 |
| 05-gpu-render-pipeline | Explicit graphics entry, GPU driver discovery and core surface/submit/upload/output/view/world-pipeline paths | 27 |
| **Total** |  | **100** |

The frozen sequence is group order 01–05, then case-sensitive ordinal path order within each group. It is disjoint from the prior 300 selected paths.

### IDs 0401–0500 — fourth Exceptional 100-file tranche

This tranche continued the client-rendering/GPU-pipeline study from IDs 0374–0400. It selected the next 100 unreviewed blobs in case-sensitive ordinal path order from `crates/horizon-client-render/src/gfx/**`, after subtracting every path in IDs 0001–0400.

- Group: `01-gpu-render-core` — 100 files.
- Scope includes GPU rendering support modules, shader sources, and source-level test files. Test source was inspected as code/evidence, not executed.
- Selected suffixes were `.rs`, `.wgsl`, and `.txt`; no binary image-parser or visual-inspection claim was needed for this tranche.
- Every selected path, SHA and exact byte size was frozen from the pinned recursive source tree.

### IDs 0501–0600 — fifth Exceptional 100-file tranche

The prior grant completed the remaining selected GPU-render-core paths, leaving 60 unreviewed blobs in `crates/horizon-client-render/src/gfx/**`. This grant widened selection to the enclosing `crates/horizon-client-render/src/**` tree.

- Group: `01-client-integration` — 100 files.
- Deterministic rule: first 100 unreviewed blob paths in case-sensitive ordinal order from `crates/horizon-client-render/src/**` after subtracting all prior selections 0001–0500.
- Scope was limited to that client-render source tree; no source outside it was authorized by this selection.
- All 100 selected paths were unique and disjoint from the earlier 500 paths.

### IDs 0601–0700 — sixth Exceptional 100-file tranche

The prior selection ended at `crates/horizon-client-render/src/gfx/pack_timing.rs`. At the 0601–0700 freeze, 260 blobs remained unselected in the same client-render source subtree after subtracting IDs 0001–0600. This tranche selected the next 100 unreviewed blobs by direct case-sensitive ordinal (ASCII/code-point) path order from `crates/horizon-client-render/src/**`.

- Group: `01-client-integration` — 100 files.
- File types: 1 `.inc`, 14 `.png`, 76 `.rs`, 1 `.txt`, and 8 `.wgsl`.
- Coverage continues through GPU pack uniforms/weather, graphics and HUD rendering, JEI recipe UI assets, LOD, and meshers.
- The PNGs are binary assets and `LICENSE.txt` is a licensing artifact; they were not treated as Rust source. The 14 PNG assets were actually decoded/visually inspected across the checkpoints, and the license text was read; the license text does not independently prove per-image provenance.
- The 100 paths are unique and disjoint from all previous 600 paths. 160 client-render paths remained unselected after this freeze.


### IDs 0701–0800 — seventh Exceptional 100-file tranche (COMPLETE)

User authorization: exactly 100 additional sources, IDs 0701–0800, issued 2026-12-01. This tranche continues the same pinned `crates/horizon-client-render/src/**` discovery sequence after excluding the prior 700 selected paths. The previous freeze left 160 unselected blobs in this subtree; this grant selects the next 100 in case-sensitive ordinal path order.

- Group: `01-client-integration` — 100 files.
- File types: 91 `.rs` and 9 `.wgsl`.
- The tranche continues through mesher tests/geometry, minimap/mipmap, mod and model integration, options UI, resource-pack configuration, particles, performance capture, post-processing, PVP/UI, and screen effects.
- Every selected path, SHA, and exact byte size is copied from the immutable Starling tree and must be rechecked immediately before review.
- The global TSV rows 0701–0800 were initially frozen as `UNREVIEWED`; all 100 are now `COMPLETE_STATIC` after their records were committed and independently read back.
- Checkpoints: 0701–0725, 0726–0750, 0751–0775, 0776–0800. All four must pass independently; checkpoint boundaries do not end this 100-file authorization.
- Detailed records were appended to the existing `AUDIT_LEDGER_601_800.md`; no additional per-grant Ledger, Register, or TSV was created.

### IDs 0801–0900 — eighth Exceptional 100-file tranche (COMPLETE; CLOSED)

User authorization: exactly 100 additional sources, IDs 0801–0900, issued 2026-12-01. This is the first half of the new 200-ID Ledger window 0801–1000 and continues the source study in the world/gameplay domain.

- Group: `01-world-core` — 100 files.
- Deterministic selection: first 100 unselected blob paths in case-sensitive ordinal path order under `crates/horizon-world/src/**`, after subtracting all paths in IDs 0001–0800.
- Candidate pool at freeze: 381 unselected `.rs` blobs; all 100 selected files are `.rs`. This is a metadata-only freeze from the pinned tree; no file contents were inspected during selection.
- Coverage begins with active effects/attributes, block and entity behavior/collision, damage rules, data-fix systems, dimension/environment state, fluids, food and interaction shapes. This grouping is a source-study choice, not an approved architecture or evidence of compatibility with Minecraft 1.20.1.
- Every selected path, blob SHA and exact byte size is frozen from the immutable Starling tree and must be rechecked before reading.
- Checkpoints: 0801–0825, 0826–0850, 0851–0875 and 0876–0900. A checkpoint is a mandatory commit/read-back/QA boundary, not a permission boundary.
- Detailed records go in the single 200-ID Ledger `AUDIT_LEDGER_801_1000.md`. IDs 0901–1000 remain unauthorized and must not be fetched or inspected until separately authorized.
- At freeze: 0/100 sources reviewed. Final verified result: 100/100 source reviews complete; all four checkpoints 0801–0825, 0826–0850, 0851–0875 and 0876–0900 independently PASS. The authorization is closed; IDs 0901–1000 require a separate explicit grant.

### IDs 0901–0950 — ninth Ordinary 50-file tranche (ACTIVE)

User authorization: exactly 50 additional sources, IDs 0901–0950, issued 2026-12-04. This is the next 50 IDs in the second half of the 200-ID Ledger window 0801–1000. IDs 0951–1000 remain unauthorized.

- Group: `01-world-core` — 50 files.
- Deterministic selection: first 50 unselected `.rs` blob paths in case-sensitive ordinal path order under `crates/horizon-world/src/**`, after subtracting every path in IDs 0001–0900.
- Candidate pool at freeze: 281 unselected `.rs` blobs; 50 selected, 231 remain unselected. The freeze is metadata-only; no source contents were inspected during selection.
- Selected files continue the world-core sequence from inventory/item handling into level/block behavior, including inventory use, item data, level maps, growth, interaction, portals, rails, redstone and sculk.
- Every selected path, blob SHA and exact byte size is frozen from the pinned Starling tree and must be rechecked before review.
- Checkpoints: 0901–0925 and 0926–0950. Each checkpoint is a mandatory commit/read-back/QA boundary, not a permission boundary.
- Detailed records go into the existing 200-ID Ledger `AUDIT_LEDGER_801_1000.md`; no separate Ledger/Register/TSV file is created.
- At freeze: 0/50 sources reviewed. Final verified result (2026-12-04): 50/50 sources are `COMPLETE_STATIC`; checkpoints 0901–0925 and 0926–0950 both passed independent read-back QA. The authorization is closed. IDs 0951–1000 require a separate explicit authorization.

## Frozen manifest schema and handling

The following single global TSV block is the canonical, machine-readable sequence for all selected sources. Its six columns preserve the previous manifest schema: sequence, selection_group, blob_size_bytes, blob_sha, source_path, status. Do not split it into per-grant TSV files.

- IDs are globally unique and sequential. Rows 0001–0950 are frozen; later rows may be appended only after a new explicit user authorization and a fresh deterministic selection freeze.
- The row order is authoritative and must never be regenerated from tree order or a locale-dependent sort.
- Each path is unique. The exact source commit/tree, blob SHA and byte size must be checked before future source review.
- `COMPLETE_STATIC` means a static source review is recorded in its 15-field Ledger entry; it does not mean tests passed, the project built, or the game ran.
- If a future selected blob is blocked/inaccessible or mismatched, retain its row and record the actual status; never silently skip, replace, or renumber it.



### IDs 0951–1000 — tenth Ordinary 50-file tranche (ACTIVE)

User authorization: exactly 50 additional sources, IDs 0951–1000, issued 2026-12-04. This completes the currently authorized 200-ID Ledger window 0801–1000; no authorization for a global audit beyond ID 1000 is implied.

- Group: `01-world-core` — 50 files.
- Deterministic selection: first 50 unselected `.rs` blob paths in case-sensitive ordinal path order under `crates/horizon-world/src/**`, after subtracting every path in IDs 0001–0950.
- Candidate pool at freeze: 231 unselected `.rs` blobs; 50 selected, 181 remain unselected. Selection was metadata-only from the pinned recursive tree; source contents were not read during selection.
- Checkpoints: 0951–0975 and 0976–1000. Each is a mandatory commit/read-back/QA boundary, not a new permission boundary.
- Every path, blob SHA and exact byte size below is frozen from Starling commit `0e5bb58a44efa8e38ee067172a11e3c573829976` / tree `6acb102d50d80693b093ea955441659e2e438a09` and must be rechecked before review.
- Detailed records go in the existing 200-ID Ledger `AUDIT_LEDGER_801_1000.md`; no separate Ledger/Register/TSV file is created.
- At freeze: 0/50 sources reviewed. IDs 0951–1000 are now authorized; no source after ID 1000 is authorized.

## Current authorization boundary

Last completed authorization: 0901–0950 (50/50, 2/2 checkpoints PASS). Active authorization: 0951–1000 (Ordinary 50, 0/50 reviewed, 0/2 checkpoints complete). IDs after 1000 remain unauthorized and must not be selected or fetched for review until a separate explicit grant.

- 0901–0950: 0901–0925 (PASS); 0926–0950 (PASS); authorization closed.
- 0951–1000: 0951–0975; 0976–1000 (active).
- Static-review-only boundary remains: no build, test execution, APK, installation, device run, or gameplay is authorized or claimed.

## Canonical 0001–1000 selection manifest (TSV)

```tsv
sequence	selection_group	blob_size_bytes	blob_sha	source_path	status


Last completed authorization: 0901–0950 (50/50, 2/2 checkpoints PASS); prior Exceptional authorization 0801–0900 is also complete. No source-review grant is currently active. IDs 0951–1000 remain unauthorized and require a separate explicit user grant.

- 0701–0800: 0701–0725, 0726–0750, 0751–0775, 0776–0800 (4/4 PASS).
- 0801–0900: 0801–0825, 0826–0850, 0851–0875, 0876–0900 (4/4 PASS).
- 0901–0950: 0901–0925 (PASS); 0926–0950 (PASS); authorization closed at 50/50.
- No source after ID 0950 may be selected, fetched for review, or marked reviewed without a separate explicit user grant.
- Static-review-only boundary remains: no build, test execution, APK, installation, device run, or gameplay is claimed.

## Pre-consolidation snapshot

Before this consolidation, six Markdown selection/register files and six per-range TSV manifests were present separately. They were consolidated into this file; the exact pre-consolidation repository state is preserved at `backup/pre-master-register-20261201`, pointing to commit `80696b66cee44b1f1997d08aff6ada9303b136a4`.

## Canonical 0001–1000 selection manifest (TSV)

```tsv
sequence	selection_group	blob_size_bytes	blob_sha	source_path	status
0001	01-root-config-and-governance	114	458330c93359f503d2f949860f658ff2e82ca46b	.dockerignore	COMPLETE_STATIC
0002	01-root-config-and-governance	768	ae97404660fb263913ce6a26ddaa9939f122feed	.gitattributes	COMPLETE_STATIC
0003	01-root-config-and-governance	913	c9bb14614bd392a8b4f9dfa3125e83ba159ea300	.gitignore	COMPLETE_STATIC
0004	01-root-config-and-governance	34339	7ab63069408d12dbca4177ed187a5c13f4efd4c9	AGENTS.md	COMPLETE_STATIC
0005	01-root-config-and-governance	6223	8acb4bd28417ee11b4d90d7e0e87807117ec56ff	CONTRIBUTING.md	COMPLETE_STATIC
0006	01-root-config-and-governance	175263	a67b95bb421ff11bda5b34bba18c49489ffe8f68	Cargo.lock	COMPLETE_STATIC
0007	01-root-config-and-governance	7855	27cb2dca9d5b037dcf5f03c32e9d12abcce97c3d	Cargo.toml	COMPLETE_STATIC
0008	01-root-config-and-governance	44250	d7c946df17da5b6ef61b9f58c7ad7f38f30be3e6	GOVERNANCE.md	COMPLETE_STATIC
0009	01-root-config-and-governance	1099	e959a076e9fa4b8c1fcf990b2253a935da5bb5f4	LICENSE	COMPLETE_STATIC
0010	01-root-config-and-governance	17570	aeecda92c6fba75b39577b271cab731ee4854715	README.md	COMPLETE_STATIC
0011	01-root-config-and-governance	63741	2f7ca2ce8f07a6ef0c798b40a8655f17a0898c44	ROADMAP.md	COMPLETE_STATIC
0012	01-root-config-and-governance	2545	0099cec64f07a65d9050a3709fd871ec275d9096	SYNC.md	COMPLETE_STATIC
0013	01-root-config-and-governance	40249	41447943ece1582ebb10722ef9e9c85cb4f6fe7d	THIRD_PARTY_NOTICES.md	COMPLETE_STATIC
0014	01-root-config-and-governance	2098	48e66193deb6fa1951d0b717df793b3b8902d9e4	clippy.toml	COMPLETE_STATIC
0015	01-root-config-and-governance	567	04b5a1a0941fa6b9cb80d6e65bad2ebf6992c373	flake.lock	COMPLETE_STATIC
0016	01-root-config-and-governance	6636	25949cc492396dabb797c89c482e5d7d0d975452	flake.nix	COMPLETE_STATIC
0017	01-root-config-and-governance	3444	5944ee9267c71588ddc2b1cad10d03a7f16a1935	research-lock.json	COMPLETE_STATIC
0018	02-cargo-config	224	9dd12797839d34a0382dfa78bd3aa7f67b8215c7	.cargo/config.toml	COMPLETE_STATIC
0019	03-github-ci	1206	42e869e40b9ad91ea81b615a97d20b365f606e7f	.github/CODEOWNERS	COMPLETE_STATIC
0020	03-github-ci	1717	1c0aa78a7cc60a1ff30d62c69e361bc56d7db834	.github/ISSUE_TEMPLATE/bug_report.yml	COMPLETE_STATIC
0021	03-github-ci	205	c24e7816f4876a8d172ddf0645e97ee50e1e472f	.github/ISSUE_TEMPLATE/config.yml	COMPLETE_STATIC
0022	03-github-ci	716	f98b500a428848fb48516388fee38e4f6ba71f9e	.github/ISSUE_TEMPLATE/native-build.yml	COMPLETE_STATIC
0023	03-github-ci	289	816852b909742bc5347b1f5932c9f220deaed49a	.github/actionlint.yaml	COMPLETE_STATIC
0024	03-github-ci	2220	9140e432f9f87c62c5201cfd9491099bd9eaeb95	.github/pull_request_template.md	COMPLETE_STATIC
0025	03-github-ci	4	3b04cfb60da13a716867848ebeb2191a164887d9	.github/release-line.txt	COMPLETE_STATIC
0026	03-github-ci	8813	ea7fd44ac3978f7ee9c60d65a161150ad3ead404	.github/scripts/board-sync.js	COMPLETE_STATIC
0027	03-github-ci	3879	42112d4e8051ee1325bf8bc4cc15b1056cb02bfd	.github/scripts/roadmap-progress.js	COMPLETE_STATIC
0028	03-github-ci	1427	9f1c062025d94cd1010e8b08c03ab6c84302bf70	.github/trusted-reviewers.txt	COMPLETE_STATIC
0029	03-github-ci	10043	b340b057ae8c6665a77a0baac1d78dcd402eea82	.github/workflows/android-sdk.yml	COMPLETE_STATIC
0030	03-github-ci	11403	f5a43b390b516575a01011a07c384137eeb4c361	.github/workflows/android.yml	COMPLETE_STATIC
0031	03-github-ci	1669	6e170f2c9398935ac9b7841e18360227159252dc	.github/workflows/cancel-on-close.yml	COMPLETE_STATIC
0032	03-github-ci	8852	7213202a382f49e54beb53b1ecc1f643f9817cfe	.github/workflows/ci.yml	COMPLETE_STATIC
0033	03-github-ci	4556	40f162fda0a85228fb08ca97c03af24c47c8aad5	.github/workflows/claim-command.yml	COMPLETE_STATIC
0034	03-github-ci	4655	302a055478411b770a3bcfaf69b0daf1add65a0b	.github/workflows/hnmod-compat.yml	COMPLETE_STATIC
0035	03-github-ci	1689	234d12588a0ec862bef43f796ead0cf125b68ef8	.github/workflows/mod-registry.yml	COMPLETE_STATIC
0036	03-github-ci	1269	c7eebbd37947505c017b14edf9247bc1c130ebe3	.github/workflows/mojang-republish.yml	COMPLETE_STATIC
0037	03-github-ci	12692	2f6da8856ea0449b842ab2936fc1721b43a8f876	.github/workflows/native-mods.yml	COMPLETE_STATIC
0038	03-github-ci	1947	d52ec9e4bc3c327323c514ddc0eb53d2887119af	.github/workflows/overlap-note.yml	COMPLETE_STATIC
0039	03-github-ci	3372	c14845fd5e652a97b6849bbcaf9c38c914c3c38b	.github/workflows/pack-bench.yml	COMPLETE_STATIC
0040	03-github-ci	3600	a402e74e6ae40d28859a9e28e62da618a389c7b3	.github/workflows/parity-main.yml	COMPLETE_STATIC
0041	03-github-ci	1960	3269d6db9150890150ba736b8034cb1fd08ba8aa	.github/workflows/pr-labels.yml	COMPLETE_STATIC
0042	03-github-ci	9153	93b584d5e6f49d08c1acefb9920cca9587f1aff9	.github/workflows/sync-check.yml	COMPLETE_STATIC
0043	04-workspace-crate-manifests	2171	52d772ee39446ee8e7cbb870b17e73517ee8a66c	crates/cargo-horizon-mod/Cargo.toml	COMPLETE_STATIC
0044	04-workspace-crate-manifests	279	ef47cc6f0ab4b0e68116a70727651e64d7239cae	crates/horizon-addresses/Cargo.toml	COMPLETE_STATIC
0045	04-workspace-crate-manifests	1969	b2bee86a507edeae1da4503235d227b5c2f2917c	crates/horizon-android/Cargo.toml	COMPLETE_STATIC
0046	04-workspace-crate-manifests	394	b6c2159e7d5fb3978e0e0b10dcf014f0e3879870	crates/horizon-anticheat/Cargo.toml	COMPLETE_STATIC
0047	04-workspace-crate-manifests	672	e0717d87bb278a032d0f46c26d5c5965436864ff	crates/horizon-assets/Cargo.toml	COMPLETE_STATIC
0048	04-workspace-crate-manifests	582	51a64f3513537d98d35c64ecc6497ce026bad731	crates/horizon-bench/Cargo.toml	COMPLETE_STATIC
0049	04-workspace-crate-manifests	346	5a3e5e5c7b349e7add8a4dc70b3c54f2217fc14b	crates/horizon-bots/Cargo.toml	COMPLETE_STATIC
0050	04-workspace-crate-manifests	548	2b23cc344f762ec99c36fbc8814a6796de8c67d7	crates/horizon-chat-filter/Cargo.toml	COMPLETE_STATIC
0051	04-workspace-crate-manifests	687	ebb60626ac9a6f2dbe68ffd19b53b5476f1d3e0d	crates/horizon-client-core/Cargo.toml	COMPLETE_STATIC
0052	04-workspace-crate-manifests	1033	4e583d03d31f7ea129d4b427a94b356b2798924e	crates/horizon-client-input/Cargo.toml	COMPLETE_STATIC
0053	04-workspace-crate-manifests	11938	2d3ab08b196f0f813ea1c2fbf01273f2fd40feed	crates/horizon-client-lib/Cargo.toml	COMPLETE_STATIC
0054	04-workspace-crate-manifests	5280	e42e6cde776c819c7ad32f4662eaee0b501219a0	crates/horizon-client-render/Cargo.toml	COMPLETE_STATIC
0055	04-workspace-crate-manifests	12171	13680d1fe1f1d7f1381880cf0df5181b5c2d6ccf	crates/horizon-client/Cargo.toml	COMPLETE_STATIC
0056	04-workspace-crate-manifests	566	fd3d3a43012ec4316314dc609b02383e15154b7f	crates/horizon-command/Cargo.toml	COMPLETE_STATIC
0057	04-workspace-crate-manifests	928	d00f81c969cdd700f719672bbbfab9bc63cfb21b	crates/horizon-core/Cargo.toml	COMPLETE_STATIC
0058	04-workspace-crate-manifests	593	be76c8d0c39acf77cdf11e3c1037818c8e618d8a	crates/horizon-cosmetics/Cargo.toml	COMPLETE_STATIC
0059	04-workspace-crate-manifests	377	68d06f62cadf4bfb933460caeed01d5643e8232f	crates/horizon-discord/Cargo.toml	COMPLETE_STATIC
0060	04-workspace-crate-manifests	912	9574e40ffd5ae1b469946034f1c2ddf9c63614c3	crates/horizon-dualsense/Cargo.toml	COMPLETE_STATIC
0061	04-workspace-crate-manifests	433	5c711deb9ca8f6b204ef5533ad0bd826b75bfe68	crates/horizon-engine-slots/Cargo.toml	COMPLETE_STATIC
0062	04-workspace-crate-manifests	1227	a3885dcc3d1c24add7671a0c8c123f46c43ed43e	crates/horizon-friends/Cargo.toml	COMPLETE_STATIC
0063	04-workspace-crate-manifests	243	af7c34975d7023d8205585763c21a2f7ce6399a6	crates/horizon-game-discovery/Cargo.toml	COMPLETE_STATIC
0064	04-workspace-crate-manifests	1458	7ab932decc66ded735f483dc3fce08b9042fc054	crates/horizon-game/Cargo.toml	COMPLETE_STATIC
0065	04-workspace-crate-manifests	306	5ab0f447b4294285e4bfa9dfb2f63eb31f324c0b	crates/horizon-guest-stack/Cargo.toml	COMPLETE_STATIC
0066	04-workspace-crate-manifests	904	bd16669b020a256a275cd5d31769caa0974ba1a5	crates/horizon-hdr/Cargo.toml	COMPLETE_STATIC
0067	04-workspace-crate-manifests	453	8c88c9ea84ee2639d53b0a286509cd3aa651b259	crates/horizon-heartbeat/Cargo.toml	COMPLETE_STATIC
0068	04-workspace-crate-manifests	281	d7f094c3a11df1df1146a4ddf0744924362cf9c5	crates/horizon-hooks/Cargo.toml	COMPLETE_STATIC
0069	04-workspace-crate-manifests	692	514a1aa25a63703bd19aba7124cff558fd557c85	crates/horizon-hot-paths-game/Cargo.toml	COMPLETE_STATIC
0070	04-workspace-crate-manifests	157	9aff606b6cd66924186814dbaeb29efb63887065	crates/horizon-internals/Cargo.toml	COMPLETE_STATIC
0071	04-workspace-crate-manifests	946	8d21f171cb63b6f92d1f05c28ad8e971c2449098	crates/horizon-items/Cargo.toml	COMPLETE_STATIC
0072	04-workspace-crate-manifests	540	27e24c9fbe0895ddc0f4a0037df4693d716ae068	crates/horizon-java-properties/Cargo.toml	COMPLETE_STATIC
0073	04-workspace-crate-manifests	339	520a5d88be1b76931f1dc5bb433d7ac5ccfa84d1	crates/horizon-mcp/Cargo.toml	COMPLETE_STATIC
0074	04-workspace-crate-manifests	1256	2208183b121ebae1324e2959ec7c24c9cbc407d7	crates/horizon-mod-api-gen/Cargo.toml	COMPLETE_STATIC
0075	04-workspace-crate-manifests	356	1d107055379f6028e16f9a4f7a41234746e740bc	crates/horizon-mod-api-macros/Cargo.toml	COMPLETE_STATIC
0076	04-workspace-crate-manifests	1266	0e8126e6594b6c5415c2e6c55737eef500c2029e	crates/horizon-mod-api/Cargo.toml	COMPLETE_STATIC
0077	04-workspace-crate-manifests	2815	84fc46d4e236dd9333867e806e7a7ffa5df3adf9	crates/horizon-mod-deps/Cargo.toml	COMPLETE_STATIC
0078	04-workspace-crate-manifests	667	f7a2eb8b69e1f0031810b3334c4dabd0153ca572	crates/horizon-mod-dimension-game/Cargo.toml	COMPLETE_STATIC
0079	04-workspace-crate-manifests	1515	51c0c53685f23bd38d388c20e7a019ccf5f7fafe	crates/horizon-mod-host/Cargo.toml	COMPLETE_STATIC
0080	04-workspace-crate-manifests	3136	291348658571d7871b83b1db33bfd9e2301fc885	crates/horizon-mod-package/Cargo.toml	COMPLETE_STATIC
0081	04-workspace-crate-manifests	393	677378ae1ae5a3650063dd0ab31d9369613c97c8	crates/horizon-mod-point-emit/Cargo.toml	COMPLETE_STATIC
0082	04-workspace-crate-manifests	454	29264b7ec5ac0063b68d44a18a4bbc42dc72e7a6	crates/horizon-mod-point-shape/Cargo.toml	COMPLETE_STATIC
0083	04-workspace-crate-manifests	1323	bde34c1f3ddb2908b372901f52c9b6e2d37cfff8	crates/horizon-mod-points/Cargo.toml	COMPLETE_STATIC
0084	04-workspace-crate-manifests	1546	39f22b0bfbaa2a975a1103504ab848131f9c84e5	crates/horizon-mod-registry/Cargo.toml	COMPLETE_STATIC
0085	04-workspace-crate-manifests	803	9be272bbe3d417e7b03b0663526a9c96d937317d	crates/horizon-mod-render/Cargo.toml	COMPLETE_STATIC
0086	04-workspace-crate-manifests	438	0d4f603ca50db4550691ae81dc5c1cbb90a33741	crates/horizon-mod-runtime/Cargo.toml	COMPLETE_STATIC
0087	04-workspace-crate-manifests	549	653a8c3a4fe397697fb24fea0db76bdf7efb68e1	crates/horizon-mod-source/Cargo.toml	COMPLETE_STATIC
0088	04-workspace-crate-manifests	732	1ea99648e3fe3d91b53b67b4d7809d21e952c8c9	crates/horizon-mod-surface/Cargo.toml	COMPLETE_STATIC
0089	04-workspace-crate-manifests	1332	a441f14dd57656f6cccf244a922a69ed185e283e	crates/horizon-mod-vocab/Cargo.toml	COMPLETE_STATIC
0090	04-workspace-crate-manifests	2813	69480aba013808fcbdef0eea78792d600e9be38f	crates/horizon-mod-wasm/Cargo.toml	COMPLETE_STATIC
0091	04-workspace-crate-manifests	1167	757a89a446a17495035697c082afcf4b609b34f0	crates/horizon-narrator/Cargo.toml	COMPLETE_STATIC
0092	04-workspace-crate-manifests	460	2b69019702615aa10b47c7c61322d8296671e8dc	crates/horizon-official-servers/Cargo.toml	COMPLETE_STATIC
0093	04-workspace-crate-manifests	890	00bd1520581d93ef32f4eec3c446269647eca3ef	crates/horizon-official/Cargo.toml	COMPLETE_STATIC
0094	04-workspace-crate-manifests	801	07ddd069dbb7c652b47fce7910f1c20e290f1815	crates/horizon-optifine/Cargo.toml	COMPLETE_STATIC
0095	04-workspace-crate-manifests	514	ba5b917ce993bcba636aa2cc7982ffb0c1d7fc62	crates/horizon-perf-format/Cargo.toml	COMPLETE_STATIC
0096	04-workspace-crate-manifests	600	04f59daf3f6495baf0003acb024013e8eedb6c94	crates/horizon-perf-share/Cargo.toml	COMPLETE_STATIC
0097	04-workspace-crate-manifests	1136	0f76756748b2199fb81e5f06dbe2658d51c10bfc	crates/horizon-perf/Cargo.toml	COMPLETE_STATIC
0098	04-workspace-crate-manifests	1870	e6b8cae188037a68337bdb046295f59e14f5ff7c	crates/horizon-platform/Cargo.toml	COMPLETE_STATIC
0099	04-workspace-crate-manifests	423	9f473a4a68c89c6b113f943556a6a4ce246d471a	crates/horizon-polytone/Cargo.toml	COMPLETE_STATIC
0100	04-workspace-crate-manifests	1081	c9c5afa5f910cfe58c33fcd343a1c17a609bfa95	crates/horizon-port-pack/Cargo.toml	COMPLETE_STATIC
0101	04-workspace-crate-manifests	822	4eb7f57a39a5e1b530b987153109700e551098e8	crates/horizon-prepare/Cargo.toml	COMPLETE_STATIC
0102	04-workspace-crate-manifests	1457	90decc58f84ba06d496fe00fb1d6fdab95f0024e	crates/horizon-protocol/Cargo.toml	COMPLETE_STATIC
0103	04-workspace-crate-manifests	471	f6d3edb40d3c56673e61c7233d32b8dc6c393271	crates/horizon-relay/Cargo.toml	COMPLETE_STATIC
0104	04-workspace-crate-manifests	438	94f875baa7e03fa794030a30e8109f08028e0129	crates/horizon-release-sign/Cargo.toml	COMPLETE_STATIC
0105	04-workspace-crate-manifests	1121	6692a74b2007f60e88bc9d80592743e38bf2aa01	crates/horizon-server-files/Cargo.toml	COMPLETE_STATIC
0106	04-workspace-crate-manifests	774	abbbbe1a6a88cc3e7620f8ba5f93a8b436cfca4b	crates/horizon-server-launch/Cargo.toml	COMPLETE_STATIC
0107	04-workspace-crate-manifests	2763	3e97e6e9797b8dde4deb8427958b69b96b976835	crates/horizon-server/Cargo.toml	COMPLETE_STATIC
0108	04-workspace-crate-manifests	741	9bbd42804c1d96aa9dfead1fcd90ceff91c33761	crates/horizon-shader-api/Cargo.toml	COMPLETE_STATIC
0109	04-workspace-crate-manifests	724	6c1a2217c91d18499211e9ff866b7dbf9e9e9d51	crates/horizon-shaders/Cargo.toml	COMPLETE_STATIC
0110	04-workspace-crate-manifests	280	be4e624ab9fe44ce680b2118765bc7a9824edf7b	crates/horizon-system/Cargo.toml	COMPLETE_STATIC
0111	04-workspace-crate-manifests	1411	a6ed4812612267762eb2bb8b8a0b001bb1a69c62	crates/horizon-telemetry-server/Cargo.toml	COMPLETE_STATIC
0112	04-workspace-crate-manifests	1134	808155a32d9e9475b6161f8e0d658c092e845487	crates/horizon-telemetry/Cargo.toml	COMPLETE_STATIC
0113	04-workspace-crate-manifests	245	57932339f88fa7072b5a65d9b015019a28826ef1	crates/horizon-theme/Cargo.toml	COMPLETE_STATIC
0114	04-workspace-crate-manifests	1983	6d86d1f23e77f58051d8bac8ee9cbfa530856963	crates/horizon-threads/Cargo.toml	COMPLETE_STATIC
0115	04-workspace-crate-manifests	1363	61fa5984344185f89d15d288662887448976a0bb	crates/horizon-world/Cargo.toml	COMPLETE_STATIC
0116	04-workspace-crate-manifests	764	65ffb123011d8b4e968584856b5896d8f890eca0	crates/starling-account/Cargo.toml	COMPLETE_STATIC
0117	04-workspace-crate-manifests	914	010b80a92ec90cfbd843a45e739ded3b423b8a96	crates/starling-catalog/Cargo.toml	COMPLETE_STATIC
0118	05-android-package	9424	e2a80670c25fb32096f01cffc89849fd08984d5d	packaging/android/AndroidManifest.xml	COMPLETE_STATIC
0119	05-android-package	15723	2f97af93b8a6e96d1c36b1c2cb1a2ecfc7eb83b9	packaging/android/bedrock-controls.json	COMPLETE_STATIC
0120	05-android-package	53	8f2b19fbd8903144696a7f00b0bdd9611ddcffad	packaging/android/build-server.txt	COMPLETE_STATIC
0121	05-android-package	30659	3cc95699758969ae6d189fe16a08a5569038577f	packaging/android/build_apk.py	COMPLETE_STATIC
0122	05-android-package	17464	a08a736b379cdf96f484c12af91894cc18f35364	packaging/android/java/io/github/juanluci/starling/DiagnosticsActivity.java	COMPLETE_STATIC
0123	05-android-package	8186	c22687016bab695f38ee38e215360a653a4774e6	packaging/android/java/io/github/juanluci/starling/DisplayPreferences.java	COMPLETE_STATIC
0124	05-android-package	185	75a2b5ef05b1605de430fc04c8338854897c2d5d	packaging/android/java/io/github/juanluci/starling/GameActivity.java	COMPLETE_STATIC
0125	05-android-package	10880	587ac00b14a85cbe4cd931cb70f8c7f1e2a8f3d5	packaging/android/java/io/github/juanluci/starling/GameFolder.java	COMPLETE_STATIC
0126	05-android-package	9420	0716f977a7a8434748abca7de88f38c2dcb6ed73	packaging/android/java/io/github/juanluci/starling/GameFolderProvider.java	COMPLETE_STATIC
0127	05-android-package	11402	4d42e4d2b81ee29c680a064c6cff5b8332ca733a	packaging/android/java/io/github/juanluci/starling/HorizonImport.java	COMPLETE_STATIC
0128	05-android-package	15240	ffdd5623c1b8fdf24a4091c4eb6fe7393e707bf8	packaging/android/java/io/github/juanluci/starling/LauncherActivity.java	COMPLETE_STATIC
0129	05-android-package	7392	30d7c46dc06572c0708a75ffa9227a8a86e26b05	packaging/android/java/io/github/juanluci/starling/NativeMods.java	COMPLETE_STATIC
0130	05-android-package	47164	b51c9fcc4af3356a22ee08b000b52c3f3d0430f7	packaging/android/java/io/github/juanluci/starling/StarlingActivity.java	COMPLETE_STATIC
0131	05-android-package	2474	1c35bed686462463dcf64cb8eb84eba46f3571c0	packaging/android/java/io/github/juanluci/starling/StartupRecovery.java	COMPLETE_STATIC
0132	05-android-package	13224	06c46b53382981b64bc0da6174f3a91ae4845f0d	packaging/android/java/io/github/juanluci/starling/TextMirror.java	COMPLETE_STATIC
0133	05-android-package	3411	f564a65403f43acf4c54386008200ccf9101a9aa	packaging/android/java/io/github/juanluci/starling/UpdateProvider.java	COMPLETE_STATIC
0134	05-android-package	4380	5dcf3bd4c3b849a21e68e39ff3c0673ab665294d	packaging/android/java/io/github/juanluci/starling/WorkService.java	COMPLETE_STATIC
0135	05-android-package	39128	5283430a3047d72e50dc6595f449342b0d506c9e	packaging/android/mod_build_gateway.py	COMPLETE_STATIC
0136	05-android-package	2762	1c6f116e6d95310edd4f2bf22d32681ad037390d	packaging/android/mod_build_once.py	COMPLETE_STATIC
0137	05-android-package	3119	2abbd7aa2ad3e7951eb776b2e61330f6b005f565	packaging/android/mod_build_sandbox.sh	COMPLETE_STATIC
0138	05-android-package	13930	317c8053a58864fdccee755f5af4138180cf2b3a	packaging/android/mod_build_server.py	COMPLETE_STATIC
0139	05-android-package	123749	12163a3bb5551046fe622f959b382e61556fbecc	packaging/android/native-hooks-0.8.json	COMPLETE_STATIC
0140	05-android-package	2953	746233c33abd3af4a2f1bcf26d1eca1c1cad4dc3	packaging/android/native/java_launcher.c	COMPLETE_STATIC
0141	05-android-package	8486	244c4381e6607526e6ea3ec6f2ced41711f8018f	packaging/android/native_build.sh	COMPLETE_STATIC
0142	05-android-package	4828	5b5c905cd4ffded1b584a5c74309a7e3e6dfd813	packaging/android/native_mixins_source.py	COMPLETE_STATIC
0143	05-android-package	41803	58befd37e3317e76cfc5708691a6d09eaf919e6a	packaging/android/native_mod_adapt.py	COMPLETE_STATIC
0144	05-android-package	2255	b043eccdf8fa7ec2ce0e1412dfc8c356180382e9	packaging/android/native_mod_permissions.py	COMPLETE_STATIC
0145	05-android-package	4763	220fa9a20e5800df1583ba374a5460da5e9f3e76	packaging/android/release-notes.md	COMPLETE_STATIC
0146	05-android-package	944	49de32baa084f5535a1d884db0616f90e38eb816	packaging/android/release_assets.py	COMPLETE_STATIC
0147	05-android-package	503	e009fd3b8005a5f9192bb62bef3c8b0b7de510c6	packaging/android/res/values-v31/themes.xml	COMPLETE_STATIC
0148	05-android-package	1615	877260537f84808a8cc72f46ea9a932733f7eddc	packaging/android/res/values/diagnostics.xml	COMPLETE_STATIC
0149	05-android-package	163	df72f7b6e950ad21913fe886144aac69b33663ee	packaging/android/res/values/folders.xml	COMPLETE_STATIC
0150	05-android-package	236	e5ed0b8c627d200b19b471324299da438ce98917	packaging/android/res/values/themes.xml	COMPLETE_STATIC
0151	05-android-package	474	dda4f27994351c2079928f35fae4cf2f1e3d076d	packaging/android/res/xml/shortcuts.xml	COMPLETE_STATIC
0152	05-android-package	131	64202817ba6c81d8c3420ef63e83e1e444391fa9	packaging/android/wasm-probe/.gitignore	COMPLETE_STATIC
0153	05-android-package	636	9651e79459f777d00941e93b4c0ca2a7bc871173	packaging/android/wasm-probe/Cargo.toml	COMPLETE_STATIC
0154	05-android-package	420	30605724107a7fbd9732f507621bca7e0325a4af	packaging/android/wasm-probe/horizon-mod.toml	COMPLETE_STATIC
0155	05-android-package	1657	abfc4ca19f454b9459f22d6605a61f1f2f6063f8	packaging/android/wasm-probe/src/lib.rs	COMPLETE_STATIC
0156	06-prepare	1479	fa2ef8a11a266835200d2de00bcb31c0dd2ce4cb	crates/horizon-prepare/build.rs	COMPLETE_STATIC
0157	06-prepare	470	681d29a54960c1057ba0868e33842e628cbcf767	crates/horizon-prepare/output-versions.txt	COMPLETE_STATIC
0158	06-prepare	95094	9b204ca7a5a9fb80eba70f018cda3ab2caf7d09f	crates/horizon-prepare/src/artifacts.rs	COMPLETE_STATIC
0159	06-prepare	11843	f7f4fbbef78689263fa91c59e1494559c13e415a	crates/horizon-prepare/src/check.rs	COMPLETE_STATIC
0160	06-prepare	8700	8e5977774a66d2eecca3dac602a9b635e2b933af	crates/horizon-prepare/src/exporters.rs	COMPLETE_STATIC
0161	06-prepare	6611	484c7bf7bd65b0042cfb13392e5fe26a6d7f9b80	crates/horizon-prepare/src/files.rs	COMPLETE_STATIC
0162	06-prepare	6420	826623c767a6bdec4dc14dc69bf98c5fed186934	crates/horizon-prepare/src/inventory.rs	COMPLETE_STATIC
0163	06-prepare	26273	1788fe553a2c8fd6bca92b2bc037e919abb72e68	crates/horizon-prepare/src/java.rs	COMPLETE_STATIC
0164	06-prepare	4463	b1e5649a4a3fa318dd06fac9e917f1cbf2ec0098	crates/horizon-prepare/src/launch_api.rs	COMPLETE_STATIC
0165	06-prepare	79633	e5e883e497c416df46562573d4ff30ea8232a6db	crates/horizon-prepare/src/lib.rs	COMPLETE_STATIC
0166	06-prepare	16566	0ad91063efe3f92eccbc91e61bb9b7c20468014d	crates/horizon-prepare/src/main.rs	COMPLETE_STATIC
0167	06-prepare	5601	017dde877f6049b3a28e185eaf6be87876d42213	crates/horizon-prepare/src/pool.rs	COMPLETE_STATIC
0168	06-prepare	18223	f8e98787ced084196bec50931268e5594241f2b5	crates/horizon-prepare/src/pyjson.rs	COMPLETE_STATIC
0169	06-prepare	40615	894f6dd21f8d121287a20d74cdba1ddad7502c64	crates/horizon-prepare/src/sounds.rs	COMPLETE_STATIC
0170	06-prepare	5523	16c451c3265c1d7f3dc1d47f698376de35cec126	crates/horizon-prepare/src/survival.rs	COMPLETE_STATIC
0171	06-prepare	2686	d2fef5949a8a43116f3770ff208d5dbc63185600	crates/horizon-prepare/src/worker.rs	COMPLETE_STATIC
0172	06-prepare	5602	ceed747f617197e22595f28fec534682b7669ccf	crates/horizon-prepare/tests/java_selection.rs	COMPLETE_STATIC
0173	06-prepare	779	607c837cc359c8f5330cc9b9a6e37f3f873c70a0	crates/horizon-prepare/tests/support/java_probe.rs	COMPLETE_STATIC
0174	07-native-mods	194	6346d2a528ed76504aea2d5c7bac673ca1b13c7d	native-mods/prebuilt.txt	COMPLETE_STATIC
0175	07-native-mods	132	3b74f67e640d04873322903a1f57def99e273de9	native-mods/wrench/horizon-native.json	COMPLETE_STATIC
0176	07-native-mods	301	bb369892710f30646c0d4b99c06f68dc6f7d3f4a	native-mods/wrench/mixins/wrench/click.rs	COMPLETE_STATIC
0177	07-native-mods	2264	9f08c84af68bab904a08e03442e1638c48e897b0	native-mods/wrench/mixins/wrench/horizon-mixin.toml	COMPLETE_STATIC
0178	07-native-mods	406	485ef8f278cd26edfb915d5ed6477f5128d14228	native-mods/wrench/mixins/wrench/list.rs	COMPLETE_STATIC
0179	07-native-mods	8415	73d1a59752c9e38372c9cc2ad7f1fcd9353589ca	native-mods/wrench/mixins/wrench/native.rs	COMPLETE_STATIC
0180	07-native-mods	11897	45ecadef8071b9f4520bb5b9773378f1ad136840	native-mods/wrench/mixins/wrench/runtime.rs	COMPLETE_STATIC
0181	07-native-mods	274	54f314f44b2e285d2aff8f54e7d455d112315138	native-mods/wrench/mixins/wrench/settings.rs	COMPLETE_STATIC
0182	07-native-mods	470	ad9dde8244d48878a2609d096b16ecc97333b319	native-mods/wrench/mixins/wrench/use.rs	COMPLETE_STATIC
0183	08-xtask	639	1724506d38b04ca27f462e3c47390d0a1b39fafd	xtask/Cargo.toml	COMPLETE_STATIC
0184	08-xtask	28326	2f52218684875b739fd364f43c017fa35b565d83	xtask/src/main.rs	COMPLETE_STATIC
0185	08-xtask	1305	d426ba5cc5a1568b5f9eb4ed86fe3f6cf860e41e	xtask/src/mod_api.rs	COMPLETE_STATIC
0186	08-xtask	1125	b7a1efb8b26f19181ec48375f51989cb19e8c63d	xtask/tests/book_chapters.rs	COMPLETE_STATIC
0187	08-xtask	3520	ebdb6aacff0844d75a6f62c6784388fce15022f0	xtask/tests/packaging.rs	COMPLETE_STATIC
0188	09-launcher-build	7565	3d870ec8c6e712830eaed5502333c0ff0e0b7bb6	launcher/Cargo.toml	COMPLETE_STATIC
0189	09-launcher-build	1953	5f008cb9ee4767553781686d4475cd3acde1fb00	launcher/build.rs	COMPLETE_STATIC
0190	10-android-runtime-trace	12201	493a81f5afe27accf2d7cec4adb93fdeda63a1bf	crates/horizon-client-input/src/gamepad/android.rs	COMPLETE_STATIC
0191	10-android-runtime-trace	3729	f278785c80cba4b72e29b65894e149ad90410514	crates/horizon-client-input/src/input.rs	COMPLETE_STATIC
0192	10-android-runtime-trace	5494	2f6eccbc645822d54ba9cbd103a88bffe325bd2e	crates/horizon-client-render/src/android_display.rs	COMPLETE_STATIC
0193	10-android-runtime-trace	5846	377aa2c5161de607831ebbd9375ceaccc940bc3c	crates/horizon-client-render/src/android_runtime.rs	COMPLETE_STATIC
0194	10-android-runtime-trace	5183	d0c32c9bc3150586194ad35d6ed742e4b87f436c	crates/horizon-client-render/src/lib.rs	COMPLETE_STATIC
0195	10-android-runtime-trace	65839	249293f8c31476bca19ea2f19067a99314b6083b	crates/horizon-client/src/android.rs	COMPLETE_STATIC
0196	10-android-runtime-trace	9621	cd0f365f37ecf5baf67a41d644bd0592f70ca0ac	crates/horizon-client/src/android_lib.rs	COMPLETE_STATIC
0197	10-android-runtime-trace	21482	8ff18284e13ea4d25a148c40ed42a3a0d6a2b92a	crates/horizon-client/src/entry.rs	COMPLETE_STATIC
0198	10-android-runtime-trace	7837	aaf7d0faf0ae06801ff80b209ee6ee1c9d277f03	crates/horizon-client/src/ha_launcher/device_runtime.rs	COMPLETE_STATIC
0199	10-android-runtime-trace	27115	628476b9df9effc1a8723e82aee3b0a8d3629451	crates/horizon-client/src/ha_launcher/platform.rs	COMPLETE_STATIC
0200	10-android-runtime-trace	1293	1556762f1da73eb7b642eed46d3023024bc3b171	crates/horizon-client/src/lib.rs	COMPLETE_STATIC
0201	01-game-entry	238	a809ee5fef749fc59afc70ee4b7aab67c87822a3	crates/horizon-game/build.rs	COMPLETE_STATIC
0202	01-game-entry	1556	4b9cb3ab4ae6a2ca260ac8dba111a0917a3b6631	crates/horizon-game/src/lib.rs	COMPLETE_STATIC
0203	01-game-entry	509	0f61f26c1a3e7c41a45c2adc7bb95fa2788eaae3	crates/horizon-game/src/main.rs	COMPLETE_STATIC
0204	01-game-entry	2360	e7bdcdfe822b358b37a91cbd88e1a62eac38e4cc	crates/horizon-game/tests/busy_launch.rs	COMPLETE_STATIC
0205	01-game-entry	754	f4dbb43277dedfd81601f999da48bdcf465719d9	crates/horizon-game/tests/compile_child.rs	COMPLETE_STATIC
0206	01-game-entry	10096	656851000fe9a414562d2c6a1dc6d950ae7bf3ef	crates/horizon-game/tests/dedicated_walk.rs	COMPLETE_STATIC
0207	01-game-entry	6683	aa100f7947a739e76283b9627378658fe8c560dd	crates/horizon-game/tests/launch_api.rs	COMPLETE_STATIC
0208	02-core-primitives	12313	b316c59ced6fb7b88dc72e43437d9f36293b38c1	crates/horizon-core/src/biome.rs	COMPLETE_STATIC
0209	02-core-primitives	2780	e88d67ae1ddc37507f074f3498bd0763ff3b901b	crates/horizon-core/src/biome/seed_hash.rs	COMPLETE_STATIC
0210	02-core-primitives	20204	253571c56e7856710e4d25fb6a97a8e05c8ce5f3	crates/horizon-core/src/density/graph/compiler.rs	COMPLETE_STATIC
0211	02-core-primitives	27096	5ef38e91ca2ee0cdda93db3058369d2591f67c41	crates/horizon-core/src/density/graph/mod.rs	COMPLETE_STATIC
0212	02-core-primitives	19196	7338e1c74e13072f4cffb14bab19996376043a90	crates/horizon-core/src/density/mod.rs	COMPLETE_STATIC
0213	02-core-primitives	7260	908a0657621a80f10f7e2ddfdfb0a535cfe5bba9	crates/horizon-core/src/density/terrain_noise.rs	COMPLETE_STATIC
0214	02-core-primitives	815	0b95d0fca85897035ed8dccc64f64066a0e09113	crates/horizon-core/src/dimension.rs	COMPLETE_STATIC
0215	02-core-primitives	2424	3bcb433ed3e1c5d5bcee05b4fab031ad8a910118	crates/horizon-core/src/game_mode.rs	COMPLETE_STATIC
0216	02-core-primitives	23364	f0dda7aeb85400b79dea3e7647151ee463ad2f18	crates/horizon-core/src/geometry/mod.rs	COMPLETE_STATIC
0217	02-core-primitives	20319	21ed18302ce729502c4a02075f2f77970f2dce22	crates/horizon-core/src/geometry/movement.rs	COMPLETE_STATIC
0218	02-core-primitives	4960	04c7f371cc22e10a64b1a38ee7b94c7b6e8a0da0	crates/horizon-core/src/identifier.rs	COMPLETE_STATIC
0219	02-core-primitives	26506	433a861137eca7f7d120f4eeb4529c8bc8330bbe	crates/horizon-core/src/json_nbt.rs	COMPLETE_STATIC
0220	02-core-primitives	1131	8f856e33eef77c36b26c4ae4acd430863e75e751	crates/horizon-core/src/lib.rs	COMPLETE_STATIC
0221	02-core-primitives	71560	cb195d932397b0decb9bee13e1192d307fef334e	crates/horizon-core/src/nbt.rs	COMPLETE_STATIC
0222	02-core-primitives	10604	c211801caa623065d651a1ffd1f510af8d9089c2	crates/horizon-core/src/noise/mod.rs	COMPLETE_STATIC
0223	02-core-primitives	13116	1a0b8b85317eb10afecdb2042227c5cca1689225	crates/horizon-core/src/noise/normal.rs	COMPLETE_STATIC
0224	02-core-primitives	22014	ba554eaf2a6658868fb7d3bf7e718db279427554	crates/horizon-core/src/noise/perlin.rs	COMPLETE_STATIC
0225	02-core-primitives	4648	abfb2eb9c2fce6c7b67ce2a48e3f4526ea4cd999	crates/horizon-core/src/noise/simplex.rs	COMPLETE_STATIC
0226	02-core-primitives	3474	61f87b848f388e47ed563dc053b727a601b9859a	crates/horizon-core/src/noise/volume.rs	COMPLETE_STATIC
0227	02-core-primitives	65629	8a6957ead1cc8411bbed8ace7f1a21d2c57de65d	crates/horizon-core/src/paletted.rs	COMPLETE_STATIC
0228	02-core-primitives	5644	500a0dd9a24eb5ac36bf53fac5e090c9a6f4f23a	crates/horizon-core/src/position.rs	COMPLETE_STATIC
0229	02-core-primitives	5430	58385753848bbe1257e5709e5da725738d1abbbe	crates/horizon-core/src/position/iter.rs	COMPLETE_STATIC
0230	02-core-primitives	27508	cf6eec93085b71ee7fbc07a5be0a545ba7086801	crates/horizon-core/src/prepared_files.rs	COMPLETE_STATIC
0231	02-core-primitives	14143	76030d148ac5a286e55d787030ea701d3a0af775	crates/horizon-core/src/random.rs	COMPLETE_STATIC
0232	02-core-primitives	5788	15cd501744758e242037a067ea6006124784962f	crates/horizon-core/src/random/hash.rs	COMPLETE_STATIC
0233	02-core-primitives	19760	b5220ff698487b64172ec661721a8e6837fb1561	crates/horizon-core/src/random/ordered.rs	COMPLETE_STATIC
0234	02-core-primitives	6149	100bc672ba2d29ccb37ff38b3b7cddd3f601feda	crates/horizon-core/src/random/positional.rs	COMPLETE_STATIC
0235	02-core-primitives	6801	8115835d116a93b113f5c89cfb18f5831de5b2c7	crates/horizon-core/src/random/worldgen.rs	COMPLETE_STATIC
0236	02-core-primitives	15684	62e0ef8e01bd15b4b10919333766a0b828437d74	crates/horizon-core/src/storage.rs	COMPLETE_STATIC
0237	02-core-primitives	1141	29994823ce19c7c531b3456dc4727c4501ea97b1	crates/horizon-core/src/version.rs	COMPLETE_STATIC
0238	03-protocol-wire	22774	94100d22c772665162d61da36fbf3a577f1a580e	crates/horizon-protocol/src/adapter.rs	COMPLETE_STATIC
0239	03-protocol-wire	55566	e3fb3683283d432b45f0f8543a801e12266b4c17	crates/horizon-protocol/src/adapter/client_session.rs	COMPLETE_STATIC
0240	03-protocol-wire	19858	d9be459ff75156857eca3cd3bdf6685d79ea6835	crates/horizon-protocol/src/adapter/session.rs	COMPLETE_STATIC
0241	03-protocol-wire	123142	369e338c6da1511d8ca1517749655d52244896c2	crates/horizon-protocol/src/adapter/translate.rs	COMPLETE_STATIC
0242	03-protocol-wire	3907	b73ac2a19019fad8aadcd752d01bf13aa1715eaa	crates/horizon-protocol/src/adapter/v1_20_2.rs	COMPLETE_STATIC
0243	03-protocol-wire	196158	a32ca9195085b2fadf849107a5112de638da9b09	crates/horizon-protocol/src/adapter/v1_20_2_ids.rs	COMPLETE_STATIC
0244	03-protocol-wire	3962	4d7a66630a68b6f6ad61257bf169f5b1490c97cc	crates/horizon-protocol/src/adapter/v1_20_3.rs	COMPLETE_STATIC
0245	03-protocol-wire	4097	913a9340c352052f8fd1e1c1676205ced7c577b5	crates/horizon-protocol/src/adapter/v1_20_6.rs	COMPLETE_STATIC
0246	03-protocol-wire	31941	61218d64d0753db90bcb9d04631bebfb1570e472	crates/horizon-protocol/src/buf.rs	COMPLETE_STATIC
0247	03-protocol-wire	44416	399771f9337fb27e452e1ed0f43446fce8b1b8e9	crates/horizon-protocol/src/connection.rs	COMPLETE_STATIC
0248	03-protocol-wire	16288	d3769c0bfd54d6f92184c099ec2e1d0b1ebd4ede	crates/horizon-protocol/src/frame.rs	COMPLETE_STATIC
0249	03-protocol-wire	22066	892b6af9a53c105ad663c56c07db9fe3714a61b8	crates/horizon-protocol/src/ids.rs	COMPLETE_STATIC
0250	03-protocol-wire	4336	85f8ef203744c5af05196b97824565c17e7e9612	crates/horizon-protocol/src/lib.rs	COMPLETE_STATIC
0251	03-protocol-wire	15735	f66cd14b1ee522c59eaef4bfa3929e809655e188	crates/horizon-protocol/src/packets/configuration.rs	COMPLETE_STATIC
0252	03-protocol-wire	3113	69a6c4d0d495e91f5a170dd5761454b80997241f	crates/horizon-protocol/src/packets/handshake.rs	COMPLETE_STATIC
0253	03-protocol-wire	7300	e39ce3dd3eb63f8402eed8e97d8fc92c4365b2a5	crates/horizon-protocol/src/packets/login.rs	COMPLETE_STATIC
0254	03-protocol-wire	6044	99b69fcc1db6a041b18257f642edec3af94fa6aa	crates/horizon-protocol/src/packets/mod.rs	COMPLETE_STATIC
0255	03-protocol-wire	148503	9b43f818bf4a1e3c86efc853655f9b441b176912	crates/horizon-protocol/src/packets/play.rs	COMPLETE_STATIC
0256	03-protocol-wire	1438	b4ec4c5ae81ad9ec4c621a472c3c86c6401bc08f	crates/horizon-protocol/src/packets/status.rs	COMPLETE_STATIC
0257	03-protocol-wire	30484	460d61cb019f10de5d39d0c51b0897e7084a8f99	crates/horizon-protocol/src/registry.rs	COMPLETE_STATIC
0258	04-world-state	13671	4da45b341f1b9117949c3e648e1d5e682bb6e0da	crates/horizon-world/src/block_collision.rs	COMPLETE_STATIC
0259	04-world-state	8815	15d59ea4ed05ede05f0bbf5b2442a5ffa4d3dcf1	crates/horizon-world/src/block_properties.rs	COMPLETE_STATIC
0260	04-world-state	14206	56e959ca0464f4ff660da8dbe7ff6a29522dbe53	crates/horizon-world/src/block_state_properties.rs	COMPLETE_STATIC
0261	04-world-state	54891	b7e05cc524d90f4672d71748f9d545ec16ac15f7	crates/horizon-world/src/chunk.rs	COMPLETE_STATIC
0262	04-world-state	3306	d74fbd11224b82e6fa60bb99dd5cd16424c99685	crates/horizon-world/src/chunk_status.rs	COMPLETE_STATIC
0263	04-world-state	20413	216bf6b4c370f908783ec136ed8d1bfdffd74a41	crates/horizon-world/src/level/classes.rs	COMPLETE_STATIC
0264	04-world-state	41643	d63b41f63ce55ee9182cfd11c2aabd8c402e3c46	crates/horizon-world/src/level/data.rs	COMPLETE_STATIC
0265	04-world-state	42672	7c6a00c1a3e81f930a13878d44244490abe784b7	crates/horizon-world/src/level/fluids.rs	COMPLETE_STATIC
0266	04-world-state	83722	66cf6707c5d0b9dca6ac35cc604f4c858f17e060	crates/horizon-world/src/level/mod.rs	COMPLETE_STATIC
0267	04-world-state	42448	714d576ee0c6d7a70cc3d9c2ffe670ba9d4057fd	crates/horizon-world/src/level/pistons.rs	COMPLETE_STATIC
0268	04-world-state	76468	25f151f0f3340af85620121c602d6285ef5d3d47	crates/horizon-world/src/level/place.rs	COMPLETE_STATIC
0269	04-world-state	18260	5b09b202a930643121e57efdf22d31d0b54b5877	crates/horizon-world/src/level/query.rs	COMPLETE_STATIC
0270	04-world-state	13403	8d2544953e51ed2db08fcf0d2ea44925050e6972	crates/horizon-world/src/level/states.rs	COMPLETE_STATIC
0271	04-world-state	91560	ae8eb0d07ad99838c2f269c8aef3395a4587add7	crates/horizon-world/src/level/tick.rs	COMPLETE_STATIC
0272	04-world-state	27160	3a1bc4be1a4c640ae0d59b50265e42e0383fde98	crates/horizon-world/src/level/update.rs	COMPLETE_STATIC
0273	04-world-state	5428	8fd0d1c59864e913a5badb1becd8a868642b23bb	crates/horizon-world/src/level/weather.rs	COMPLETE_STATIC
0274	04-world-state	3746	70f73e7bd3ef94ae965f2bbba3a76b22372511f3	crates/horizon-world/src/lib.rs	COMPLETE_STATIC
0275	04-world-state	7972	90de49cdf3b40db325bcab12aaa205d5a1661651	crates/horizon-world/src/main.rs	COMPLETE_STATIC
0276	04-world-state	24992	9ad697be3d21b072c722faff5036d024904341db	crates/horizon-world/src/registry.rs	COMPLETE_STATIC
0277	04-world-state	997	1d434643f43d5a62138985da269cff2c62f2a260	crates/horizon-world/src/registry/data.rs	COMPLETE_STATIC
0278	04-world-state	4128	834d1f205cb922bfa379f7168f64d270ce947d6d	crates/horizon-world/src/registry/json.rs	COMPLETE_STATIC
0279	04-world-state	10063	d36608dac69c766c345dd2668e8b462c99d1cc32	crates/horizon-world/src/worldgen.rs	COMPLETE_STATIC
0280	04-world-state	5105	7847d679ba15de8d304d08213fc3a15fa8414598	crates/horizon-world/src/worldgen/biome.rs	COMPLETE_STATIC
0281	04-world-state	3202	8120b5d58d2a593985fa778347282a1e7312c793	crates/horizon-world/src/worldgen/biome_source.rs	COMPLETE_STATIC
0282	04-world-state	183731	f26aa10831841ca71af27cd33997209ac2337a80	crates/horizon-world/src/worldgen/generator.rs	COMPLETE_STATIC
0283	05-items-assets	25762	8aaa29e2d75be965fdfdd247e8e64c87bd2936ea	crates/horizon-assets/src/bake.rs	COMPLETE_STATIC
0284	05-items-assets	9862	1e0c304a52a178dde34579a77b9f7562c834bd3a	crates/horizon-assets/src/blockstate.rs	COMPLETE_STATIC
0285	05-items-assets	82104	6a68b2559b579bbbe760b6a2fe6437fbb7930381	crates/horizon-assets/src/item_model.rs	COMPLETE_STATIC
0286	05-items-assets	386	387bc1beefb56d804e2f425c78dbacd02b1e7d1b	crates/horizon-assets/src/lib.rs	COMPLETE_STATIC
0287	05-items-assets	24388	214548b03cc537a6c56f3fe53b91b24620f79187	crates/horizon-assets/src/model.rs	COMPLETE_STATIC
0288	05-items-assets	1937	57143f57cc10f92823b73ec9988568b1af64a6fe	crates/horizon-assets/src/model_loaders.rs	COMPLETE_STATIC
0289	05-items-assets	36889	9cd763548a33966853ef824ff862c71a383e9f57	crates/horizon-assets/src/resolve.rs	COMPLETE_STATIC
0290	05-items-assets	38376	1be6c0ac97b38a75fc04eb616c7b660dda7c314e	crates/horizon-assets/src/resource_source.rs	COMPLETE_STATIC
0291	05-items-assets	36859	9606bb5f47b93d2c38f1d30dc76cc3be01d96401	crates/horizon-assets/src/zip.rs	COMPLETE_STATIC
0292	05-items-assets	25895	f0bf529d89a3053d345aaffbda681f1ef5478f30	crates/horizon-items/src/blocks.rs	COMPLETE_STATIC
0293	05-items-assets	90597	49ce5a98c285dc0c280f1d427399483ea5e1ccc8	crates/horizon-items/src/enchant.rs	COMPLETE_STATIC
0294	05-items-assets	4868	3288b3f31a1d4a51ee68486a052c9460172ef01c	crates/horizon-items/src/equipment.rs	COMPLETE_STATIC
0295	05-items-assets	151996	4bee9de8889eafb98f5c41aad39b4fbfac4f06b9	crates/horizon-items/src/item_data.rs	COMPLETE_STATIC
0296	05-items-assets	5191	ec7cbedccb63490faaeb55d9b3f4970bb372d1c8	crates/horizon-items/src/item_data/component_values.rs	COMPLETE_STATIC
0297	05-items-assets	22216	57e9f69e1f1e162d538d3361db6fee7a6ea7e773	crates/horizon-items/src/item_nbt.rs	COMPLETE_STATIC
0298	05-items-assets	205636	be6785da0db9e0b3e9713cf9b8f784cec8390827	crates/horizon-items/src/items.rs	COMPLETE_STATIC
0299	05-items-assets	889	69875701063e85e0ab495603fae04f2f22828b9c	crates/horizon-items/src/lib.rs	COMPLETE_STATIC
0300	05-items-assets	9539	59720d750f4a515231b721046c1a29b644b8fd76	crates/horizon-items/src/mining.rs	COMPLETE_STATIC
0301	01-client-core	929	2e24857763a6d03586d11a97c54bdfb050f17921	crates/horizon-client-core/examples/nbt_path_reader_probe.rs	COMPLETE_STATIC
0302	01-client-core	45685	538f67adf124ae16f549f27f650b9f0b6d84700d	crates/horizon-client-core/src/block_entity_nbt.rs	COMPLETE_STATIC
0303	01-client-core	12368	edc386b0d00e89f6aae532e2e3e02715c0222e8d	crates/horizon-client-core/src/block_entity_types.rs	COMPLETE_STATIC
0304	01-client-core	7724	f5d8031bdd7d902eb41105341600d54b3ab4f87d	crates/horizon-client-core/src/bossbar.rs	COMPLETE_STATIC
0305	01-client-core	58862	ed3569e607ba058c951ba90d00a669fb89454202	crates/horizon-client-core/src/component.rs	COMPLETE_STATIC
0306	01-client-core	8555	05e12af79bdad68c2939d99026d08b49078ea00a	crates/horizon-client-core/src/fastutil_order.rs	COMPLETE_STATIC
0307	01-client-core	31267	fcfe79b7670f2fb805a49f02550e6a6410f9571a	crates/horizon-client-core/src/gamerules.rs	COMPLETE_STATIC
0308	01-client-core	1351	a2fe1cd1327223aada1f4a3afced8e0b037c0963	crates/horizon-client-core/src/identifier.rs	COMPLETE_STATIC
0309	01-client-core	10942	04631ad2c2cc52f0bd64144a1754bda7ed80883b	crates/horizon-client-core/src/key_display.rs	COMPLETE_STATIC
0310	01-client-core	59164	7b24fd84906140aa560971673804a26bf23ac660	crates/horizon-client-core/src/lang.rs	COMPLETE_STATIC
0311	01-client-core	915	fe29bd4011962217e326cd64df320479a71f0c94	crates/horizon-client-core/src/lib.rs	COMPLETE_STATIC
0312	01-client-core	38970	a120b47234920d316562aa3596dd36774cf5149a	crates/horizon-client-core/src/nbt_path.rs	COMPLETE_STATIC
0313	01-client-core	1056	3cafe957300843abbf5d964b4da48a4a18a3a98b	crates/horizon-client-core/src/nbt_value.rs	COMPLETE_STATIC
0314	01-client-core	8687	6d5ba7b8befd571f8e0b1a2ca7ede39323ee9cbb	crates/horizon-client-core/src/particle_type.rs	COMPLETE_STATIC
0315	01-client-core	4735	0ddd3b826195dd440f066271b88c96804ced2cc5	crates/horizon-client-core/src/pattern.rs	COMPLETE_STATIC
0316	01-client-core	15805	403759b53feb7517360a470672df49d6ec74c86c	crates/horizon-client-core/src/potions.rs	COMPLETE_STATIC
0317	01-client-core	17021	52e1d3d815953cfbc43da4c9025a004ecc58cef9	crates/horizon-client-core/src/registries.rs	COMPLETE_STATIC
0318	01-client-core	59645	ce6ff504baa7537fff8053e4aebcbdb0a7fabbd1	crates/horizon-client-core/src/scoreboard.rs	COMPLETE_STATIC
0319	01-client-core	19495	e9e764afc63bc0e60372ae945eb9b4984663a69d	crates/horizon-client-core/src/snbt.rs	COMPLETE_STATIC
0320	01-client-core	243	d181d6ac5aae9abd6bcbc519cc4ac03bdb622a4e	crates/horizon-client-core/src/sound_source.rs	COMPLETE_STATIC
0321	01-client-core	586	06adb7385c46a3bd904c59b29f680ce634c448ac	crates/horizon-client-core/src/suggestion.rs	COMPLETE_STATIC
0322	01-client-core	74503	012abb1e3b51363f72d68f0ab81530ad7f90f0ff	crates/horizon-client-core/src/text.rs	COMPLETE_STATIC
0323	01-client-core	1766	a91b5e38f8fd699a95b0b102be01abdfae0a9167	crates/horizon-client-core/src/uuid.rs	COMPLETE_STATIC
0324	01-client-core	899	34a6d0fa4a2d9c14e87b15b28143018ab00524fa	crates/horizon-client-core/src/who.rs	COMPLETE_STATIC
0325	02-client-input	6480	ea178ce7b8c5bfb56a9b37039f00f1c3d19bfa67	crates/horizon-client-input/src/actions.rs	COMPLETE_STATIC
0326	02-client-input	19294	ba9d4e9aef6e6a2fe498f2907821d8855cc666ba	crates/horizon-client-input/src/clipboard.rs	COMPLETE_STATIC
0327	02-client-input	108858	4479590a22e37c57296a5358578d8b00058764f5	crates/horizon-client-input/src/gamepad.rs	COMPLETE_STATIC
0328	02-client-input	14149	19ead0c4efcfdb82572eca8cea60916eac1dbf4b	crates/horizon-client-input/src/gamepad/radial_file.rs	COMPLETE_STATIC
0329	02-client-input	35926	5ac3a5a8c89d4bb8b93b1653dee70f4a3427c92c	crates/horizon-client-input/src/gameplay_guide.rs	COMPLETE_STATIC
0330	02-client-input	6220	ce77d3f21c9ff53fd336bf86e5b5681214751e91	crates/horizon-client-input/src/held.rs	COMPLETE_STATIC
0331	02-client-input	5349	24dc84c50a2abe43ef0391c3f649c191ef2a7233	crates/horizon-client-input/src/input_mode.rs	COMPLETE_STATIC
0332	02-client-input	5723	a04bd214f0fbc5d669c70dc108ad55ba1160b57f	crates/horizon-client-input/src/input_queue.rs	COMPLETE_STATIC
0333	02-client-input	677	a9a7b7d8c99b74025e078e37013954829bbc2869	crates/horizon-client-input/src/input_source.rs	COMPLETE_STATIC
0334	02-client-input	14979	de6274d3f4386687deee68a0e116814e55065d0d	crates/horizon-client-input/src/interaction_input.rs	COMPLETE_STATIC
0335	02-client-input	9297	c6ba9d634bf247c73ba80a5e8f11b23a2c0b7599	crates/horizon-client-input/src/key_names.rs	COMPLETE_STATIC
0336	02-client-input	33891	d9e0553e1848ac90a2bef6044716f2a00ff5010b	crates/horizon-client-input/src/keybinds.rs	COMPLETE_STATIC
0337	02-client-input	24122	fd10c0a824868b7cf78625f02111cfd6c06c9fcd	crates/horizon-client-input/src/keymapping.rs	COMPLETE_STATIC
0338	02-client-input	625	1795ad2c53ef376c1995b45ed348784636bdd563	crates/horizon-client-input/src/lib.rs	COMPLETE_STATIC
0339	02-client-input	8020	f5e183660f04ceabc63923e5c4ddcfa5f0daae65	crates/horizon-client-input/src/modifiers.rs	COMPLETE_STATIC
0340	02-client-input	19239	7e60b81c16afed63139f36ec416bd1a4f0791c57	crates/horizon-client-input/src/mouse.rs	COMPLETE_STATIC
0341	02-client-input	84510	c68fa1e383b46be293aa1619e3c09dc19b73a567	crates/horizon-client-input/src/radial.rs	COMPLETE_STATIC
0342	02-client-input	7283	45e3683a31d908c03276949640410f6727881986	crates/horizon-client-input/src/snap.rs	COMPLETE_STATIC
0343	02-client-input	39151	71da85ed9dc98e6c6aff2f82283976c0509bd0ad	crates/horizon-client-input/src/window.rs	COMPLETE_STATIC
0344	03-mobile-controls	117638	e98a45bc185f816bb5fd47931d8550dd8588b660	crates/horizon-client-render/src/android_controls.rs	COMPLETE_STATIC
0345	03-mobile-controls	25723	e86488805a617125dcfc16567684c2ecedce7d68	crates/horizon-client-render/src/android_controls/custom.rs	COMPLETE_STATIC
0346	03-mobile-controls	37427	28b5c4a4b7565248a3b0b0ded6c6695cd502578b	crates/horizon-client-render/src/android_controls/editor.rs	COMPLETE_STATIC
0347	03-mobile-controls	93819	a11c2507201917d5febbe7b8deac8b1cde13df82	crates/horizon-client-render/src/android_controls/layout.rs	COMPLETE_STATIC
0348	03-mobile-controls	12967	8ede578e1807cdfda5ac965050572936d6f2e6c7	crates/horizon-client-render/src/android_gamepad.rs	COMPLETE_STATIC
0349	03-mobile-controls	45498	1ee711e6acb9fa963f58d8f42cfdf7e8a6950b7a	crates/horizon-client-render/src/controller_ui.rs	COMPLETE_STATIC
0350	03-mobile-controls	256721	e67abc4fdce2aba0eac9321d3bb1d2b5f37a3915	crates/horizon-client-render/src/hud.rs	COMPLETE_STATIC
0351	03-mobile-controls	30759	314ff99691c9571cf0c006b0523083bcfdecee58	crates/horizon-client-render/src/hud_layout.rs	COMPLETE_STATIC
0352	03-mobile-controls	18085	fe35f5f20aae885c0cc33d186f302e36ac20bf70	crates/horizon-client-render/src/keypad.rs	COMPLETE_STATIC
0353	03-mobile-controls	1465	25a7e2586566091a5a70ef2c11fa01902036c3be	crates/horizon-client-render/src/pad_cursor.rs	COMPLETE_STATIC
0354	03-mobile-controls	24746	e79c734e7c4531c5876332884139c619c0de7fd2	crates/horizon-client-render/src/pad_glyph.rs	COMPLETE_STATIC
0355	03-mobile-controls	33891	527799ab95a7d7fce9f7e31425949b580b359834	crates/horizon-client-render/src/radial_editor.rs	COMPLETE_STATIC
0356	03-mobile-controls	66893	e46d16162adc8290f1b37234d9323b0ea401a1ee	crates/horizon-client-render/src/radial_overlay.rs	COMPLETE_STATIC
0357	03-mobile-controls	23471	b38a955a6118d76ca284c411b23e4f26dd84cc79	crates/horizon-client-render/src/touch.rs	COMPLETE_STATIC
0358	03-mobile-controls	54150	41cf22b36738bde1dff135359864222cdb87499f	crates/horizon-client-render/src/widgets.rs	COMPLETE_STATIC
0359	04-world-render-path	49424	45bac78b7738b1169dc68071bc0cd7874e9a6da3	crates/horizon-client-render/src/camera.rs	COMPLETE_STATIC
0360	04-world-render-path	58503	ff1884628868f75e26c1be79189c70f89411b6e9	crates/horizon-client-render/src/chunk.rs	COMPLETE_STATIC
0361	04-world-render-path	28871	39a5c6a2804c55d9cad8ec83f6585a807c945709	crates/horizon-client-render/src/chunk_map.rs	COMPLETE_STATIC
0362	04-world-render-path	34276	5f13ef068e128eb98dcc8af418494f95e18bf1c7	crates/horizon-client-render/src/level_loading.rs	COMPLETE_STATIC
0363	04-world-render-path	113598	265bc03bb00f681e46c8633485cf3024596ecacf	crates/horizon-client-render/src/light.rs	COMPLETE_STATIC
0364	04-world-render-path	119520	9c87aecdaed8b44b4f7e5f913294019a64f7a120	crates/horizon-client-render/src/mesher.rs	COMPLETE_STATIC
0365	04-world-render-path	3003	92febc8a5669ee94473c8f30ab65fd9f0376dc88	crates/horizon-client-render/src/render_geometry.rs	COMPLETE_STATIC
0366	04-world-render-path	3164	a9c24d8ca7575d5949c41cc34e21e9861f59b9fe	crates/horizon-client-render/src/render_slots.rs	COMPLETE_STATIC
0367	04-world-render-path	29739	b76639c3741537e98a04b5e4bf30b0bb2ba6d4ea	crates/horizon-client-render/src/render_views.rs	COMPLETE_STATIC
0368	04-world-render-path	4933	7a0e2e52894383644164a9acacdaf39ac867de08	crates/horizon-client-render/src/section_mask.rs	COMPLETE_STATIC
0369	04-world-render-path	37158	f7e03b61580f4396472457943f32cb85adcc63a1	crates/horizon-client-render/src/server_terrain.rs	COMPLETE_STATIC
0370	04-world-render-path	7906	c7c9b1b60edcb72b4a76ed8ce06447cede76d019	crates/horizon-client-render/src/terrain_model.rs	COMPLETE_STATIC
0371	04-world-render-path	5188	8106b3882de30fa2981d4cf33209892b3b3b6cf7	crates/horizon-client-render/src/terrain_model_tests.rs	COMPLETE_STATIC
0372	04-world-render-path	41640	d0d31dfc472e945aad830c08b0a06084faadab06	crates/horizon-client-render/src/world.rs	COMPLETE_STATIC
0373	04-world-render-path	9236	12991b4723a6b65529bc2aff32b56105e7861532	crates/horizon-client-render/src/worldborder.rs	COMPLETE_STATIC
0374	05-gpu-render-pipeline	705292	44fd07903050220730a8476fb9cefe9409e78507	crates/horizon-client-render/src/gfx.rs	COMPLETE_STATIC
0375	05-gpu-render-pipeline	79863	9105b196835ca06478ebbf5a2bf66f4d25f78433	crates/horizon-client-render/src/gfx/arena.rs	COMPLETE_STATIC
0376	05-gpu-render-pipeline	1207	9cf23efc17475dcd81472d7d77a02d60116b4143	crates/horizon-client-render/src/gfx/binding_cache.rs	COMPLETE_STATIC
0377	05-gpu-render-pipeline	16834	e9a794bc88d9aa557bf77304baffb3f06d42c288	crates/horizon-client-render/src/gfx/boot.rs	COMPLETE_STATIC
0378	05-gpu-render-pipeline	8218	e3b929d48f08001b292ab048f0e42ce1eef403ac	crates/horizon-client-render/src/gfx/compositor.rs	COMPLETE_STATIC
0379	05-gpu-render-pipeline	32773	d23f756605d73dd6d53179d2e5f96f7d9a0e6b82	crates/horizon-client-render/src/gfx/cull.rs	COMPLETE_STATIC
0380	05-gpu-render-pipeline	67859	65368c2d859bd26c1c28f21c41b178e493a4d57a	crates/horizon-client-render/src/gfx/flat.rs	COMPLETE_STATIC
0381	05-gpu-render-pipeline	2836	f519900ed17d68c88866c2d48da95f6072a4b35e	crates/horizon-client-render/src/gfx/frame_policy.rs	COMPLETE_STATIC
0382	05-gpu-render-pipeline	11475	1fe649c045ef8174eed36bfafc0d4e397afa7708	crates/horizon-client-render/src/gfx/frustum.rs	COMPLETE_STATIC
0383	05-gpu-render-pipeline	5504	38a560088ce5fded1b5d99b416646a70bc39f63b	crates/horizon-client-render/src/gfx/in_flight.rs	COMPLETE_STATIC
0384	05-gpu-render-pipeline	32761	d66c45b731f3c79275e57aa631e389469c9f4f8c	crates/horizon-client-render/src/gfx/output.rs	COMPLETE_STATIC
0385	05-gpu-render-pipeline	38018	5b9ada05594556aad54d1214b9913e176d4e5b6f	crates/horizon-client-render/src/gfx/output_apply.rs	COMPLETE_STATIC
0386	05-gpu-render-pipeline	19102	48b48c3e3fd794a5501e390c078e3f3f4476598d	crates/horizon-client-render/src/gfx/readback.rs	COMPLETE_STATIC
0387	05-gpu-render-pipeline	40720	91e78f980b95824647c900f0aae8f3ce88963f03	crates/horizon-client-render/src/gfx/resident.rs	COMPLETE_STATIC
0388	05-gpu-render-pipeline	9651	dc606d668bfd97e7e5e71dd64a51aaa981d52a1c	crates/horizon-client-render/src/gfx/reuse.rs	COMPLETE_STATIC
0389	05-gpu-render-pipeline	7871	1ab9ee737e02a10b9a05c31be4ba63a4ca94d745	crates/horizon-client-render/src/gfx/solid_paths.rs	COMPLETE_STATIC
0390	05-gpu-render-pipeline	9339	fce6c300752cbdf9bf4bf6c57e8749d82116cbcd	crates/horizon-client-render/src/gfx/submit.rs	COMPLETE_STATIC
0391	05-gpu-render-pipeline	13181	d3eed158650d1c2fe1695001f296e301c1bdb43a	crates/horizon-client-render/src/gfx/surface_setup.rs	COMPLETE_STATIC
0392	05-gpu-render-pipeline	2940	72695de8eda098827529535c4140f3c7982321ea	crates/horizon-client-render/src/gfx/terrain_model.rs	COMPLETE_STATIC
0393	05-gpu-render-pipeline	5616	d61979c588320162fdcc21bb679dddddc9882075	crates/horizon-client-render/src/gfx/terrain_source.rs	COMPLETE_STATIC
0394	05-gpu-render-pipeline	15670	66a79065f8a4d6a03621daeeb98c92e62790cc2e	crates/horizon-client-render/src/gfx/upload.rs	COMPLETE_STATIC
0395	05-gpu-render-pipeline	6060	a62b1b9092ee13b79ef365ceca92d90254841a78	crates/horizon-client-render/src/gfx/view.rs	COMPLETE_STATIC
0396	05-gpu-render-pipeline	12640	53c67deb237a40a892911e08de973d2d2b6d5a62	crates/horizon-client-render/src/gfx/view_sections.rs	COMPLETE_STATIC
0397	05-gpu-render-pipeline	38458	cb41fd441bb8c480b17bccc7638adfb2d9f5b948	crates/horizon-client-render/src/gfx/world_primitives.rs	COMPLETE_STATIC
0398	05-gpu-render-pipeline	22404	0c04a9b033bff4943d0d126388f81922d3069901	crates/horizon-client-render/src/gfx/world_views.rs	COMPLETE_STATIC
0399	05-gpu-render-pipeline	22454	2113887c5b3f3928fd09e9fd50ec20f73013db5c	crates/horizon-client-render/src/gpu_drivers.rs	COMPLETE_STATIC
0400	05-gpu-render-pipeline	95785	481f8737a989126270fd84e6816e0efe6aea62b4	crates/horizon-client-render/src/graphics.rs	COMPLETE_STATIC
0401	01-gpu-render-core	3946	f533c275fdaff59dff18506f992edeb3486f6a73	crates/horizon-client-render/src/gfx/adreno.rs	COMPLETE_STATIC
0402	01-gpu-render-core	42550	2929a1a1e336c1afe658c5989eae8019dd33d56a	crates/horizon-client-render/src/gfx/animate.rs	COMPLETE_STATIC
0403	01-gpu-render-core	2023	8998a1aa1c69ad4ad428969f9b330ce2e9d17676	crates/horizon-client-render/src/gfx/animate.wgsl	COMPLETE_STATIC
0404	01-gpu-render-core	4917	ca64dcf0f78bbcd7aa52542aef51f706ff088b5d	crates/horizon-client-render/src/gfx/arena/source_tests.rs	COMPLETE_STATIC
0405	01-gpu-render-core	3324	411fd52218597aa9291b7ebc0dfe09738b2f1fd9	crates/horizon-client-render/src/gfx/block_entity_positions.rs	COMPLETE_STATIC
0406	01-gpu-render-core	8384	cac568d3c973725e37a65d5788d32843a3d842e8	crates/horizon-client-render/src/gfx/block_light.rs	COMPLETE_STATIC
0407	01-gpu-render-core	20985	c857236bb11b4f39eafd0c433dd42dc1869c11bb	crates/horizon-client-render/src/gfx/capture.rs	COMPLETE_STATIC
0408	01-gpu-render-core	6700	a83060332c4e2d452b7267fead735bab847cf47b	crates/horizon-client-render/src/gfx/census.rs	COMPLETE_STATIC
0409	01-gpu-render-core	21819	5ff4682f44693a6b3729e4a2b9276b0c11f6f11a	crates/horizon-client-render/src/gfx/core_lines.rs	COMPLETE_STATIC
0410	01-gpu-render-core	17869	9a02f62f06a0f8094ddc4254b17c54d4f051cfd1	crates/horizon-client-render/src/gfx/core_sky.rs	COMPLETE_STATIC
0411	01-gpu-render-core	11521	010566824cce842ce9a1ae7439bf59e022771f2d	crates/horizon-client-render/src/gfx/core_text.rs	COMPLETE_STATIC
0412	01-gpu-render-core	7826	68923fc3b8cb1cf5afae1fb1a8e07b07529a1482	crates/horizon-client-render/src/gfx/core_text/tests/mod.rs	COMPLETE_STATIC
0413	01-gpu-render-core	7570	e31ceeb3708abba2c739d3303d75b95b567eb16c	crates/horizon-client-render/src/gfx/crumbling_tests.rs	COMPLETE_STATIC
0414	01-gpu-render-core	5700	ccc6b6185c223960ab446e0e29ed47ed8f8dcda5	crates/horizon-client-render/src/gfx/cull.wgsl	COMPLETE_STATIC
0415	01-gpu-render-core	36268	f07f6c23ad8032211cbc17cce1ec38ac4bce882e	crates/horizon-client-render/src/gfx/custom_sky.rs	COMPLETE_STATIC
0416	01-gpu-render-core	3401	b6b291a13e97d35b1189d2c2c8792ac2420228f4	crates/horizon-client-render/src/gfx/custom_sky.wgsl	COMPLETE_STATIC
0417	01-gpu-render-core	27931	0104100c3d2950957b86baf8125deddf0b84ecbd	crates/horizon-client-render/src/gfx/displace.rs	COMPLETE_STATIC
0418	01-gpu-render-core	5249	65c61d1daf34b6110a202867741039e0fab98a3b	crates/horizon-client-render/src/gfx/dx12_compiler.rs	COMPLETE_STATIC
0419	01-gpu-render-core	2118	a6e6678c725746f9250cf6577b1879bedea49e07	crates/horizon-client-render/src/gfx/emissive_lookup.rs	COMPLETE_STATIC
0420	01-gpu-render-core	2996	d74e053df3cd380a2676a747e3bd4866aa225c4c	crates/horizon-client-render/src/gfx/end_sky.rs	COMPLETE_STATIC
0421	01-gpu-render-core	13401	65acbf515649d21665b6c56410c56e76d20a2271	crates/horizon-client-render/src/gfx/end_sky/tests.rs	COMPLETE_STATIC
0422	01-gpu-render-core	29344	adeced226f3def3b39055dbc3577f8353f2c983e	crates/horizon-client-render/src/gfx/entity_batch.rs	COMPLETE_STATIC
0423	01-gpu-render-core	13313	d7d8d805a47248e51d897aff17bde9cbd4bb7518	crates/horizon-client-render/src/gfx/entity_outline.rs	COMPLETE_STATIC
0424	01-gpu-render-core	2427	bd723f11eed7a844cceb6a1939929b1c6f61d9ff	crates/horizon-client-render/src/gfx/entity_outline.wgsl	COMPLETE_STATIC
0425	01-gpu-render-core	38285	7edaf55aa6d9d7e213c68676f0d388fac7c63723	crates/horizon-client-render/src/gfx/entity_pixel_test.rs	COMPLETE_STATIC
0426	01-gpu-render-core	30580	b3d359c5a47e8b37066b9c4910a5317bbfa06c9a	crates/horizon-client-render/src/gfx/entity_skin.rs	COMPLETE_STATIC
0427	01-gpu-render-core	5886	3fc7b99468840b0508604cb622af2e4663e4b66e	crates/horizon-client-render/src/gfx/entity_skin.wgsl	COMPLETE_STATIC
0428	01-gpu-render-core	2152	72271a47ccd3c47ac0630ca52cf74cff7600a225	crates/horizon-client-render/src/gfx/entity_source.rs	COMPLETE_STATIC
0429	01-gpu-render-core	7712	3f3deb67be25d792d6d341b29401f5373c141ecf	crates/horizon-client-render/src/gfx/external.rs	COMPLETE_STATIC
0430	01-gpu-render-core	2605	d722d7b9fc7bb4967047260b1a8d78c63003962f	crates/horizon-client-render/src/gfx/flatten.wgsl	COMPLETE_STATIC
0431	01-gpu-render-core	2686	bf93d64e6d3d2fddff33ec4114df762ae660ff2f	crates/horizon-client-render/src/gfx/fluid.rs	COMPLETE_STATIC
0432	01-gpu-render-core	21506	e205068e7a3f3985bb3dc777fc9e30110dc3dbe0	crates/horizon-client-render/src/gfx/frame_gen.rs	COMPLETE_STATIC
0433	01-gpu-render-core	34360	2cf5d9de5593e8599af94542e39d0cfab6724672	crates/horizon-client-render/src/gfx/frame_gen/interpolation.rs	COMPLETE_STATIC
0434	01-gpu-render-core	31593	6aa3cc60fbd79705583663a0e8c0ff12299b4211	crates/horizon-client-render/src/gfx/frame_gen/interpolation.wgsl	COMPLETE_STATIC
0435	01-gpu-render-core	12029	205c5d4c3e8126e843116b7746ec11cdf1d4a108	crates/horizon-client-render/src/gfx/frame_gen/motion.rs	COMPLETE_STATIC
0436	01-gpu-render-core	2434	300ffc470021120285eed695b6dd514ac2a941dd	crates/horizon-client-render/src/gfx/frame_gen/motion.wgsl	COMPLETE_STATIC
0437	01-gpu-render-core	27144	dca53ce70f4759a6bce9d463a62bdf84595be903	crates/horizon-client-render/src/gfx/frame_gen/optical_flow.rs	COMPLETE_STATIC
0438	01-gpu-render-core	21013	34ecccc8af97954b70711168efe8353dd82fc5ec	crates/horizon-client-render/src/gfx/frame_gen/optical_flow.wgsl	COMPLETE_STATIC
0439	01-gpu-render-core	5163	c031146411916009fc61356559eac6086b6aafe9	crates/horizon-client-render/src/gfx/frame_policy_tests.rs	COMPLETE_STATIC
0440	01-gpu-render-core	156596	4572ccf3f76a933ce5b9b19c33bcb6961620f7a6	crates/horizon-client-render/src/gfx/gpu_culling.rs	COMPLETE_STATIC
0441	01-gpu-render-core	20796	6f38a3663e001b6f858e3870268b51b2975f7b77	crates/horizon-client-render/src/gfx/gpu_culling.wgsl	COMPLETE_STATIC
0442	01-gpu-render-core	4009	ea5a629653f0bf1b1b06a1b037d9fc2d57775486	crates/horizon-client-render/src/gfx/gpu_occlusion.wgsl	COMPLETE_STATIC
0443	01-gpu-render-core	97652	e940fcb38d6f3b8272250314326c13f78689fd29	crates/horizon-client-render/src/gfx/hdr.rs	COMPLETE_STATIC
0444	01-gpu-render-core	13556	dbf09b699bcd6df60467dad5ed025cb691f7b753	crates/horizon-client-render/src/gfx/hdr_dither_tests.rs	COMPLETE_STATIC
0445	01-gpu-render-core	8003	5b4f3f5c00d0ffc6173b4df4717b9d2bea45412b	crates/horizon-client-render/src/gfx/hdr_icc.rs	COMPLETE_STATIC
0446	01-gpu-render-core	3091	05f3525bebbb1b6943743744c3ccf4ba3b75852c	crates/horizon-client-render/src/gfx/hdr_light_reference.txt	COMPLETE_STATIC
0447	01-gpu-render-core	2868	ec6aea4b2c11a3713dc51a610a2a9d840ccf773a	crates/horizon-client-render/src/gfx/hdr_start.rs	COMPLETE_STATIC
0448	01-gpu-render-core	8090	61c3aee02a0453cae2b33c66f55ee3704a489bfb	crates/horizon-client-render/src/gfx/hdr_stats.rs	COMPLETE_STATIC
0449	01-gpu-render-core	48312	a17269fdffe9a050095014294a87cddaf635151d	crates/horizon-client-render/src/gfx/hdr_written_tests.rs	COMPLETE_STATIC
0450	01-gpu-render-core	16405	5c49de7ba3cf39154b064f0ecdc2e2a2460ceb5a	crates/horizon-client-render/src/gfx/hud_coverage.rs	COMPLETE_STATIC
0451	01-gpu-render-core	9347	2b49db5cf8ec4cedf1351e9343bedbf66f9ef129	crates/horizon-client-render/src/gfx/inter_stage_tests.rs	COMPLETE_STATIC
0452	01-gpu-render-core	4042	59fe2ec2b5b4449f3c301abc1376ed69fee10eb4	crates/horizon-client-render/src/gfx/late_sky.rs	COMPLETE_STATIC
0453	01-gpu-render-core	22688	5c6e188694f9a43859e5dc823a79c0d1b9e59010	crates/horizon-client-render/src/gfx/late_sky/tests.rs	COMPLETE_STATIC
0454	01-gpu-render-core	8054	a5adab0464df24333d5cac749d78634c66e987f0	crates/horizon-client-render/src/gfx/lightning.rs	COMPLETE_STATIC
0455	01-gpu-render-core	29744	3b19283cad7e4cee99da6f1b48f87eeb4bfb6084	crates/horizon-client-render/src/gfx/lightning/tests/mod.rs	COMPLETE_STATIC
0456	01-gpu-render-core	2228	74af7b6645db908b1a4fd4c4806069a7cb3bc907	crates/horizon-client-render/src/gfx/linear_blend.rs	COMPLETE_STATIC
0457	01-gpu-render-core	16270	ebf3e6fd86e858a2c1899b993860091756fab8ce	crates/horizon-client-render/src/gfx/linear_blend_tests.rs	COMPLETE_STATIC
0458	01-gpu-render-core	23966	3e40988a621fadc5c3c164bd0f02677f6c82905f	crates/horizon-client-render/src/gfx/lod.rs	COMPLETE_STATIC
0459	01-gpu-render-core	33134	a9d99877ef5e597f7bd8ec23d298841fcd36cec4	crates/horizon-client-render/src/gfx/mod_pipelines.rs	COMPLETE_STATIC
0460	01-gpu-render-core	42319	0d08a4f04e865a1f0960bd47c817e054f9e84b01	crates/horizon-client-render/src/gfx/native_material.rs	COMPLETE_STATIC
0461	01-gpu-render-core	17628	8bb024e306628595efc6c48ef9f446b4c801e1e9	crates/horizon-client-render/src/gfx/native_pack.rs	COMPLETE_STATIC
0462	01-gpu-render-core	118441	53a3d8f177d4f8bc2813abb6fb3fd38de1a04283	crates/horizon-client-render/src/gfx/native_post.rs	COMPLETE_STATIC
0463	01-gpu-render-core	35564	aa86ad373b2a3be9f9d7b38a25fc104f3e5e5edb	crates/horizon-client-render/src/gfx/native_shadow.rs	COMPLETE_STATIC
0464	01-gpu-render-core	16024	6c47f13df8a5a96fc437310a74d8c5b05b7fc591	crates/horizon-client-render/src/gfx/native_sky.rs	COMPLETE_STATIC
0465	01-gpu-render-core	73088	c49e61fb4a7f660fe270437ca00d63c91590d026	crates/horizon-client-render/src/gfx/occlusion.rs	COMPLETE_STATIC
0466	01-gpu-render-core	2403	e7dd3bac7368dc40bc3e9851fa7b49b4b10ee8b0	crates/horizon-client-render/src/gfx/off_page.rs	COMPLETE_STATIC
0467	01-gpu-render-core	39783	8b5ef3249fcb18aceaa541e87af71835f4011214	crates/horizon-client-render/src/gfx/oit.rs	COMPLETE_STATIC
0468	01-gpu-render-core	10560	5dca66b19616b4c6dd6587ce31a9ab630079202a	crates/horizon-client-render/src/gfx/oit_features.rs	COMPLETE_STATIC
0469	01-gpu-render-core	54914	24e7525d9e99eb21a497287eb46f3f677e1df815	crates/horizon-client-render/src/gfx/pack_atlas.rs	COMPLETE_STATIC
0470	01-gpu-render-core	21650	db907ec7a86241eac4b40c65bdb2e0b88b8a87ce	crates/horizon-client-render/src/gfx/pack_atlas/fade_test.rs	COMPLETE_STATIC
0471	01-gpu-render-core	24668	3ef22af2057e67bb584fb1beea06d61fb3025de3	crates/horizon-client-render/src/gfx/pack_atlas/midpoint_test.rs	COMPLETE_STATIC
0472	01-gpu-render-core	16765	e74fe9b458deb41c17c6d41a42dfe1690c2f249f	crates/horizon-client-render/src/gfx/pack_atlas/source_ownership_test.rs	COMPLETE_STATIC
0473	01-gpu-render-core	6095	333b0a7238d2fa9601d14639c94d660e1ae9d240	crates/horizon-client-render/src/gfx/pack_atlas/stitch.rs	COMPLETE_STATIC
0474	01-gpu-render-core	19362	b498b273ba083a98cf9e26d952eb0bab62b4ad94	crates/horizon-client-render/src/gfx/pack_center_depth.rs	COMPLETE_STATIC
0475	01-gpu-render-core	3967	583dc6a711e00ee6588b04506a9b38f430fba69f	crates/horizon-client-render/src/gfx/pack_draw.rs	COMPLETE_STATIC
0476	01-gpu-render-core	72393	40facb393acc23f77496efe91cb45f788226f1a1	crates/horizon-client-render/src/gfx/pack_entities.rs	COMPLETE_STATIC
0477	01-gpu-render-core	1712	b802d3c741628207b25a47b95529ec3a87f68733	crates/horizon-client-render/src/gfx/pack_entities/material_route_tests.rs	COMPLETE_STATIC
0478	01-gpu-render-core	14068	5449c2a7d7195fe630cac76d5cfad5e340bacfc7	crates/horizon-client-render/src/gfx/pack_hand.rs	COMPLETE_STATIC
0479	01-gpu-render-core	24199	40754638456ad07d6000eb3b7767b1391ff33891	crates/horizon-client-render/src/gfx/pack_images.rs	COMPLETE_STATIC
0480	01-gpu-render-core	3480	be1d0e0bac31c7df25482484687149a071a78e13	crates/horizon-client-render/src/gfx/pack_lines.rs	COMPLETE_STATIC
0481	01-gpu-render-core	11371	2082fc5146e1885316c45b8006225b2bff163ace	crates/horizon-client-render/src/gfx/pack_material_tests.rs	COMPLETE_STATIC
0482	01-gpu-render-core	7909	62420d549f19679bf1f39e432879924bf6044fec	crates/horizon-client-render/src/gfx/pack_paged_maps_tests.rs	COMPLETE_STATIC
0483	01-gpu-render-core	270907	b6b455949e7f3f65f75fe1c3a6212d2ac209caeb	crates/horizon-client-render/src/gfx/pack_post.rs	COMPLETE_STATIC
0484	01-gpu-render-core	3748	0f7d4221a7c7b38702417392bdbbeb8a421d9c36	crates/horizon-client-render/src/gfx/pack_post.wgsl	COMPLETE_STATIC
0485	01-gpu-render-core	4103	53dccfdab67306b713cc9ddbf0ba1b52ffb59de9	crates/horizon-client-render/src/gfx/pack_post/atlas_mip_tests.rs	COMPLETE_STATIC
0486	01-gpu-render-core	3513	d9293142548e139d653a417550d04cabc55fee21	crates/horizon-client-render/src/gfx/pack_post/atlas_name_post_tests.rs	COMPLETE_STATIC
0487	01-gpu-render-core	3555	8ca74884eaf46f89b3d0806b01b125ceca539da6	crates/horizon-client-render/src/gfx/pack_post/celestial_blend_tests.rs	COMPLETE_STATIC
0488	01-gpu-render-core	5049	1256ff0a2c8fa702057d46d123e6fa6da865d2a8	crates/horizon-client-render/src/gfx/pack_post/clear_budget_tests.rs	COMPLETE_STATIC
0489	01-gpu-render-core	4824	7aadbe62008fa49c95cd812e60c792e4c4cddc99	crates/horizon-client-render/src/gfx/pack_post/clear_false_tests.rs	COMPLETE_STATIC
0490	01-gpu-render-core	2668	6a26f9f069938b8ca3f3c572ed5f29c2653a6b05	crates/horizon-client-render/src/gfx/pack_post/colortex_mip_blend_tests.rs	COMPLETE_STATIC
0491	01-gpu-render-core	2904	ae84e75fa657c25690df44074caf7cc24bbdd3d9	crates/horizon-client-render/src/gfx/pack_post/const_offset_tests.rs	COMPLETE_STATIC
0492	01-gpu-render-core	3416	553f7969535fba3b4a84e7b5b1c13bfdcd006915	crates/horizon-client-render/src/gfx/pack_post/custom_type_tests.rs	COMPLETE_STATIC
0493	01-gpu-render-core	11932	aa8f3cfdafa9ffa809961cbb67543a9d624bfbff	crates/horizon-client-render/src/gfx/pack_post/depth_copy_tests.rs	COMPLETE_STATIC
0494	01-gpu-render-core	32833	57ba10f2eb8a798a80df31ec285c955e000f9fb5	crates/horizon-client-render/src/gfx/pack_post/depth_test.rs	COMPLETE_STATIC
0495	01-gpu-render-core	20473	5252ea3588862f4e2461190efb8e05c12c5fdc7f	crates/horizon-client-render/src/gfx/pack_post/destination_tests.rs	COMPLETE_STATIC
0496	01-gpu-render-core	6575	4a95b67eb40bb8117809b958a8e2203bd33f1421	crates/horizon-client-render/src/gfx/pack_post/end_fan_tests.rs	COMPLETE_STATIC
0497	01-gpu-render-core	2728	6ef19a909c91ef29e464944d7aa9af7c1d4c0661	crates/horizon-client-render/src/gfx/pack_post/float_into_integer_tests.rs	COMPLETE_STATIC
0498	01-gpu-render-core	3147	f07e4647266800e8e9023221725a8f012a35cf3b	crates/horizon-client-render/src/gfx/pack_post/forced_flip_tests.rs	COMPLETE_STATIC
0499	01-gpu-render-core	4290	e3f4e72732a2a36dc159628b969891cd4d51bb56	crates/horizon-client-render/src/gfx/pack_post/full_outputs_tests.rs	COMPLETE_STATIC
0500	01-gpu-render-core	3451	16da0bf79099e40f357d12b545c68a1218945cb1	crates/horizon-client-render/src/gfx/pack_post/higher_shadowcolor_tests.rs	COMPLETE_STATIC
0501	01-client-integration	5300	a4eef3977de5a0edfe5c86e5655000957d35d95f	crates/horizon-client-render/src/android_runtime/tests/mod.rs	COMPLETE_STATIC
0502	01-client-integration	6418	561e7ecc213fbc437ef9014003bddf2ec0524229	crates/horizon-client-render/src/api_context.rs	COMPLETE_STATIC
0503	01-client-integration	1248	b3108231821f5268eb323f9c5ce4338884b91aec	crates/horizon-client-render/src/api_context/recipe_properties_tests.rs	COMPLETE_STATIC
0504	01-client-integration	28406	946d081b03fe9e180e7e870c2143478e8d5c8b10	crates/horizon-client-render/src/assets.rs	COMPLETE_STATIC
0505	01-client-integration	2970	80b9519cab457d17a05249c71e29230e20a0d59c	crates/horizon-client-render/src/assets_registry_tests.rs	COMPLETE_STATIC
0506	01-client-integration	27691	e69a840e136151d084f5954a91eed526defdf793	crates/horizon-client-render/src/atlas_sources.rs	COMPLETE_STATIC
0507	01-client-integration	138300	c1bea4717335c852a3008289534ae4ea91420126	crates/horizon-client-render/src/audio.rs	COMPLETE_STATIC
0508	01-client-integration	39783	6dcab552e2f7a368026f041d6e10f3fb674a60ab	crates/horizon-client-render/src/auth.rs	COMPLETE_STATIC
0509	01-client-integration	11620	c87da975cc24278937df73792e008c762c496ff8	crates/horizon-client-render/src/autotune.rs	COMPLETE_STATIC
0510	01-client-integration	15603	f915bb4bdb4ad706d3af39e1e8c80655ed84ee7e	crates/horizon-client-render/src/ban_notice.rs	COMPLETE_STATIC
0511	01-client-integration	12738	42f7d2154c94c10fe025851e430dcec685c57144	crates/horizon-client-render/src/bidi.rs	COMPLETE_STATIC
0512	01-client-integration	1594	74112027e3ec8b3efc363ab691149f6d1967d973	crates/horizon-client-render/src/bidi/sequence.rs	COMPLETE_STATIC
0513	01-client-integration	2075	2eb5aeaa148344f0ab5c4d4b4e3da383ca1d5481	crates/horizon-client-render/src/bidi/sequence_tests.rs	COMPLETE_STATIC
0514	01-client-integration	50218	8889d6f5b16c37525727ce85061420010303a871	crates/horizon-client-render/src/biome.rs	COMPLETE_STATIC
0515	01-client-integration	11617	57382c21a70209f1703c5c4466041c157a6a62bc	crates/horizon-client-render/src/block_edit.rs	COMPLETE_STATIC
0516	01-client-integration	54142	be9fe5481a46bb614c517cd3e162fd346acf2f02	crates/horizon-client-render/src/block_entities.rs	COMPLETE_STATIC
0517	01-client-integration	8492	084af68bcd570801c61a61533e38c1d328c70007	crates/horizon-client-render/src/block_entities/attachment_tests.rs	COMPLETE_STATIC
0518	01-client-integration	5963	9ef054373bb3cc9a70c7a1f8393a62df4f5b6182	crates/horizon-client-render/src/block_entities/carry.rs	COMPLETE_STATIC
0519	01-client-integration	5296	085aa49c53a0e51144c1bc8a471917bac45c9cdf	crates/horizon-client-render/src/block_entities/lease_tests.rs	COMPLETE_STATIC
0520	01-client-integration	2352	ed2a114fb139087f23f231d821850af661715b83	crates/horizon-client-render/src/block_entities/on_load_tests.rs	COMPLETE_STATIC
0521	01-client-integration	36288	2a4c0513697c32dab816ad92db2d56a27db9a517	crates/horizon-client-render/src/block_entity_anim.rs	COMPLETE_STATIC
0522	01-client-integration	26547	4a87143d10548cdd4ae69341f801260630737bc4	crates/horizon-client-render/src/block_entity_cem.rs	COMPLETE_STATIC
0523	01-client-integration	186713	d7fde20aa6a29132ad4c240c76bc9533d6e5b586	crates/horizon-client-render/src/block_entity_render.rs	COMPLETE_STATIC
0524	01-client-integration	52959	eeb319b97a912e1afeb74b55fc8d2dcdf3eda0ec	crates/horizon-client-render/src/block_entity_render_tests.rs	COMPLETE_STATIC
0525	01-client-integration	18026	90563d83fca1ae77227a7e812bb1beae4b4fc445	crates/horizon-client-render/src/block_sprites.rs	COMPLETE_STATIC
0526	01-client-integration	9946	fa3212e8350d6a05943e8349e82f899dd25cdfe9	crates/horizon-client-render/src/block_states.rs	COMPLETE_STATIC
0527	01-client-integration	81429	b1afc89211f67e214f2cd2884a56a73a593e4029	crates/horizon-client-render/src/bluemap.rs	COMPLETE_STATIC
0528	01-client-integration	15990	fc0390b8f7b0068db3531174e3f967733dfe6eb5	crates/horizon-client-render/src/bluemap_detect.rs	COMPLETE_STATIC
0529	01-client-integration	1217	d9d767a1d40002e28054a5da31b4f48da4af3792	crates/horizon-client-render/src/border.wgsl	COMPLETE_STATIC
0530	01-client-integration	9875	ff3e7c8b3b611ac76c21bfc26a52de2d8ead2794	crates/horizon-client-render/src/border_render.rs	COMPLETE_STATIC
0531	01-client-integration	7360	ba056ab17b993e350069807105b3c5a39bed2084	crates/horizon-client-render/src/breaking.rs	COMPLETE_STATIC
0532	01-client-integration	40672	3feaf1c4ceb61b81ba50e1c8d061d1bb09c8bd22	crates/horizon-client-render/src/brewing.rs	COMPLETE_STATIC
0533	01-client-integration	3040	1150992c354a4d059689a005d5768be712f7598d	crates/horizon-client-render/src/carrier_fences.rs	COMPLETE_STATIC
0534	01-client-integration	90227	a5644f897e01d2f1d900bbb94ae6bc282a21071b	crates/horizon-client-render/src/chat.rs	COMPLETE_STATIC
0535	01-client-integration	53041	de5a9a455910d72c7be456dff13d37fbd85b1df4	crates/horizon-client-render/src/chat_tests.rs	COMPLETE_STATIC
0536	01-client-integration	21863	0d534bf4fb14b7f2620c0dc86b8e6e3585b14ee3	crates/horizon-client-render/src/chunk/block_entity.rs	COMPLETE_STATIC
0537	01-client-integration	10252	104e3e666703197f93b6f8785d697ccc973e913d	crates/horizon-client-render/src/chunk/block_entity/mod_models.rs	COMPLETE_STATIC
0538	01-client-integration	31970	e208e8c8ff0f044b834e0b84a8521208417bf5ad	crates/horizon-client-render/src/cit.rs	COMPLETE_STATIC
0539	01-client-integration	12334	4fd382248f00f162b0ffececb35cc247e097ffdd	crates/horizon-client-render/src/cit_armor.rs	COMPLETE_STATIC
0540	01-client-integration	13538	557d6666c8828612e351a38fa7cdfd5c73915850	crates/horizon-client-render/src/cit_assets.rs	COMPLETE_STATIC
0541	01-client-integration	16139	2b88f647618d483e7ab301da81a409d0faef3956	crates/horizon-client-render/src/cit_glint.rs	COMPLETE_STATIC
0542	01-client-integration	5534	0c55e475b81fca89b18bfac98f76c5b096cc93de	crates/horizon-client-render/src/client_resources.rs	COMPLETE_STATIC
0543	01-client-integration	21158	af76ba8c6741e19816bf3718d188ceebc9482c27	crates/horizon-client-render/src/clouds.rs	COMPLETE_STATIC
0544	01-client-integration	48411	99416c267577ddb9385c46d7912e1aa637cbcfc5	crates/horizon-client-render/src/collisions.rs	COMPLETE_STATIC
0545	01-client-integration	9662	381bbdb55355feec2eb836405da8dd6f4ce1ce5c	crates/horizon-client-render/src/command_block.rs	COMPLETE_STATIC
0546	01-client-integration	54267	34603fa69d289687313d84a6dc483b4419fdb084	crates/horizon-client-render/src/connected.rs	COMPLETE_STATIC
0547	01-client-integration	46050	382a2754c4c97690b96b696148eb28c2a33f2f7e	crates/horizon-client-render/src/containers.rs	COMPLETE_STATIC
0548	01-client-integration	44061	31d6b9d5850881484dafcdca11e1187bae0447a2	crates/horizon-client-render/src/core_shader.rs	COMPLETE_STATIC
0549	01-client-integration	27882	5cedb1cf19ea4dab83e7b8d5ce9491a3efb7ac07	crates/horizon-client-render/src/core_shader/glsl_fixups.rs	COMPLETE_STATIC
0550	01-client-integration	15899	3f701307844c778c3e3e97aec1af3d289c35824c	crates/horizon-client-render/src/core_shader/glsl_fixups/tests/mod.rs	COMPLETE_STATIC
0551	01-client-integration	53469	a157fdb2892e65ccec466341311442ed65d718d4	crates/horizon-client-render/src/crash.rs	COMPLETE_STATIC
0552	01-client-integration	3318	382cf4bcecb0c098310cd75a2d2f99b05e45c9bf	crates/horizon-client-render/src/custom_sky.rs	COMPLETE_STATIC
0553	01-client-integration	89498	a483ca64f13cc0f32bee635ccb0e03196e37e333	crates/horizon-client-render/src/datapack.rs	COMPLETE_STATIC
0554	01-client-integration	6833	f906f6ee914b81b45ed122fa0d785edd1175439d	crates/horizon-client-render/src/datapack/slot_sources.rs	COMPLETE_STATIC
0555	01-client-integration	10740	60b7e0cae3826e8c54322f6044c3b4418b081257	crates/horizon-client-render/src/dimension_transition.rs	COMPLETE_STATIC
0556	01-client-integration	11830	840c029a74a7bb33cc9813b7fc8c08164aac4cf7	crates/horizon-client-render/src/dynamic_light.rs	COMPLETE_STATIC
0557	01-client-integration	8806	feaf80277340dc48e8ec72721e98a3897f083dc1	crates/horizon-client-render/src/dynamic_resolution.rs	COMPLETE_STATIC
0558	01-client-integration	37441	d85c8a77d963dafb920acd0c317269a65ac07eb8	crates/horizon-client-render/src/effects.rs	COMPLETE_STATIC
0559	01-client-integration	11334	febf2f5fb7a6b1d1a7a838493cd1d4038917913e	crates/horizon-client-render/src/elyby.rs	COMPLETE_STATIC
0560	01-client-integration	34281	1f235cc5db6361577548e551d29d4a455e1aea9a	crates/horizon-client-render/src/entity.wgsl	COMPLETE_STATIC
0561	01-client-integration	65242	69e5a99fcdf017abe6dab30da10d5729e3fec6ee	crates/horizon-client-render/src/environment.rs	COMPLETE_STATIC
0562	01-client-integration	4979	53204329d25b1f6501ec1ce38abda0944f1a6784	crates/horizon-client-render/src/environment/noise.rs	COMPLETE_STATIC
0563	01-client-integration	44970	e13406744826738d512cc590fecc244031709643	crates/horizon-client-render/src/extras.rs	COMPLETE_STATIC
0564	01-client-integration	21279	aac583cac88b64d887f61c2e7537425fa69444f2	crates/horizon-client-render/src/extras_ui.rs	COMPLETE_STATIC
0565	01-client-integration	190	a9062a352dbfb76d84f9ccb25936e4fa22002bf0	crates/horizon-client-render/src/fast_hash.rs	COMPLETE_STATIC
0566	01-client-integration	20695	ac572e79a2c6139539a94ff07ae85ed687d67e1f	crates/horizon-client-render/src/fluid_models.rs	COMPLETE_STATIC
0567	01-client-integration	8108	f4881cf571ea0694c6940560a02e2b012df1e5b9	crates/horizon-client-render/src/fluid_render.rs	COMPLETE_STATIC
0568	01-client-integration	34530	4aed707a9c51d5d0b8e4f5f444056c15af6c10df	crates/horizon-client-render/src/fog.rs	COMPLETE_STATIC
0569	01-client-integration	77805	87d94dee29732468c857013357e9beccb7c8bf65	crates/horizon-client-render/src/font.rs	COMPLETE_STATIC
0570	01-client-integration	25542	7ad30dfb22387ec9539e7911a9e2fb43e10fc300	crates/horizon-client-render/src/fusion.rs	COMPLETE_STATIC
0571	01-client-integration	4662	e93f42995d0ca6509266f432bd8eaf74997180a3	crates/horizon-client-render/src/gfx/pack_post/history_reset_tests.rs	COMPLETE_STATIC
0572	01-client-integration	3445	863bb824f795d758fa7460655b2df0d9cf796b58	crates/horizon-client-render/src/gfx/pack_post/image_formats.rs	COMPLETE_STATIC
0573	01-client-integration	4052	e1fb4007d460087d9813d5d549d507c10a300ea6	crates/horizon-client-render/src/gfx/pack_post/integer_colortex0_tests.rs	COMPLETE_STATIC
0574	01-client-integration	5666	972d679dea2219029e42e6aac01c3b68205ca5c8	crates/horizon-client-render/src/gfx/pack_post/material_route_tests.rs	COMPLETE_STATIC
0575	01-client-integration	3064	edf7ef1e74c8cebee9cd14ead9393b43adbe76de	crates/horizon-client-render/src/gfx/pack_post/mipmap_box_tests.rs	COMPLETE_STATIC
0576	01-client-integration	3843	6cb5e53ddfacfab9ffc71a502a1662e596d951fa	crates/horizon-client-render/src/gfx/pack_post/mixed_size_tests.rs	COMPLETE_STATIC
0577	01-client-integration	2322	c3e7c7b19b3c9d1b43f4c38cf888a4960108e9ea	crates/horizon-client-render/src/gfx/pack_post/noise_resolution_tests.rs	COMPLETE_STATIC
0578	01-client-integration	13076	417a4c1d5caccaf2537e56dda2ca1fdc0ac17816	crates/horizon-client-render/src/gfx/pack_post/packed.rs	COMPLETE_STATIC
0579	01-client-integration	4485	452e64ea1aa3d1e38279e5b5b4b0c9271c531e8f	crates/horizon-client-render/src/gfx/pack_post/packed_tests.rs	COMPLETE_STATIC
0580	01-client-integration	2376	b358bcfc520ce6773306dbb534c20a038c304ce7	crates/horizon-client-render/src/gfx/pack_post/r11f_image_tests.rs	COMPLETE_STATIC
0581	01-client-integration	4589	eeaeb172432b41c4626f088d076d0a6af24bad12	crates/horizon-client-render/src/gfx/pack_post/rgb_alpha_tests.rs	COMPLETE_STATIC
0582	01-client-integration	1908	aa049488627de3c7d41dc9dc5db9112d0fa07536	crates/horizon-client-render/src/gfx/pack_post/runtime_length_tests.rs	COMPLETE_STATIC
0583	01-client-integration	5004	12f86447a6355b999132169535f7fbc331b293bc	crates/horizon-client-render/src/gfx/pack_post/shadow_faces_tests.rs	COMPLETE_STATIC
0584	01-client-integration	4057	a4d96f401f129aa80b52a6ebb7b7a1fd5df0e703	crates/horizon-client-render/src/gfx/pack_post/single_side_tests.rs	COMPLETE_STATIC
0585	01-client-integration	7891	9a663d34e98f910e71fd72298b52c0fcece399af	crates/horizon-client-render/src/gfx/pack_post/sky_depth_tests.rs	COMPLETE_STATIC
0586	01-client-integration	3910	12e62f40911de318cdd5052292818f0f96325194	crates/horizon-client-render/src/gfx/pack_post/sky_disc_blend_tests.rs	COMPLETE_STATIC
0587	01-client-integration	4922	3432c5a1b9db650bf18bd2eb4779df0cbf896cf7	crates/horizon-client-render/src/gfx/pack_post/snorm_tests.rs	COMPLETE_STATIC
0588	01-client-integration	16204	bb7c8a13c5a6a652af5779af710965536a97a56e	crates/horizon-client-render/src/gfx/pack_post/terrain_parts_tests.rs	COMPLETE_STATIC
0589	01-client-integration	6909	7442b527d543627445693092882ee5f71465f490	crates/horizon-client-render/src/gfx/pack_post/translucent_color_tests.rs	COMPLETE_STATIC
0590	01-client-integration	3493	17daf8cd1a215faf2ce1f5a906ac2cca3440f3ef	crates/horizon-client-render/src/gfx/pack_post/trinary_tests.rs	COMPLETE_STATIC
0591	01-client-integration	2072	2be178922241c8994d7e93962d64e3d25af68888	crates/horizon-client-render/src/gfx/pack_post/undrawn_terrain_tests.rs	COMPLETE_STATIC
0592	01-client-integration	5210	63c4271b5c91f520adb2e6570173750261f5484f	crates/horizon-client-render/src/gfx/pack_post/unknown_sampler_terrain_tests.rs	COMPLETE_STATIC
0593	01-client-integration	10870	dc83349922481b7218c54e8e5bce4b61b3dbd8c9	crates/horizon-client-render/src/gfx/pack_post/weather_depth_tests.rs	COMPLETE_STATIC
0594	01-client-integration	2574	b3ce0c42c1fc76200e7e2a3f657b7fbfe0122256	crates/horizon-client-render/src/gfx/pack_post/work_group_fold_tests.rs	COMPLETE_STATIC
0595	01-client-integration	14602	4d795712b66c858d2c30974c5db6e6c38f9c1170	crates/horizon-client-render/src/gfx/pack_post/world_target_tests.rs	COMPLETE_STATIC
0596	01-client-integration	2570	d2304fc07503cb24ac25c3a6d0d3a89474efb816	crates/horizon-client-render/src/gfx/pack_post/wrong_type_uniform_tests.rs	COMPLETE_STATIC
0597	01-client-integration	10856	ea9db58ee7a93a8e61453358f365dc2d73b7f5aa	crates/horizon-client-render/src/gfx/pack_shadow.rs	COMPLETE_STATIC
0598	01-client-integration	15955	b63bb803c96479a6eac04a5479955398c3f4093d	crates/horizon-client-render/src/gfx/pack_sky.rs	COMPLETE_STATIC
0599	01-client-integration	15000	115c79c708ea4ca23fc0846c52cd9bb4f5c97df1	crates/horizon-client-render/src/gfx/pack_textures.rs	COMPLETE_STATIC
0600	01-client-integration	72375	6454bd24ab30c3d6d7a7a3476fb89cb97cfa4526	crates/horizon-client-render/src/gfx/pack_timing.rs	COMPLETE_STATIC
0601	01-client-integration	120213	a3fc6bd3c4d9bcdec701ce2c9156e526c65c033d	crates/horizon-client-render/src/gfx/pack_uniforms.rs	COMPLETE_STATIC
0602	01-client-integration	9032	c9f6e2c365b76ee0149a0e482bc7060dd19a35af	crates/horizon-client-render/src/gfx/pack_uniforms/ftransform_test.rs	COMPLETE_STATIC
0603	01-client-integration	10121	69d225293b936473ea69ef8d1337ab9dc0e85b02	crates/horizon-client-render/src/gfx/pack_weather.rs	COMPLETE_STATIC
0604	01-client-integration	7858	b7b04f14b804b1927e2a14f425c8ac94df3bc831	crates/horizon-client-render/src/gfx/page_runs.rs	COMPLETE_STATIC
0605	01-client-integration	27015	adf52c353585d0851aed616f341abaffa6d559f6	crates/horizon-client-render/src/gfx/panorama.rs	COMPLETE_STATIC
0606	01-client-integration	831	63502d0cdde9728e6d01d3f2df383f5d255eaf5b	crates/horizon-client-render/src/gfx/panorama.wgsl	COMPLETE_STATIC
0607	01-client-integration	6621	1108edb959ed630643897c3931c272bac0ff9c10	crates/horizon-client-render/src/gfx/pass_timing_api.rs	COMPLETE_STATIC
0608	01-client-integration	28412	28d3f3345ea9b6530002b7048c23b9ea589e1888	crates/horizon-client-render/src/gfx/prepared_model.rs	COMPLETE_STATIC
0609	01-client-integration	5988	c42e3da141d5ebe116a4e53b3d3b46ec9b4fede9	crates/horizon-client-render/src/gfx/ray_query.rs	COMPLETE_STATIC
0610	01-client-integration	20099	2935e91fd019ebfa8c7c1243f85f7aa8e4f9be34	crates/horizon-client-render/src/gfx/ray_scene.rs	COMPLETE_STATIC
0611	01-client-integration	18329	85df69325b3c668e85b754be1c117dcb08201c67	crates/horizon-client-render/src/gfx/rt.rs	COMPLETE_STATIC
0612	01-client-integration	16475	0b339acf44a9f49016517a7ecfaa10a151eb8d66	crates/horizon-client-render/src/gfx/screenshot.rs	COMPLETE_STATIC
0613	01-client-integration	9252	4de6820ceab4e2ce64c90fec0bc83d43c6f506b3	crates/horizon-client-render/src/gfx/screenshot_readback.rs	COMPLETE_STATIC
0614	01-client-integration	2684	f18ecb68824c5ece531d0800080a19226c7ba804	crates/horizon-client-render/src/gfx/section_fade.rs	COMPLETE_STATIC
0615	01-client-integration	28267	0773e101d9b1425ee800973e28a72d9dfb840c03	crates/horizon-client-render/src/gfx/solid_paths/tests.rs	COMPLETE_STATIC
0616	01-client-integration	7199	50bed31b356a4dbafe71684cb6659d946a98046a	crates/horizon-client-render/src/gfx/sprite_arrays_tests.rs	COMPLETE_STATIC
0617	01-client-integration	9873	78a984786af6b6251e9dff95491f99ed242556f4	crates/horizon-client-render/src/gfx/stars.rs	COMPLETE_STATIC
0618	01-client-integration	1479	777dc51b09ba1b257352fb9c699ea4d15a814d06	crates/horizon-client-render/src/gfx/stars.wgsl	COMPLETE_STATIC
0619	01-client-integration	10692	06aa39dbdadb132f05db10b3c2de7507f6cf183b	crates/horizon-client-render/src/gfx/sunrise_fan.rs	COMPLETE_STATIC
0620	01-client-integration	3272	a8c55fd2e2bc67883fe12f3b97f87ed30c8728cf	crates/horizon-client-render/src/gfx/terrain_gles.wgsl.inc	COMPLETE_STATIC
0621	01-client-integration	6403	fdbb9a41eeb5b7ecabe65e1211f2cf069b9cec2f	crates/horizon-client-render/src/gfx/test_gpu.rs	COMPLETE_STATIC
0622	01-client-integration	15423	d90cd826b8a65c6f27979e24b88169a9c1006a19	crates/horizon-client-render/src/gfx/timing.rs	COMPLETE_STATIC
0623	01-client-integration	5356	4c1ad66839147cd3d3f8824c0d5f5e053e38d534	crates/horizon-client-render/src/gfx/translucency.rs	COMPLETE_STATIC
0624	01-client-integration	10270	71da9ffcf1ace75f7418f06ca80c2d7b37447055	crates/horizon-client-render/src/gfx/view_frustum.rs	COMPLETE_STATIC
0625	01-client-integration	18181	9a9065b062b45a3b09c4cc674a433cb010adf45d	crates/horizon-client-render/src/gfx/visbuffer.rs	COMPLETE_STATIC
0626	01-client-integration	22500	a50448e0dc41e6cf16ba1ae0d676e845e4593440	crates/horizon-client-render/src/gfx/weather.rs	COMPLETE_STATIC
0627	01-client-integration	4424	03d84a56e41339a37abfce08c95673669c891637	crates/horizon-client-render/src/gfx/wgsl_prefix.rs	COMPLETE_STATIC
0628	01-client-integration	39255	0b6c818e3065315a42ed529000236426870bfd7b	crates/horizon-client-render/src/gfx/world_post.rs	COMPLETE_STATIC
0629	01-client-integration	3128	f893d02ff0e452318d8fadf5f7cbef9e154b55c8	crates/horizon-client-render/src/gfx/world_primitives.wgsl	COMPLETE_STATIC
0630	01-client-integration	8720	cbe1f8e8171827f896f4aa5278788155aa504744	crates/horizon-client-render/src/gfx/world_text.rs	COMPLETE_STATIC
0631	01-client-integration	5819	16d98f5d389d80c142150c354ac2ea2ad28a2535	crates/horizon-client-render/src/graphics_preset.rs	COMPLETE_STATIC
0632	01-client-integration	14443	da83d9e9250e14d77253a72f5b4ad7aeaac57586	crates/horizon-client-render/src/graphics_style.rs	COMPLETE_STATIC
0633	01-client-integration	137081	8eb2c4880ccac8f26357bb4308635214770b55c9	crates/horizon-client-render/src/graphics_ui.rs	COMPLETE_STATIC
0634	01-client-integration	15261	f275382d612ab65ab9c0f3c393bf00df554177c6	crates/horizon-client-render/src/graphics_ui_hdr_tests.rs	COMPLETE_STATIC
0635	01-client-integration	18817	4e4e971c53353d6416610f294acc286c52473841	crates/horizon-client-render/src/hdr.wgsl	COMPLETE_STATIC
0636	01-client-integration	21413	05968d3cb63747f0b1fefedc8a18e8d385edb474	crates/horizon-client-render/src/hdr_calibration.rs	COMPLETE_STATIC
0637	01-client-integration	4504	a8a70aa7289725334e7510d04310992d7377a1e0	crates/horizon-client-render/src/hdr_light.wgsl	COMPLETE_STATIC
0638	01-client-integration	3127	f4ca3aaf9dc9d329db269a2657efed6504339e59	crates/horizon-client-render/src/hdr_stats.wgsl	COMPLETE_STATIC
0639	01-client-integration	6565	c9067069a80caad5b46008d430518764ede1456c	crates/horizon-client-render/src/hud.wgsl	COMPLETE_STATIC
0640	01-client-integration	2435	3cec883b042c2a9e19cf35a88240525fc7420b5f	crates/horizon-client-render/src/hud/animate.rs	COMPLETE_STATIC
0641	01-client-integration	23485	b0754829398448b949906c9567c00da3f28d0064	crates/horizon-client-render/src/hud/cit_glint.rs	COMPLETE_STATIC
0642	01-client-integration	15488	5126a471d0853cde78f127e12530d6478d6b3539	crates/horizon-client-render/src/hud/coverage_tests.rs	COMPLETE_STATIC
0643	01-client-integration	1707	9fe0466d9de7f9ad1a5885a09afda65858ab767c	crates/horizon-client-render/src/hud/gui_sprite.rs	COMPLETE_STATIC
0644	01-client-integration	1969	039d8c08a6886a6a723f441381bd6ef847cf750d	crates/horizon-client-render/src/hud/menu_pictures.rs	COMPLETE_STATIC
0645	01-client-integration	4377	e8852a57ec2576f266220cbd4ce72ea92b95316f	crates/horizon-client-render/src/hud/model_reducing.rs	COMPLETE_STATIC
0646	01-client-integration	15226	df980363ba5d6d660ceaccb5e60c4c8b5dfeaaaa	crates/horizon-client-render/src/hud/pack_text.rs	COMPLETE_STATIC
0647	01-client-integration	7559	c06ce89562b865eda0f6ca3a12918366df231f70	crates/horizon-client-render/src/hud/pictures.rs	COMPLETE_STATIC
0648	01-client-integration	3878	4feaaa3242ee48822164c3956c178cbfd1d73cd4	crates/horizon-client-render/src/hud/pictures/tests.rs	COMPLETE_STATIC
0649	01-client-integration	11488	0d4fefbbc2717f68ca2fafcc9491692b192383a9	crates/horizon-client-render/src/hud/sprite_modifiers.rs	COMPLETE_STATIC
0650	01-client-integration	1704	f29fa975bdd6563540917fdf39e53a5d5bac5b31	crates/horizon-client-render/src/hud_kit.rs	COMPLETE_STATIC
0651	01-client-integration	11772	361fdb3567fcb1d7de0aa282552b8747a12d2bd5	crates/horizon-client-render/src/hud_kit/fit.rs	COMPLETE_STATIC
0652	01-client-integration	15584	1cfc6c9c6bde434a8a6d3a1d3892ed87b052b93d	crates/horizon-client-render/src/hud_kit/hint.rs	COMPLETE_STATIC
0653	01-client-integration	8908	6a559ab1ac5046eabb71cc64032a4449f7d67997	crates/horizon-client-render/src/hud_kit/icon.rs	COMPLETE_STATIC
0654	01-client-integration	8527	ad2a3a9fa17da296cb121ac255df60c7553de5f8	crates/horizon-client-render/src/hud_kit/motion.rs	COMPLETE_STATIC
0655	01-client-integration	2485	0cf860cc817bd55e1ff63f9e0f630ccab7e239c9	crates/horizon-client-render/src/hud_kit/plate.rs	COMPLETE_STATIC
0656	01-client-integration	6180	9a47742b4a48d59fd3cf92c7552d6a9ff3b7ac43	crates/horizon-client-render/src/hud_kit/room.rs	COMPLETE_STATIC
0657	01-client-integration	17974	eb977959b89a0c7a8d7a3c002c8b5c92400a673a	crates/horizon-client-render/src/hud_kit/shapes.rs	COMPLETE_STATIC
0658	01-client-integration	25320	d802467786ce41f518d25a066d699d88e069dbf9	crates/horizon-client-render/src/hud_kit/tabs.rs	COMPLETE_STATIC
0659	01-client-integration	58340	bc68006c3b28bb14db3cd490f01e1d63a3a2f5c0	crates/horizon-client-render/src/hud_overlays.rs	COMPLETE_STATIC
0660	01-client-integration	11642	ec42fae5d24be4b98fad732237d40671fc7ab308	crates/horizon-client-render/src/inventory_effects.rs	COMPLETE_STATIC
0661	01-client-integration	15372	47a35372999b5bdc5841c06cbd840c16e24ad6d7	crates/horizon-client-render/src/java_text.rs	COMPLETE_STATIC
0662	01-client-integration	1076	ec2d94f07d3c3772386e0bd018c56861c92ff53b	crates/horizon-client-render/src/jei_recipes/LICENSE.txt	COMPLETE_STATIC
0663	01-client-integration	200	1e36ce40e03150a6fb2a5f4a7b7abbc538b958dd	crates/horizon-client-render/src/jei_recipes/button_disabled_v2.png	COMPLETE_STATIC
0664	01-client-integration	276	f9849151553dcf7c4794ce78913ee6b6e3b0b5e0	crates/horizon-client-render/src/jei_recipes/button_enabled_v2.png	COMPLETE_STATIC
0665	01-client-integration	284	59fbf1025eca727953650ac58e97d8c4d7747c67	crates/horizon-client-render/src/jei_recipes/button_highlight_v2.png	COMPLETE_STATIC
0666	01-client-integration	169	cf3b3e54b8f33260581d498d74b87412f785bb1e	crates/horizon-client-render/src/jei_recipes/config_button.png	COMPLETE_STATIC
0667	01-client-integration	113	2cf2ce251661cbf7c6c9decddf422653e50b9a96	crates/horizon-client-render/src/jei_recipes/icons/arrow_next_v2.png	COMPLETE_STATIC
0668	01-client-integration	107	be4a8a66431e4d0b6aad9a131e06ebbdb12f6fad	crates/horizon-client-render/src/jei_recipes/icons/arrow_previous_v2.png	COMPLETE_STATIC
0669	01-client-integration	90	268e3bd7b146bfb6eb3fb8c43d5f994a495354cc	crates/horizon-client-render/src/jei_recipes/icons/list_badge.png	COMPLETE_STATIC
0670	01-client-integration	103	5efbd42887bcfb8a5626da2b14f009e728f81b07	crates/horizon-client-render/src/jei_recipes/ingredient_list_slot_background_v2.png	COMPLETE_STATIC
0671	01-client-integration	147	814a80740a2f6114b92b0d2418ed9cdf4c089a9e	crates/horizon-client-render/src/jei_recipes/interactive_ingredient_tooltip_background.png	COMPLETE_STATIC
0672	01-client-integration	172	ec3be629e6ee8f89f89585a762b1278a2fe98f0b	crates/horizon-client-render/src/jei_recipes/recipe_preview_background_v2.png	COMPLETE_STATIC
0673	01-client-integration	133	37205d04c3fad0bdbfb5d002f1f3ba719f07b549	crates/horizon-client-render/src/jei_recipes/scrollbar_background_v2.png	COMPLETE_STATIC
0674	01-client-integration	142	d6dfe30212a56bf2487643eda6b0553bb1b24566	crates/horizon-client-render/src/jei_recipes/scrollbar_marker_v2.png	COMPLETE_STATIC
0675	01-client-integration	111	a8acffcb409b183f58bdebcbd2d040a852af86ae	crates/horizon-client-render/src/jei_recipes/search_background_v2.png	COMPLETE_STATIC
0676	01-client-integration	103	5efbd42887bcfb8a5626da2b14f009e728f81b07	crates/horizon-client-render/src/jei_recipes/slot.png	COMPLETE_STATIC
0677	01-client-integration	1816	d8be6036842cc10471544b4dc33d4abcac0f330c	crates/horizon-client-render/src/jei_sprites.rs	COMPLETE_STATIC
0678	01-client-integration	5240	b25bc68d9a021183e85c36b978d7430b70a3eaf4	crates/horizon-client-render/src/jigsaw_block.rs	COMPLETE_STATIC
0679	01-client-integration	246267	28ef9b94c6bb4bbe8aaceb2ce319199d889c2031	crates/horizon-client-render/src/lod.rs	COMPLETE_STATIC
0680	01-client-integration	19315	a19b0999fb27707733d9d02f99886af0e8d5f362	crates/horizon-client-render/src/lod/bake.rs	COMPLETE_STATIC
0681	01-client-integration	12805	7b5b688f5b77bce9b33c7ae2dec114fe2dd6fa4d	crates/horizon-client-render/src/lod/cache.rs	COMPLETE_STATIC
0682	01-client-integration	826	1e74632611c200ac62e5f2b5cedaf5dcda624a10	crates/horizon-client-render/src/lod/detail.rs	COMPLETE_STATIC
0683	01-client-integration	7227	cc97261368d56a36c7f8a6303ca69a7449a98f27	crates/horizon-client-render/src/lod/kept.rs	COMPLETE_STATIC
0684	01-client-integration	67610	ab6a940cb915d6b307bb4036937b9b8517fdc50c	crates/horizon-client-render/src/lod/mesh.rs	COMPLETE_STATIC
0685	01-client-integration	16247	c62ad33f321b26a477dbd7a9ed490c31ed7ce777	crates/horizon-client-render/src/lod/packed.rs	COMPLETE_STATIC
0686	01-client-integration	3682	ef02208f0aeaa3f16c490e3d692dd6b5d255aa10	crates/horizon-client-render/src/lod/samples.rs	COMPLETE_STATIC
0687	01-client-integration	41463	a8529bcd345b20d891807f9a0740f7f61b50fc1a	crates/horizon-client-render/src/logging.rs	COMPLETE_STATIC
0688	01-client-integration	550	8d5a3f44a8f032c8d8adae8838327cba86e9afc2	crates/horizon-client-render/src/mark_sprite.rs	COMPLETE_STATIC
0689	01-client-integration	23545	ff0a0aab10027a071fa4560fe367546c8d1a69d6	crates/horizon-client-render/src/menu_blur.rs	COMPLETE_STATIC
0690	01-client-integration	1151	d8b15fa94478a46a2dd06f0081ab932b259b10c9	crates/horizon-client-render/src/menu_blur.wgsl	COMPLETE_STATIC
0691	01-client-integration	4756	4a3f24c9e74a6b339a1d73e40432c1ddc2944068	crates/horizon-client-render/src/menu_style.rs	COMPLETE_STATIC
0692	01-client-integration	25241	c49671d01eaeae42936e71b04983ff1054b56d45	crates/horizon-client-render/src/mesher/fluid.rs	COMPLETE_STATIC
0693	01-client-integration	25104	bd3585be4e3d719f2a903064da2b8ed0ebef7c3f	crates/horizon-client-render/src/mesher/leaf_culling.rs	COMPLETE_STATIC
0694	01-client-integration	12529	1dc93738ca1e70369a5f312a0fba714686299d7b	crates/horizon-client-render/src/mesher/leaf_culling_tests.rs	COMPLETE_STATIC
0695	01-client-integration	21576	9aaf1716c9e1aa880e37576057d06698cbb4f280	crates/horizon-client-render/src/mesher/lighting.rs	COMPLETE_STATIC
0696	01-client-integration	11956	f4ee26dafcdff7854f4da64588dd8cde7e970cb4	crates/horizon-client-render/src/mesher/mod_geometry.rs	COMPLETE_STATIC
0697	01-client-integration	887	64f925ca927b085c36e758d17e49cb309a6a68c4	crates/horizon-client-render/src/mesher/mod_geometry_diagnostic_tests.rs	COMPLETE_STATIC
0698	01-client-integration	12269	c19b0c06c3fac8813154cdfd7f7d59c24a4fc346	crates/horizon-client-render/src/mesher/mod_geometry_tests.rs	COMPLETE_STATIC
0699	01-client-integration	15433	c75541e43a7b0f7dae3dc1cc3d2444a2ed6c1c92	crates/horizon-client-render/src/mesher/mod_tint.rs	COMPLETE_STATIC
0700	01-client-integration	20134	e5ca9249d66b8b3efcc9405bf74c8e3bb2e97a6f	crates/horizon-client-render/src/mesher/mod_tint_tests.rs	COMPLETE_STATIC
0701	01-client-integration	4939	ef3e24de459637679af4dd6b0d15cb9b81076373	crates/horizon-client-render/src/mesher/opaque_ice_tests.rs	COMPLETE_STATIC
0702	01-client-integration	16204	1b75e8e0b06a17e301400066a1f5c15d4117e1a2	crates/horizon-client-render/src/mesher/packed.rs	COMPLETE_STATIC
0703	01-client-integration	4142	353c05a806e6bed283356f28d01d9d388bcb08c3	crates/horizon-client-render/src/mesher/particle_tests.rs	COMPLETE_STATIC
0704	01-client-integration	23592	b118bd6554df98796f7acf4370b7a4bb425c73c8	crates/horizon-client-render/src/mesher/reuse_tests.rs	COMPLETE_STATIC
0705	01-client-integration	29915	42e0954715625405fcb201252fd9b0f1c1a3a147	crates/horizon-client-render/src/mesher/sides.rs	COMPLETE_STATIC
0706	01-client-integration	10375	a5db3e9e128d41e587c3ddc034501c0554958626	crates/horizon-client-render/src/mesher/source_tests.rs	COMPLETE_STATIC
0707	01-client-integration	14978	1a732fa7be14f373701e3784a71d68a16f7b26a9	crates/horizon-client-render/src/mesher/tint_tests.rs	COMPLETE_STATIC
0708	01-client-integration	11915	101406666db2f06558d85a8209b7f5f85d8b1e02	crates/horizon-client-render/src/mesher/visibility_tests.rs	COMPLETE_STATIC
0709	01-client-integration	22986	b76b11ecc7e28d61c2c86e077bd79b638b401ea4	crates/horizon-client-render/src/minimap.rs	COMPLETE_STATIC
0710	01-client-integration	16341	e1220d8ce8221bc4ad372a37b1f75a1d23ecef5e	crates/horizon-client-render/src/mipmap.rs	COMPLETE_STATIC
0711	01-client-integration	21601	e7786a22f1560bd7142656d40d9b124e7358cbc0	crates/horizon-client-render/src/mod_animations.rs	COMPLETE_STATIC
0712	01-client-integration	4883	d0ba8897ff23d778e739a52abc671cf56db82674	crates/horizon-client-render/src/mod_block_state_models.rs	COMPLETE_STATIC
0713	01-client-integration	10609	14feda6ac5d809e9f03dcccf50bc96115093ec34	crates/horizon-client-render/src/mod_block_state_models_tests.rs	COMPLETE_STATIC
0714	01-client-integration	6191	6ff82d6eb76f7c64f08d8a88c56cbcf767dee734	crates/horizon-client-render/src/mod_browser.rs	COMPLETE_STATIC
0715	01-client-integration	9520	140946d6e7a22b969f11cf2b7237bd91ef40417e	crates/horizon-client-render/src/mod_chunk_tickets.rs	COMPLETE_STATIC
0716	01-client-integration	100	6dae27b91e9c48f634a8177f002d2bd3f36f9a07	crates/horizon-client-render/src/mod_list.rs	COMPLETE_STATIC
0717	01-client-integration	8603	35a4820ac6b258cecb8ce1ab4ba0ba1d04b1e40a	crates/horizon-client-render/src/mod_model_loaders.rs	COMPLETE_STATIC
0718	01-client-integration	22201	8d211d600ed8c96f8250c483366b4faf6ea59b64	crates/horizon-client-render/src/mod_pipelines.rs	COMPLETE_STATIC
0719	01-client-integration	9106	777a56929b0bd6f028511ead0e180079efa42366	crates/horizon-client-render/src/mod_sprite_sources.rs	COMPLETE_STATIC
0720	01-client-integration	13778	918573a47e27703f29fcded0ea66075e4527365b	crates/horizon-client-render/src/model_library.rs	COMPLETE_STATIC
0721	01-client-integration	11865	c2749b5cd5f2706d8c254ff3347d52709d593b35	crates/horizon-client-render/src/models.rs	COMPLETE_STATIC
0722	01-client-integration	43165	5f8698ffa1636e7347a726040ed17f40a66a3eca	crates/horizon-client-render/src/models/catalog.rs	COMPLETE_STATIC
0723	01-client-integration	4233	d44fd182adff2cdd747daffd3dc3bc4c15d1f061	crates/horizon-client-render/src/models/catalog/bounds_tests.rs	COMPLETE_STATIC
0724	01-client-integration	9361	0400fce8133b48fec1be2f20404f5f7a328bbe71	crates/horizon-client-render/src/models/catalog/standalone_tests.rs	COMPLETE_STATIC
0725	01-client-integration	5881	4d0e18c6d51ca5e8ebc2afcaca0f15e63cb1f3cf	crates/horizon-client-render/src/models/cube.rs	COMPLETE_STATIC
0726	01-client-integration	58723	56745d863f8a724b023593865c59e59e357bc9f1	crates/horizon-client-render/src/mods_screen.rs	COMPLETE_STATIC
0727	01-client-integration	511	b5ef2f9392b81a58ac7b1743b0134cc2a1a63a6d	crates/horizon-client-render/src/monitor.rs	COMPLETE_STATIC
0728	01-client-integration	28214	2905795057aaeeaac5eda6999fa8fd2ef3dabe5f	crates/horizon-client-render/src/multiline_edit.rs	COMPLETE_STATIC
0729	01-client-integration	12138	839bc6b5a5b23b5408c78258d986148543f10211	crates/horizon-client-render/src/native_emissive.rs	COMPLETE_STATIC
0730	01-client-integration	9347	762185a442a424dbefe0f581fe6715dd842d8146	crates/horizon-client-render/src/offline_name.rs	COMPLETE_STATIC
0731	01-client-integration	7688	f59cf052d16ac8852253827fd7b56af97b4a48d7	crates/horizon-client-render/src/oit.wgsl	COMPLETE_STATIC
0732	01-client-integration	578	cc1769e09a474861e3d3e1f3101fdcaa6ee27379	crates/horizon-client-render/src/oit_border.wgsl	COMPLETE_STATIC
0733	01-client-integration	1830	a6ebc1bcc3a39d4a3192cf3e0744e94315f54782	crates/horizon-client-render/src/oit_clouds.wgsl	COMPLETE_STATIC
0734	01-client-integration	3521	80a3cd4e2ae6f28fbf2de583351f35a2ec2baea2	crates/horizon-client-render/src/oit_features.wgsl	COMPLETE_STATIC
0735	01-client-integration	4194	64e4d765fcff5146a1513dc708706959d2b7cffc	crates/horizon-client-render/src/oit_world.wgsl	COMPLETE_STATIC
0736	01-client-integration	34301	fa63694c7a942e69e10c20d5c4747189659533c4	crates/horizon-client-render/src/options_file.rs	COMPLETE_STATIC
0737	01-client-integration	9323	6999a37a20bc54526334d6f3c11ba8ebc565b2ce	crates/horizon-client-render/src/options_fixes.rs	COMPLETE_STATIC
0738	01-client-integration	489621	0b794a435284bf5098ca7c02908e77d21e358cb3	crates/horizon-client-render/src/options_ui.rs	COMPLETE_STATIC
0739	01-client-integration	26718	0cfbda6a405367ba4fdfc77a064f98b2715a61ed	crates/horizon-client-render/src/options_ui/draw.rs	COMPLETE_STATIC
0740	01-client-integration	44683	d1adb0ca524dcd2e13e8534bb1c8ae15cb33949f	crates/horizon-client-render/src/options_ui/layout.rs	COMPLETE_STATIC
0741	01-client-integration	2654	c7e356b014dcdc25437df6321fdf981551027b1a	crates/horizon-client-render/src/options_ui/pack_drop.rs	COMPLETE_STATIC
0742	01-client-integration	12560	ebed1d79e46fed64e4e36b6f958d09525aa8a517	crates/horizon-client-render/src/options_ui/shell_pages.rs	COMPLETE_STATIC
0743	01-client-integration	8998	cf9eb351908b0d7fc95e8ce9799dbc8cddf243f3	crates/horizon-client-render/src/options_ui_graphics_tests.rs	COMPLETE_STATIC
0744	01-client-integration	20003	ca28aeae3be9d838a99cf984c8457fa0ab80d500	crates/horizon-client-render/src/options_ui_pages.rs	COMPLETE_STATIC
0745	01-client-integration	2034	b02498f21bf90b24c14c2ba9336d5703175f87dd	crates/horizon-client-render/src/options_ui_values.rs	COMPLETE_STATIC
0746	01-client-integration	2937	90b3d4bee1da98bfd76162847b6a69be0b1e11ab	crates/horizon-client-render/src/options_ui_wheel.rs	COMPLETE_STATIC
0747	01-client-integration	583	c75e1c3edd0bcf30338207e7dfda1784f9bba00d	crates/horizon-client-render/src/options_ui_widgets.rs	COMPLETE_STATIC
0748	01-client-integration	3382	2d27629a594f7513a738b51aeebe4050afcf6385	crates/horizon-client-render/src/overlay.rs	COMPLETE_STATIC
0749	01-client-integration	4349	45c6cadb1643d8ddf571d555adbe8030deeb3a97	crates/horizon-client-render/src/own_buttons.rs	COMPLETE_STATIC
0750	01-client-integration	22226	e9c65b9b6544a305701cf32081b96290e37ec71a	crates/horizon-client-render/src/own_skin.rs	COMPLETE_STATIC
0751	01-client-integration	23709	78ee00d32e884a29a22ef5dabbfec559ed63a0a1	crates/horizon-client-render/src/pack_browser.rs	COMPLETE_STATIC
0752	01-client-integration	4395	9d1be4581e6f28c9bb29ec199629dfdcc54b8656	crates/horizon-client-render/src/pack_formats/colors.rs	COMPLETE_STATIC
0753	01-client-integration	9232	a691db268ef009fdce209cbed0d11121e4789a04	crates/horizon-client-render/src/pack_formats/custom_sky.rs	COMPLETE_STATIC
0754	01-client-integration	5301	a5aa213e6707c0078840f5950c4b20719aad5e07	crates/horizon-client-render/src/pack_formats/item_bars.rs	COMPLETE_STATIC
0755	01-client-integration	1419	ca34383465c861e4e4bfd1c72802cffce53d6b97	crates/horizon-client-render/src/pack_formats/mod.rs	COMPLETE_STATIC
0756	01-client-integration	2107	f1751988c090d2b7b70592e02f69161b0314079e	crates/horizon-client-render/src/pack_hooks.rs	COMPLETE_STATIC
0757	01-client-integration	16498	f806ef59d79d9b37ffd0ffcc8950550820f1fd56	crates/horizon-client-render/src/pack_options_ui.rs	COMPLETE_STATIC
0758	01-client-integration	11003	f44affc304d0e6797f64b8ad2121c997e5b31a9f	crates/horizon-client-render/src/pack_options_ui/tests.rs	COMPLETE_STATIC
0759	01-client-integration	6881	8ed56f265fb3237dce3a2834c4bcd2653e0d8eb6	crates/horizon-client-render/src/pack_palette.rs	COMPLETE_STATIC
0760	01-client-integration	109657	3e46ac212232fa39ed9686fa5a4fea1469b02a2b	crates/horizon-client-render/src/pack_screen.rs	COMPLETE_STATIC
0761	01-client-integration	4636	149eb77e1d55c8affc183d21d61a9b6eec81cff8	crates/horizon-client-render/src/pack_tags.rs	COMPLETE_STATIC
0762	01-client-integration	121158	fd808ab98bc7015e27f44b60dea6467fc971e288	crates/horizon-client-render/src/packs.rs	COMPLETE_STATIC
0763	01-client-integration	53872	92553a80d7abe6dbe259803d117863c70b27c61d	crates/horizon-client-render/src/packs/cache.rs	COMPLETE_STATIC
0764	01-client-integration	6550	a0515580633e1dff7082bc2ca4369b915b3b9cda	crates/horizon-client-render/src/packs/import.rs	COMPLETE_STATIC
0765	01-client-integration	9420	567619fdcc1107a43167aba53966dc925ab1d497	crates/horizon-client-render/src/paged_maps.rs	COMPLETE_STATIC
0766	01-client-integration	1841	5c7d280c5faf5d5c487d1cff200205e5f9458f6a	crates/horizon-client-render/src/par.rs	COMPLETE_STATIC
0767	01-client-integration	248619	dbded910c14205b6b7b523e138b964364f82f015	crates/horizon-client-render/src/particles.rs	COMPLETE_STATIC
0768	01-client-integration	921	356bd105f13df13fb91c2e34308c6c4d49b5c3d2	crates/horizon-client-render/src/particles/collide.rs	COMPLETE_STATIC
0769	01-client-integration	7540	00d0b7844dc6afd3c9762baa55ee50064c0bebde	crates/horizon-client-render/src/particles/explosions.rs	COMPLETE_STATIC
0770	01-client-integration	11780	c19b83915fcf1ed371078c44e9972a00368a6540	crates/horizon-client-render/src/particles/groups.rs	COMPLETE_STATIC
0771	01-client-integration	4952	8e58fe02236dc1ad478a10a9bd163c311353d7af	crates/horizon-client-render/src/particles/mod_behaviour.rs	COMPLETE_STATIC
0772	01-client-integration	18280	8f66b3aaa01068842cf18b15a1b70b52423ce96f	crates/horizon-client-render/src/particles/native.rs	COMPLETE_STATIC
0773	01-client-integration	6820	c05c469cde6e3ea1735358120623ba00621382ba	crates/horizon-client-render/src/particles/options.rs	COMPLETE_STATIC
0774	01-client-integration	109889	2f4db6c01252aefd11c4f331cfdc89e39b7a3575	crates/horizon-client-render/src/particles/polytone.rs	COMPLETE_STATIC
0775	01-client-integration	16087	f597af7b135c8c1067aeb2377c6d79c487020c45	crates/horizon-client-render/src/particles/polytone_gpu.rs	COMPLETE_STATIC
0776	01-client-integration	12496	8f0ce0d9ecff3c72c25b62092f00cdc06e52300e	crates/horizon-client-render/src/particles/polytone_model.rs	COMPLETE_STATIC
0777	01-client-integration	7036	c5ec86decaf978f421efdff833ffc6869fce43b9	crates/horizon-client-render/src/particles/simple.rs	COMPLETE_STATIC
0778	01-client-integration	3185	8e2fffe3acc3607b75e641867d85cf2f318741dc	crates/horizon-client-render/src/particles/spawn.rs	COMPLETE_STATIC
0779	01-client-integration	8750	cb80b4f986cc7b427f96c909cbe501b7589dc830	crates/horizon-client-render/src/particles/tick_bench.rs	COMPLETE_STATIC
0780	01-client-integration	4807	84a1712062c13da5c70dc2959f34733055217a7b	crates/horizon-client-render/src/particles/view_cull.rs	COMPLETE_STATIC
0781	01-client-integration	13811	38d55af23d8dd100cbcbe70cc66cd4a8bd716f7d	crates/horizon-client-render/src/perf_capture.rs	COMPLETE_STATIC
0782	01-client-integration	21152	2d563574e1172ef6a1fb82779153b0972a8d1e71	crates/horizon-client-render/src/perf_capture/tests.rs	COMPLETE_STATIC
0783	01-client-integration	16062	3dfd1ca9d19f85bd0151d881d2d5fc0ade033246	crates/horizon-client-render/src/perf_gpu.rs	COMPLETE_STATIC
0784	01-client-integration	9787	460742792eb6af5a71e8974372793454ff95c24b	crates/horizon-client-render/src/poi_sections.rs	COMPLETE_STATIC
0785	01-client-integration	9319	7655822fab7ede2cc2969e45d51ec4e8dace8c0c	crates/horizon-client-render/src/polytone_post.rs	COMPLETE_STATIC
0786	01-client-integration	102322	4bdbc8af8d32117c74072cba9ef1ca462e6f421d	crates/horizon-client-render/src/post_chain.rs	COMPLETE_STATIC
0787	01-client-integration	4911	69d54ec6820530e90dc4c5de12b2bda2169c2ea8	crates/horizon-client-render/src/post_chain.wgsl	COMPLETE_STATIC
0788	01-client-integration	12921	1efa0c8c7252c3d1b1779611be299d4f73d059f8	crates/horizon-client-render/src/post_glsl.rs	COMPLETE_STATIC
0789	01-client-integration	5213	218d7f112814e6993de3f94977dd4e7d08396a3a	crates/horizon-client-render/src/potent_sulfur.rs	COMPLETE_STATIC
0790	01-client-integration	14851	e938ae9c92708ae0dea6405c78f7f6b9acbb51ab	crates/horizon-client-render/src/preedit.rs	COMPLETE_STATIC
0791	01-client-integration	1281	7b74f2d4072ce9190286cb1fdac5b46600aded0b	crates/horizon-client-render/src/prepared_model.wgsl	COMPLETE_STATIC
0792	01-client-integration	6337	9e2c0b7b37c184c6161bf0752c7b29a094a7b77b	crates/horizon-client-render/src/providers.rs	COMPLETE_STATIC
0793	01-client-integration	74728	7cdbc533e33bededc0efdd83d86b006fa6128a9d	crates/horizon-client-render/src/pvp.rs	COMPLETE_STATIC
0794	01-client-integration	26907	d1290ba5473ca3acc13da63919a05b9712f6fdd1	crates/horizon-client-render/src/pvp_hud.rs	COMPLETE_STATIC
0795	01-client-integration	12428	5438a62bbb8a9b75c3f94a28554e4ee8d7eeb452	crates/horizon-client-render/src/random_source.rs	COMPLETE_STATIC
0796	01-client-integration	1262	58214f120d7406934aa9949f2d5a798874aa81db	crates/horizon-client-render/src/rt_unpack.wgsl	COMPLETE_STATIC
0797	01-client-integration	3075	c17074011cfd0d4077a396690b26c5e4ada1a247	crates/horizon-client-render/src/screen.wgsl	COMPLETE_STATIC
0798	01-client-integration	55663	21d9b257e8ff4fe7a686d2452c4cd39a73cf4ebe	crates/horizon-client-render/src/screen_draw.rs	COMPLETE_STATIC
0799	01-client-integration	21871	047ca6a0a99045f2a01f09244e1529f960202c9e	crates/horizon-client-render/src/screen_effects.rs	COMPLETE_STATIC
0800	01-client-integration	37406	fb32102c44192808582557c5cc5c7b6cb61e2c3c	crates/horizon-client-render/src/sculk.rs	COMPLETE_STATIC
0801	01-world-core	7499	29011b999aa9716d9331b6924386638c67ae18c2	crates/horizon-world/src/active_effect_tick.rs	COMPLETE_STATIC
0802	01-world-core	5768	ca4f194a8a48c00b95fa1b495f99e246088e5ef3	crates/horizon-world/src/active_effects.rs	COMPLETE_STATIC
0803	01-world-core	5135	d4db63012347104d51b6fe7987aba34d0b5a9da6	crates/horizon-world/src/attribute_health.rs	COMPLETE_STATIC
0804	01-world-core	5943	4f8cc457f6e7ce8081ee282fa461ba8f4f0018b8	crates/horizon-world/src/attribute_map.rs	COMPLETE_STATIC
0805	01-world-core	2310	f97f6477f592b48cb01424d41c6310775686d254	crates/horizon-world/src/attribute_updates.rs	COMPLETE_STATIC
0806	01-world-core	31942	bde696fba47fcb3c3f0b96d237d620904245546b	crates/horizon-world/src/attributes/entity.rs	COMPLETE_STATIC
0807	01-world-core	15165	0c4c082404a20cd6b17ba02ff890195957d56cf6	crates/horizon-world/src/attributes/live.rs	COMPLETE_STATIC
0808	01-world-core	14730	1508becbc73d982ec476d297a6a697eee70c2c6d	crates/horizon-world/src/attributes/mod.rs	COMPLETE_STATIC
0809	01-world-core	3133	faa15209446efb386de513c75a4b57a84bd95dac	crates/horizon-world/src/attributes/operation_map.rs	COMPLETE_STATIC
0810	01-world-core	31491	eaf585023aaded9e38ae0ab7ab08221f090ea97a	crates/horizon-world/src/bin/worldgen_parity.rs	COMPLETE_STATIC
0811	01-world-core	19931	4e50194f5564097bca7c3fed02cba69eef6bba9f	crates/horizon-world/src/block_collision_scan.rs	COMPLETE_STATIC
0812	01-world-core	3830	9c836cfd93a5206a904cb176791ed71b6feeccc0	crates/horizon-world/src/block_entities.rs	COMPLETE_STATIC
0813	01-world-core	2751	986d12b6520de647a1c9145c23c8e31b3e0ba768	crates/horizon-world/src/block_entity_push.rs	COMPLETE_STATIC
0814	01-world-core	16614	a71c752c5cd54a74edecbf6f1ceba9eabcff78a9	crates/horizon-world/src/block_landing.rs	COMPLETE_STATIC
0815	01-world-core	13802	cb18e55f5fa8fef881e554e00f4ecdcb5d62329a	crates/horizon-world/src/block_placement.rs	COMPLETE_STATIC
0816	01-world-core	9461	63efd595f8d56a57b06f970b386c3076b8279121	crates/horizon-world/src/block_render.rs	COMPLETE_STATIC
0817	01-world-core	8337	dc855072561fed01094a1e4984828261314e602b	crates/horizon-world/src/block_support.rs	COMPLETE_STATIC
0818	01-world-core	53348	125308f2c7d3fe5b800e6ee4c50bfd68e6d13d14	crates/horizon-world/src/block_survival.rs	COMPLETE_STATIC
0819	01-world-core	1301	466532f87ea140c0f2e9abcabb140be00aa09cd5	crates/horizon-world/src/blocking_item_damage.rs	COMPLETE_STATIC
0820	01-world-core	2648	0a9b976a6e7d26e1b9c18a68c5a634d7843a3773	crates/horizon-world/src/blocking_rules.rs	COMPLETE_STATIC
0821	01-world-core	6470	cf8715676a1416fc092f3ffae66b9ec7c7d6a896	crates/horizon-world/src/bundle_weight.rs	COMPLETE_STATIC
0822	01-world-core	45071	2b6e587a516b5a5e18b1f585cd39b7158f0d2091	crates/horizon-world/src/carrier/codec.rs	COMPLETE_STATIC
0823	01-world-core	75681	b22659fd1e68466257c232b0347e941ba936f314	crates/horizon-world/src/carrier/contact.rs	COMPLETE_STATIC
0824	01-world-core	404	5651bf3658b0f6cab6f620921ef03927b05f72ef	crates/horizon-world/src/carrier/mod.rs	COMPLETE_STATIC
0825	01-world-core	28723	ad8dbbfe207d9dc55dcfc7ec53b622053e10231c	crates/horizon-world/src/carrier/model.rs	COMPLETE_STATIC
0826	01-world-core	6439	8ffc05f70303c86eb017691b918965ac1ab8fba9	crates/horizon-world/src/carrier/region_strict.rs	COMPLETE_STATIC
0827	01-world-core	16864	9bee4309463297fc45ea716ff307e1ffe367546d	crates/horizon-world/src/climbing.rs	COMPLETE_STATIC
0828	01-world-core	17436	e4e566a83c3b0a308125eabf16cd9e87e9fccc41	crates/horizon-world/src/collision.rs	COMPLETE_STATIC
0829	01-world-core	6247	da57b2c53cbc3d298b1007c5a3c0eb6c2d86e12f	crates/horizon-world/src/collision_context.rs	COMPLETE_STATIC
0830	01-world-core	12759	55475c24b49e32d5a519c18966176cb2cfc16ea0	crates/horizon-world/src/collision_exclusions.rs	COMPLETE_STATIC
0831	01-world-core	1691	b6baa708cb29b0be19d611251c50758b0ab156b7	crates/horizon-world/src/combat_rules.rs	COMPLETE_STATIC
0832	01-world-core	5855	5bf576c08b8f8314af11652899bcf078a8e8f7d5	crates/horizon-world/src/component_durability.rs	COMPLETE_STATIC
0833	01-world-core	6731	675ddce1dc384c602b0022bfe2dc7f84d84cec08	crates/horizon-world/src/component_patch.rs	COMPLETE_STATIC
0834	01-world-core	21597	060b8a4779a6fff6be8dd4f2432668c35e0f784d	crates/horizon-world/src/compression.rs	COMPLETE_STATIC
0835	01-world-core	3524	7bd8703a70d629cc129289b97827b546216527ec	crates/horizon-world/src/condition_log_tests.rs	COMPLETE_STATIC
0836	01-world-core	6556	a9a6c924af51ec1006618daed2a22f5f251e208b	crates/horizon-world/src/condition_registry_tests.rs	COMPLETE_STATIC
0837	01-world-core	23376	1846641464ea62364ae9c75875857ef544039a1f	crates/horizon-world/src/conditions.rs	COMPLETE_STATIC
0838	01-world-core	6918	4cf9d05cb91399982b60656324029b1905239ab9	crates/horizon-world/src/consumable.rs	COMPLETE_STATIC
0839	01-world-core	3944	8f0bdd4a794a278d6c2a222686d2b2776a29695b	crates/horizon-world/src/consume_effect.rs	COMPLETE_STATIC
0840	01-world-core	3035	7826e3ed725075322318f8251c8ac58ad5dfb3bd	crates/horizon-world/src/damage_immunity.rs	COMPLETE_STATIC
0841	01-world-core	3807	14dbd5f083b12baa42aa930b4b096405f5e8087c	crates/horizon-world/src/damage_reduction.rs	COMPLETE_STATIC
0842	01-world-core	10272	9d3980740b2dfcae893892cf97d52f8251a29438	crates/horizon-world/src/damage_source.rs	COMPLETE_STATIC
0843	01-world-core	9928	0514a63c461a347228b0d2a839af24668f9bc221	crates/horizon-world/src/damage_source/resources.rs	COMPLETE_STATIC
0844	01-world-core	9803	59cfd5ef769d52d5387c8ae6f6ed349ac660a44d	crates/horizon-world/src/damage_source/resources/tests.rs	COMPLETE_STATIC
0845	01-world-core	7139	dca48ad82a654c1d2290c160d1cc4b0ebddd4cf0	crates/horizon-world/src/datafix/block_state_data.rs	COMPLETE_STATIC
0846	01-world-core	26719	83c43c9c0782ae1426b02afdf55ce6ba5076dbf6	crates/horizon-world/src/datafix/chunk_flatten.rs	COMPLETE_STATIC
0847	01-world-core	15895	dc8c10a291d5f81ecf5d9e3f61a1210592d0c188	crates/horizon-world/src/datafix/chunk_leaves.rs	COMPLETE_STATIC
0848	01-world-core	8320	467bec7621c68e19f94ed77d34a487e45e0e3550	crates/horizon-world/src/datafix/dynamic.rs	COMPLETE_STATIC
0849	01-world-core	50235	4406e40d5c4b8c57ce66659fdf7d358acdcaeaeb	crates/horizon-world/src/datafix/files.rs	COMPLETE_STATIC
0850	01-world-core	36451	629981a744af05fe040bd94a9df37fb1ec61b76c	crates/horizon-world/src/datafix/fixes_a.rs	COMPLETE_STATIC
0851	01-world-core	55437	00424b976bb84d01b622cf8dcc1699a72289f0e5	crates/horizon-world/src/datafix/fixes_b.rs	COMPLETE_STATIC
0852	01-world-core	34546	c5f04d09b5636bc951ce9a9231cc462d9e93f93d	crates/horizon-world/src/datafix/fixes_c.rs	COMPLETE_STATIC
0853	01-world-core	57639	81b7a218406a6e690c29425be003f4ddba5a8ef2	crates/horizon-world/src/datafix/fixes_cliffs.rs	COMPLETE_STATIC
0854	01-world-core	42583	815cd2f634ceab5bd5d97a50bc45950442a934bf	crates/horizon-world/src/datafix/fixes_flat.rs	COMPLETE_STATIC
0855	01-world-core	28213	5b0a0bcd9ff02bba2e67ed8bbfcac827d9524d42	crates/horizon-world/src/datafix/fixes_legacy.rs	COMPLETE_STATIC
0856	01-world-core	62399	a398049621ad79fa799128fe443c99f55add6ce0	crates/horizon-world/src/datafix/fixes_mid.rs	COMPLETE_STATIC
0857	01-world-core	24308	f69e6bb9fb9191884a26cffc716075eafa791616	crates/horizon-world/src/datafix/fixes_old.rs	COMPLETE_STATIC
0858	01-world-core	46587	91490c03b9da895bec2b9d51815e65fcaef250e9	crates/horizon-world/src/datafix/items.rs	COMPLETE_STATIC
0859	01-world-core	21751	7586a24474c13146eeae0c44804a93e6756604d2	crates/horizon-world/src/datafix/json.rs	COMPLETE_STATIC
0860	01-world-core	15380	f70dbcc93455df52de22413f611eb1bcc04b36b0	crates/horizon-world/src/datafix/mod.rs	COMPLETE_STATIC
0861	01-world-core	9344	de254d8c3e43cbc9cba7c5824362ecd516744118	crates/horizon-world/src/datafix/progress.rs	COMPLETE_STATIC
0862	01-world-core	37567	53d58f181183277ddd75ca6566665515628b1425	crates/horizon-world/src/datafix/schema.rs	COMPLETE_STATIC
0863	01-world-core	20101	37043fc9931d2231efaddb8d9763319397372874	crates/horizon-world/src/datafix/schema_flat.rs	COMPLETE_STATIC
0864	01-world-core	8189	de4feee3ba746d8602e9667279b4b79ebbaa4608	crates/horizon-world/src/datafix/single.rs	COMPLETE_STATIC
0865	01-world-core	9639	6647c57335912a0a10538481445f680b5ac99932	crates/horizon-world/src/datafix/tables.rs	COMPLETE_STATIC
0866	01-world-core	14451	bcbf383b6177d1e8ebc499fafacb118d4d146d3f	crates/horizon-world/src/datafix/tests.rs	COMPLETE_STATIC
0867	01-world-core	8056	0caca6d83306bd973f41d41b783038a713e0e93f	crates/horizon-world/src/datafix/text.rs	COMPLETE_STATIC
0868	01-world-core	23726	facd2b5869ee14bc0f86dc66906d94278c13df82	crates/horizon-world/src/datafix/world_upgrader.rs	COMPLETE_STATIC
0869	01-world-core	17342	d370f360001598f6d41a43b0a76f9d61245d55aa	crates/horizon-world/src/datafix/world_upgrader_tests.rs	COMPLETE_STATIC
0870	01-world-core	30007	fe76506a881425161f981b9c664036cd6fc4a2be	crates/horizon-world/src/dimension_type.rs	COMPLETE_STATIC
0871	01-world-core	10088	3c37b0db77bee8b9c4c777faf8a6fcb6ec598474	crates/horizon-world/src/dynamic_support.rs	COMPLETE_STATIC
0872	01-world-core	3609	4303b2d7436977993c53c24b884f060a45d633ee	crates/horizon-world/src/edge_backoff.rs	COMPLETE_STATIC
0873	01-world-core	4740	53aaac1629f0a72ddda2734b4fdb020480728162	crates/horizon-world/src/effect_attribute_modifiers.rs	COMPLETE_STATIC
0874	01-world-core	8818	7b4559d97200df9d971d1eb2fea316ce0bf2cd1c	crates/horizon-world/src/effect_notifications.rs	COMPLETE_STATIC
0875	01-world-core	4560	a6c39689d698346cf0dcbef93ca39d9219c66a2d	crates/horizon-world/src/effect_particles.rs	COMPLETE_STATIC
0876	01-world-core	6748	6b56efa028b6ea706c502722010927039647ffbd	crates/horizon-world/src/effect_sync.rs	COMPLETE_STATIC
0877	01-world-core	2694	8ef42b648946f81a2f12d086a2fb38b09786560f	crates/horizon-world/src/entity_collision.rs	COMPLETE_STATIC
0878	01-world-core	16671	a4c64e357070dcf09f8aa52abf8f91da38444932	crates/horizon-world/src/entity_fluid.rs	COMPLETE_STATIC
0879	01-world-core	2383	22e6fd4d26ce3c67acab376b993aa8104b43f6fb	crates/horizon-world/src/entity_fluid_tick.rs	COMPLETE_STATIC
0880	01-world-core	8489	c28bc36353fc174b4f10cda7169b4925dd875024	crates/horizon-world/src/entity_move.rs	COMPLETE_STATIC
0881	01-world-core	2524	aac2306b65193e71be487eb7d6cad57bd27cdea5	crates/horizon-world/src/entity_obstruction.rs	COMPLETE_STATIC
0882	01-world-core	31428	8f2712fd86ceca23ff4871298a55dc274b142750	crates/horizon-world/src/environment_attributes.rs	COMPLETE_STATIC
0883	01-world-core	15665	7daa9b066dba17c3259942aef58c0f521a03ac8e	crates/horizon-world/src/environment_system.rs	COMPLETE_STATIC
0884	01-world-core	19288	519d5da979732ba6382f9bfba3f38fcdf9446502	crates/horizon-world/src/environment_timeline.rs	COMPLETE_STATIC
0885	01-world-core	925	69c2f04927ffa7492d9e87d54416ab54e75db4e7	crates/horizon-world/src/extra_items.rs	COMPLETE_STATIC
0886	01-world-core	1826	d3a1dca4265ec7ea9c60a293759a8d0b12d4d4a2	crates/horizon-world/src/fall_damage.rs	COMPLETE_STATIC
0887	01-world-core	27011	ccdf6da4e40fe0dab4a6ff3524f8a392ab369d06	crates/horizon-world/src/fluid.rs	COMPLETE_STATIC
0888	01-world-core	3808	5632b652988680dba02ee25632fba22571765608	crates/horizon-world/src/fluid_box.rs	COMPLETE_STATIC
0889	01-world-core	6485	b1ef89eafd9e99ee7f88b59b8f0d22e6bf37049e	crates/horizon-world/src/fluid_definitions.rs	COMPLETE_STATIC
0890	01-world-core	3743	272a51dae2831a85d29f6d16b44ad5fe5b05adc7	crates/horizon-world/src/fluid_flow.rs	COMPLETE_STATIC
0891	01-world-core	5690	4432eca3b3337aed1935ce4a2918eeaf14adff45	crates/horizon-world/src/fluid_occupancy.rs	COMPLETE_STATIC
0892	01-world-core	1860	68f6cb8cd20f7d942c5a7189e4e27cf519b476f3	crates/horizon-world/src/fluid_shape.rs	COMPLETE_STATIC
0893	01-world-core	4590	77c931d6f0ef710c78517d9901286ee586529e79	crates/horizon-world/src/food.rs	COMPLETE_STATIC
0894	01-world-core	2866	284179237984d44a6e065fd6d766f54b104e368d	crates/horizon-world/src/food_properties.rs	COMPLETE_STATIC
0895	01-world-core	2004	4301e65b4f72eb6b0130ad5657d6636e7327d97a	crates/horizon-world/src/food_storage.rs	COMPLETE_STATIC
0896	01-world-core	1495	0d0b48d0fdc7255eb37245f255312f77a8f305fd	crates/horizon-world/src/free_space.rs	COMPLETE_STATIC
0897	01-world-core	3583	e3d761d2d5088cea4bca7694022cbefe9e02de29	crates/horizon-world/src/ground_support.rs	COMPLETE_STATIC
0898	01-world-core	9321	517902dbbb8759b9972a03eafb5956b16ee9f46e	crates/horizon-world/src/heightmap.rs	COMPLETE_STATIC
0899	01-world-core	8795	48079e2c983abbca11770e6fbd5d3f89e60091d7	crates/horizon-world/src/holder_set.rs	COMPLETE_STATIC
0900	01-world-core	2395	21123738bc63cb7c0762a87de92fbd8e76f12a03	crates/horizon-world/src/interaction_shapes.rs	COMPLETE_STATIC
0901	01-world-core	5167	8d9545cd339628cf724cdf3eeb854c7c7ba20db9	crates/horizon-world/src/inventory_pickup.rs	COMPLETE_STATIC
0902	01-world-core	2671	a7d38cb157d15a3a368d71b33ecf7c09a301296c	crates/horizon-world/src/inventory_tick.rs	COMPLETE_STATIC
0903	01-world-core	15036	4ef3a14bfee311408709bb0aa51db225a94718e0	crates/horizon-world/src/inventory_use.rs	COMPLETE_STATIC
0904	01-world-core	2548	01b4d84df7e95e93b339adeb0cf0dd9f88a5b22c	crates/horizon-world/src/item_after_use.rs	COMPLETE_STATIC
0905	01-world-core	3062	22acf744fd58eadf062e2c186b2ffe5ce81ee430	crates/horizon-world/src/item_blocking.rs	COMPLETE_STATIC
0906	01-world-core	4395	11e840471c1994113c4b251744dfdda8126e51e8	crates/horizon-world/src/item_cooldowns.rs	COMPLETE_STATIC
0907	01-world-core	13779	fa828ba83d17136817fa3aa04ddff6fb0d480118	crates/horizon-world/src/item_defaults.rs	COMPLETE_STATIC
0908	01-world-core	5777	9f48955fcc71e159e0c1f1cb9d1b2543e42e967c	crates/horizon-world/src/item_durability.rs	COMPLETE_STATIC
0909	01-world-core	2672	70a9e0f6bb36d1fac0f0e0693e2a251fffd77bd1	crates/horizon-world/src/item_particles.rs	COMPLETE_STATIC
0910	01-world-core	2518	a516c93d661e37669aca5b0a6481c0d7d9d743d8	crates/horizon-world/src/item_stack_refs.rs	COMPLETE_STATIC
0911	01-world-core	4190	8b5092a62929481df783377c0816837d945eff10	crates/horizon-world/src/item_stack_storage.rs	COMPLETE_STATIC
0912	01-world-core	6907	41a795e1b8369395bb9ea6b4652e37721975f984	crates/horizon-world/src/item_template.rs	COMPLETE_STATIC
0913	01-world-core	2148	2ffef560f35fe0a89274e671f94cd24742c87a16	crates/horizon-world/src/item_use.rs	COMPLETE_STATIC
0914	01-world-core	8701	943099692feff6e9e0947a9c5f7ec6eb72329de8	crates/horizon-world/src/item_use_catalog.rs	COMPLETE_STATIC
0915	01-world-core	5520	f0f15096faff8db2c5cc6d06f97a60787f5f9943	crates/horizon-world/src/item_use_lifecycle.rs	COMPLETE_STATIC
0916	01-world-core	1748	376b1d25707982e4f77ac1eca3095d88f097b5e2	crates/horizon-world/src/item_use_start.rs	COMPLETE_STATIC
0917	01-world-core	2440	3acc67135ffe1583965ffeea2f301abab2c0faa7	crates/horizon-world/src/json_file.rs	COMPLETE_STATIC
0918	01-world-core	12914	98096388f69f4192ee19e5fad202e585f8f3156b	crates/horizon-world/src/json_folder.rs	COMPLETE_STATIC
0919	01-world-core	2754	280abbb0f24fdec613fe2621bc1164ef3ca5b109	crates/horizon-world/src/lazy_json.rs	COMPLETE_STATIC
0920	01-world-core	6014	80939032b871d6086374b5e6975cee58501224a0	crates/horizon-world/src/level/block_entity_neighbor_tests.rs	COMPLETE_STATIC
0921	01-world-core	640	894a3ecabdcb01c15952b8249ccb515210d5b06d	crates/horizon-world/src/level/block_entity_neighbors.rs	COMPLETE_STATIC
0922	01-world-core	12662	4fefdcfe6deb249d2e4d933a9e06976c97e950ab	crates/horizon-world/src/level/block_maps.rs	COMPLETE_STATIC
0923	01-world-core	5843	42ca00987e8e0fddca031c5d425b01d77fdf6edc	crates/horizon-world/src/level/block_maps_tests.rs	COMPLETE_STATIC
0924	01-world-core	53700	00f93008280f67c8c98b6603609320dddf191092	crates/horizon-world/src/level/bonemeal.rs	COMPLETE_STATIC
0925	01-world-core	20210	1698e35c1314c1abbc89ac0c538105d317bd4253	crates/horizon-world/src/level/buckets.rs	COMPLETE_STATIC
0926	01-world-core	2323	ca5b844aafd3591a37dc565b91beaefadc823e16	crates/horizon-world/src/level/cake_tests.rs	COMPLETE_STATIC
0927	01-world-core	3297	72ece80f60d78f6655178bab316667ffe9ca9201	crates/horizon-world/src/level/creaking.rs	COMPLETE_STATIC
0928	01-world-core	42756	e94d1fbe99c97ceb90da59a45c803ee03a6e2668	crates/horizon-world/src/level/data/cache.rs	COMPLETE_STATIC
0929	01-world-core	5379	9fa45c6efc9d45e0ad057103ba3bb726c022004e	crates/horizon-world/src/level/falling.rs	COMPLETE_STATIC
0930	01-world-core	14557	4071bbedb480cd50e7d7ce48cfee50c3680f0b14	crates/horizon-world/src/level/feature_world.rs	COMPLETE_STATIC
0931	01-world-core	7590	5805ca3432483907553e070a313fed9ef000cf29	crates/horizon-world/src/level/fertile_tests.rs	COMPLETE_STATIC
0932	01-world-core	10422	577491323e3b41036b5e44f6775f9ab9d929a3b2	crates/horizon-world/src/level/fire_tests.rs	COMPLETE_STATIC
0933	01-world-core	5447	21029a94d9369d66c45596a15cad7816e7f9e8f2	crates/horizon-world/src/level/fire_tick_tests.rs	COMPLETE_STATIC
0934	01-world-core	19320	42b983370e7bea0e0efe2cecf72ca9ea2680a5fe	crates/horizon-world/src/level/growth.rs	COMPLETE_STATIC
0935	01-world-core	35979	e629e71b2fc8e33bf2d658b5f849a75b485b5154	crates/horizon-world/src/level/growth_tests.rs	COMPLETE_STATIC
0936	01-world-core	33197	ed843e6dd4b1cdc4e95c14fabda3726751721caf	crates/horizon-world/src/level/hooks.rs	COMPLETE_STATIC
0937	01-world-core	4177	772a98901d495ff2195a337d893ba67546706c04	crates/horizon-world/src/level/infiniburn_tests.rs	COMPLETE_STATIC
0938	01-world-core	44141	5fc58b7b70c645433c9ae2bae777b1ab2453bfa7	crates/horizon-world/src/level/interact.rs	COMPLETE_STATIC
0939	01-world-core	5422	7a34fccefcd49dd0faabc5b22f467c05d1f80944	crates/horizon-world/src/level/orientation.rs	COMPLETE_STATIC
0940	01-world-core	11478	79ddc9eb67f5b8161f6a16ba775ea75b76bad7d9	crates/horizon-world/src/level/piston_carry_tests.rs	COMPLETE_STATIC
0941	01-world-core	1717	8569e4612f1d32f64f9768f15301f2b10e05b549	crates/horizon-world/src/level/piston_reactions.rs	COMPLETE_STATIC
0942	01-world-core	6797	b388935ad4ebce4997d3abcb636a57f7d44353ef	crates/horizon-world/src/level/portal.rs	COMPLETE_STATIC
0943	01-world-core	22781	54abdc81613a98818a8b2f5b0c39e9da844ea6de	crates/horizon-world/src/level/portal_travel.rs	COMPLETE_STATIC
0944	01-world-core	28901	5fa63a8e72ec9a421b267d32ef5bbfeb49200446	crates/horizon-world/src/level/rails.rs	COMPLETE_STATIC
0945	01-world-core	65017	e2c6e23114b7657d77014222fd574e7e8222260a	crates/horizon-world/src/level/redstone.rs	COMPLETE_STATIC
0946	01-world-core	8046	b7cc9d6b621be93408c936d1496d0f6474103741	crates/horizon-world/src/level/redstone/experimental.rs	COMPLETE_STATIC
0947	01-world-core	11334	02972991a049af631ef9e150426a9edd9b5f6a9e	crates/horizon-world/src/level/removal.rs	COMPLETE_STATIC
0948	01-world-core	32432	b5023b13323946265f777754ff3aefb4e5446451	crates/horizon-world/src/level/sculk.rs	COMPLETE_STATIC
0949	01-world-core	53134	bee992d7aa6a82809e1636e054595d140f2f8b79	crates/horizon-world/src/level/shapes.rs	COMPLETE_STATIC
0950	01-world-core	8291	f060fa530ae6665d61a9b05d5a4989e6750c46cb	crates/horizon-world/src/level/shelf.rs	COMPLETE_STATIC
0951	01-world-core	3633	85816d88b87acd0a903474414aa6e12aae3fc391	crates/horizon-world/src/level/signal_access.rs	UNREVIEWED
0952	01-world-core	1610	95b7130d7532ae06d41b0aa2330a06b116625fd1	crates/horizon-world/src/level/signals.rs	UNREVIEWED
0953	01-world-core	14694	b736484454544247002b48309a42d7eaf5de1650	crates/horizon-world/src/level/speleothem.rs	UNREVIEWED
0954	01-world-core	28043	3e7b6c7dec919e82b7f7856d9dc0d25c5cb566c8	crates/horizon-world/src/level/survive.rs	UNREVIEWED
0955	01-world-core	6486	1a739cef244995418502ca76b79ca76f46ac3848	crates/horizon-world/src/level/survive_tests.rs	UNREVIEWED
0956	01-world-core	161883	2d07b5b9cf03f15c07f2e76f59ccd0e48eb79244	crates/horizon-world/src/level/tests.rs	UNREVIEWED
0957	01-world-core	1549	621198768d771a505d06e3e5fd6a7a825222c7ca	crates/horizon-world/src/level/tests/barrel.rs	UNREVIEWED
0958	01-world-core	4658	07efb06c70b3dcfae9cc82c2324a279976be8cd6	crates/horizon-world/src/level/tests/connections.rs	UNREVIEWED
0959	01-world-core	1812	58ddc54d061a4d40e6dfb3ae3e4962f636c43367	crates/horizon-world/src/level/tests/fluid_tick.rs	UNREVIEWED
0960	01-world-core	1728	737124f19224c515d18d431959230c51b2be06cd	crates/horizon-world/src/level/tests/interact.rs	UNREVIEWED
0961	01-world-core	19042	a0443291434bdf4bcf10d9ffcd76f4699fa98a39	crates/horizon-world/src/level/tests/pistons.rs	UNREVIEWED
0962	01-world-core	60749	ea57f964725f0e2ae74d834fd206e5614f917d69	crates/horizon-world/src/level/tests/redstone.rs	UNREVIEWED
0963	01-world-core	2298	9f01de70b2def00894fecadf1bd16962379994d1	crates/horizon-world/src/level/tests/removal.rs	UNREVIEWED
0964	01-world-core	3300	283c79f7dd7ba95e6d65428e1b9d5f1632de0541	crates/horizon-world/src/level/tests/respawn_anchor.rs	UNREVIEWED
0965	01-world-core	8222	776be293c090ef7d6f65bd80f5000437282f0a29	crates/horizon-world/src/level/tests/state_change.rs	UNREVIEWED
0966	01-world-core	15268	086b66875f5ba405caaaf98bbebedba8e72ecabf	crates/horizon-world/src/level/tests/sticky.rs	UNREVIEWED
0967	01-world-core	16212	2e98c70a4b4e25f4b1e0af7c180df8bb31b8f123	crates/horizon-world/src/level/ticks.rs	UNREVIEWED
0968	01-world-core	9413	a0e11769840219abcdfe86079af5815a8983f25a	crates/horizon-world/src/level/timeline.rs	UNREVIEWED
0969	01-world-core	2214	89bc88f624f449e033a1e837798ef22381d3a9d8	crates/horizon-world/src/liquid_collision.rs	UNREVIEWED
0970	01-world-core	3544	632a414385532fe13226da13d3ad77c62fba6353	crates/horizon-world/src/live_attribute_updates.rs	UNREVIEWED
0971	01-world-core	6767	83e3f1a6541ed9c826ae31f29c32b30919e6f879	crates/horizon-world/src/living_air.rs	UNREVIEWED
0972	01-world-core	29450	6e66959d7b318cea48d087ad278e41271e81111b	crates/horizon-world/src/living_damage.rs	UNREVIEWED
0973	01-world-core	8040	df44dd9e5edcd431cca4e35358b2e4da101b3cc0	crates/horizon-world/src/living_fall.rs	UNREVIEWED
0974	01-world-core	5314	efde153eba5737da3059920e2948c9718262e63f	crates/horizon-world/src/living_fluid.rs	UNREVIEWED
0975	01-world-core	3646	5b071e93f931f43df4a6217f583cc063eee64063	crates/horizon-world/src/living_health.rs	UNREVIEWED
0976	01-world-core	12536	8c95e6c3a95557e2467a954d164bc407bd220ec4	crates/horizon-world/src/living_hurt.rs	UNREVIEWED
0977	01-world-core	2901	cb28df84ca899cb4d5ebddcf6d0114d62aea97a0	crates/horizon-world/src/living_landing.rs	UNREVIEWED
0978	01-world-core	8355	0708f099bab3839c7f140b2b4099c3773d70d799	crates/horizon-world/src/living_motion.rs	UNREVIEWED
0979	01-world-core	869	ae1ecb31ed5a10661beea44be4c3300fe6e00652	crates/horizon-world/src/living_use_flags.rs	UNREVIEWED
0980	01-world-core	158681	9f9574e9789acd342750e36e7f302ba339357129	crates/horizon-world/src/loot.rs	UNREVIEWED
0981	01-world-core	3348	f94541dc64be1a698555035816f14dabbbee690f	crates/horizon-world/src/loot/fill.rs	UNREVIEWED
0982	01-world-core	15671	e3cedba4cc05ffb5bf7342a27effa5676a5e3067	crates/horizon-world/src/loot/holder_sets.rs	UNREVIEWED
0983	01-world-core	1997	592bb1d50226dac4f15981a35e1bce81aa93ebe0	crates/horizon-world/src/loot/load_resources.rs	UNREVIEWED
0984	01-world-core	3488	8adb2bf628b1cd330e750fb9e9e7e992f3b36eb1	crates/horizon-world/src/loot/query.rs	UNREVIEWED
0985	01-world-core	5801	5f867ca66217bb46cd984a5cc5423d81c354db89	crates/horizon-world/src/loot/tags.rs	UNREVIEWED
0986	01-world-core	579	ca44e1c4a4eb62129a409ab30d8d35233c7ff515	crates/horizon-world/src/loot_conditions.rs	UNREVIEWED
0987	01-world-core	6854	177c1c8a6043f7efff2b2fa8838061b5992f22fd	crates/horizon-world/src/loot_fill_tests.rs	UNREVIEWED
0988	01-world-core	3004	254d6a1d10007c432dbe97a166f599338a8171e4	crates/horizon-world/src/loot_query.rs	UNREVIEWED
0989	01-world-core	7606	a8aa879a6cdf128ac5d726157c1495352cc63565	crates/horizon-world/src/loot_query_tests.rs	UNREVIEWED
0990	01-world-core	3790	0b710a4d0e7c5dc5ed7c12c8eb3847710d018bae	crates/horizon-world/src/move_gate.rs	UNREVIEWED
0991	01-world-core	5607	f762ced22f08f7e9cc801e16ad71758ae93e5d72	crates/horizon-world/src/movement_emission.rs	UNREVIEWED
0992	01-world-core	8260	b4dcfb8e2eb38fb411db68b5ebb200dc96588cca	crates/horizon-world/src/movement_properties.rs	UNREVIEWED
0993	01-world-core	3820	7006d05ccd929866ff4b2f0adb107e12e29fd432	crates/horizon-world/src/movement_restitution.rs	UNREVIEWED
0994	01-world-core	4514	39385cc18631514bdc8e8a925b34cbea34470c22	crates/horizon-world/src/movement_statistics.rs	UNREVIEWED
0995	01-world-core	3597	d42f5d00896ecfe1150a70a08ef0b95cce41e9ef	crates/horizon-world/src/movement_support.rs	UNREVIEWED
0996	01-world-core	28221	88e15465730c1059a1a3b1b56193d0d628513a9e	crates/horizon-world/src/native_load_context.rs	UNREVIEWED
0997	01-world-core	1915	c80e4574564944fe681b7ce8519abeed91448f5c	crates/horizon-world/src/native_load_context/recipe_properties.rs	UNREVIEWED
0998	01-world-core	2847	4522ef0b3ffcb124d4fc5239bcfe2b40f8fbf3d9	crates/horizon-world/src/native_load_hook_fixtures.rs	UNREVIEWED
0999	01-world-core	2538	17645ab7099c358163b41a7fa824c015d679f1e6	crates/horizon-world/src/native_load_hooks.rs	UNREVIEWED
1000	01-world-core	6669	d36f919a2c83e8e86d2a2003b9cf2a96ba83e37d	crates/horizon-world/src/native_worldgen_hooks.rs	UNREVIEWED
```
