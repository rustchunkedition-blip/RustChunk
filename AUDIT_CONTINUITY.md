# RustChunk — Current Continuity

## Project mode
**Fresh start.** Do not import Old audit numbering, Ledger entries, Index rows, QA counts, media entries, or implementation decisions. Old remains read-only.

## Repositories and branches
- New RustChunk: `rustchunkedition-blip/RustChunk`
- Active preparation branch: `audit/initial-review`
- Keep `main` unchanged until explicit user approval.
- User decision (2026-11-29): do not create or change Rulesets or classic Branch Protection rules. User inspected both settings pages; none existed. Formal absence is accepted; use Protocol §10 operational safeguards only.
- Old RustChunk: `imamirhosein/RustChunk`; strictly read-only.
- Starling reference: `rustchunkedition-blip/starling-fork`; read-only at the pinned commit below.

## Pinned Starling reference
- Commit: `0e5bb58a44efa8e38ee067172a11e3c573829976`
- Recursive tree: `6acb102d50d80693b093ea955441659e2e438a09`
- Inventory: 12,916 entries, complete and not truncated at setup.
- Snapshot identifies Starling v0.9.0 and Minecraft Java Edition 26.3.
Re-fetch and verify the pin before source study.

## Confirmed target and goal
- Target: **Minecraft Java Edition 1.20.1 Vanilla**.
- Goal: playable Android game using the simplest technically reliable route.
- Reference device: **Samsung Galaxy A22 4G, 6 GB RAM, 128 GB storage**.
- Starling is an Android-oriented project derived from Horizon, whose primary project is for PC. No suitable existing Starling release is known to run 1.20.1. Comprehensively study/document Starling files and architecture, then port/rewrite as required for 1.20.1 Vanilla.
- Do not assume Starling 26.3 is compatible with 1.20.1 or silently switch the first target to Forge.

## Remaining discovery decisions
First playable boundary and stability criteria; Android minimum API/ABIs; Java/runtime arrangement; native boundaries; rendering/input; packaging; distribution; licensing; asset acquisition; update model.

## Review authorization model
| Authorization | Source files | Checkpoints |
|---|---:|---:|
| Ordinary | 50 | 2 × 25 |
| Exceptional | 100 | 4 × 25 |
| Global | 200 | 8 × 25 |

At every 25-file checkpoint, complete records and relevant documents, commit to the audit branch, read back changed files, and pass SHA/size/content/schema/Index-Ledger/EOF checks before continuing. Current verified progress before the new grant: IDs 0001–0900 are 900/900 COMPLETE_STATIC; all 36 completed checkpoints have passed read-back QA. The active Ordinary authorization 0901–0950 has two checkpoints, 0901–0925 and 0926–0950. A checkpoint is not a new-authorization boundary. Complete both checkpoints before closing this 50-file grant; do not inspect IDs 0951–1000.

Each source file receives one review record. **Exactly one Ledger file covers each 200-ID window, not each 100-file grant.** The canonical windows are `AUDIT_LEDGER_1_200.md` (0001–0200), `AUDIT_LEDGER_201_400.md` (0201–0400), `AUDIT_LEDGER_401_600.md` (0401–0600), `AUDIT_LEDGER_601_800.md` (0601–0800), and `AUDIT_LEDGER_801_1000.md` (0801–1000). The current 0801–0900 grant fills only the first half of the 0801–1000 window; IDs 0901–1000 require a separate explicit grant. Each 25-file checkpoint commits an updated cumulative version of that same file. The filename states the full 200-ID window, not the number of records present. Maximum capacity remains 200 records.

## Completed work and limitations
- Old study was limited to branch `starling-1.20.1-port-audit`, read-only.
- That branch had 104 tree entries: 85 files (67 non-Ledger, 18 Ledger).
- Non-Ledger file contents were examined. Only one Ledger sample, `AUDIT_LEDGER_3601_3800.md`, was read; it contained IDs 3601–3700 (100 records). Other Ledger contents and historical 1–3700 records were not reread.
- Old QA evidenced the three authorization levels and 25-file checkpoints; its standalone protocol did not consolidate them accurately.
- Two static review checkpoints cover 50 Starling files, IDs 0001–0050, now consolidated into the single canonical `AUDIT_LEDGER_1_200.md`. Historical commits preserve the earlier split-file snapshots; the split files are removed from the active tree. This is not a runtime/build/test assessment. No pillar is approved or implemented.
- No build, test, APK, device launch, gameplay, Forge, or multiplayer result is claimed.

## Lessons retained
Pin repository/commit/tree/path/blob SHA/byte size; read text through EOF; validate all 15 Ledger fields and values; keep QA append-only; verify Index/Ledger alignment; separate decisions from qualifiers; don't claim video review without playback; verify actual ranges; distinguish static inspection from executed tests; commit and read back each checkpoint.

## Current stage — verified 2026-12-04

**Prior completed work:** IDs 0001–0900 are 900/900 `COMPLETE_STATIC`; all 36 prior checkpoint read-back QA gates PASS. Exceptional authorization 0801–0900 is closed at 100/100.

**Active grant:** Ordinary 50, IDs 0901–0950, explicitly authorized 2026-12-04. At scope freeze, 0/50 source files have been reviewed; next checkpoint is 0901–0925, followed by 0926–0950. Do not fetch or inspect IDs 0951–1000.

- Repository: `rustchunkedition-blip/RustChunk`; working branch: `audit/initial-review`.
- Pre-freeze audit HEAD: `f8b2e22e289475668e4db7da10a24ecbc804fe07`; `main` remains unchanged at `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`.
- Starling source pin: `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`; recursive tree `6acb102d50d80693b093ea955441659e2e438a09`; 12,916 entries, complete and untruncated.
- Master Register: 950 contiguous unique selected IDs; 900 `COMPLETE_STATIC`, 50 `UNREVIEWED` for active grant 0901–0950. Selection group `01-world-core`, first 50 remaining `.rs` blobs in case-sensitive ordinal path order under `crates/horizon-world/src/**` after excluding 0001–0900.
- Current Ledger window: `AUDIT_LEDGER_801_1000.md`; 100 completed records 0801–0900; 50 newly authorized records remain to be added after source review and checkpoint QA.
- Backup policy: create one milestone backup only after the entire 1,000-ID window is completed, reconciled and independently QA-verified. No backup at 900 or 950.
- Formal branch protections and rulesets remain absent by user choice; do not create or change them.
- Static review only; no build, APK, installation, device launch or gameplay is implied by this grant.

## Resume rules
1. Re-read this document and `AUDIT_PROTOCOL.md`.
2. Re-fetch audit branch HEAD and confirm `main` is unchanged.
3. Re-verify Starling source pin and tree.
4. Check `AUDIT_QA_LOG.md` for the last event.
5. Current active authorization is Ordinary 50, IDs 0901–0950; next checkpoint is 0901–0925. Complete all 50 sources through checkpoints 0901–0925 and 0926–0950. Do not inspect IDs 0951–1000 without a separate explicit grant.
## User operating rules — durable

- An explicit grant of N files means complete all N. Current active grant: Ordinary 50, IDs 0901–0950. Complete both checkpoints 0901–0925 and 0926–0950, then close the grant. Do not infer IDs 0951–1000.
- Each 25-file checkpoint is a mandatory Git commit/read-back/QA boundary, not a permission boundary or stop signal. Following PASS, proceed automatically to the next 25 files without asking the user again.
- If QA fails, repair that same checkpoint, log the correction, re-read and pass QA, then continue the same authorization. Do not skip ahead or claim PASS before verification.
- End only when the exact authorized count is complete, the user explicitly stops, or an unresolved blocker genuinely prevents safe/accurate work. A routine checkpoint is not a blocker.
- The number in each future grant controls exactly: 100 means 100; 200 means 200. A typical preference for 100-file grants is not blanket permission for future work.
- Follow all six collaboration controls: `/NO AUTOPILOT`, `/DELIBERATE THINKING`, `/BLINDSPOT`, `/SECONDORDER`, `/REGRET`, `/ANTI_ME`.
- Refresh this continuity record and the relevant protocol/QA record immediately when a durable user decision, correction, authorization or working rule changes. Re-read them at every project resume.

## User collaboration rules — 2026-11-29

- **Exact-scope completion:** An explicit authorization for N source files means complete all N files. Do not stop at a 25-file checkpoint, at a 50-file internal reporting boundary, at 100 within a 200-file grant, or because the work has become lengthy. A checkpoint is only a commit/read-back/QA boundary; it never renews or limits authorization.
- **Checkpoint discipline:** Retain 25-file Git/QA checkpoints. After a failed checkpoint, repair and rerun QA, then continue the already authorized scope; do not silently abandon the remaining grant or ask for renewed permission. Stop at the exact authorized count, or for an actual unresolved blocker, explicit user stop or safety boundary.
- **Future batch sizes:** The user expects future grants to commonly be 100 files, but each task must follow the exact N explicitly granted; never assume a default amount.
- **200-ID Ledger window:** One cumulative Ledger file covers each 200 consecutive IDs, regardless of whether the user issues two 100-file grants or one 200-file grant. For IDs 0001–0200, use `AUDIT_LEDGER_1_200.md`; for 0201–0400, `AUDIT_LEDGER_201_400.md`; for 0401–0600, `AUDIT_LEDGER_401_600.md`; for 0601–0800, `AUDIT_LEDGER_601_800.md`; for 0801–1000, `AUDIT_LEDGER_801_1000.md`.
- **Assistant operating commands:** `/NO AUTOPILOT` (no unapproved scope expansion or irreversible action); `/DELIBERATE THINKING` (deliberate reasoning and sequencing); `/BLINDSPOT` (look for omissions and unsupported assumptions); `/SECONDORDER` (consider downstream consequences); `/REGRET` (prefer reversible/auditable choices); `/ANTI_ME` (do not agree blindly; correct mistakes explicitly).
- **Memory continuity:** Keep project decisions and current progress reflected in the active conversation and durable project documentation. Do not claim account-level Saved Memory changed unless that capability actually confirms a change. Use the audit branch for external project records and leave `main` untouched until separately authorized.


## Active authorization — Exceptional 100 (2026-11-29)
- User explicitly authorized exactly 100 additional source files.
- IDs continue globally: 0201–0300. No reuse or reset of 0001–0200.
- Frozen selection: `STARLING_REVIEW_SELECTION_0201_0300.tsv`; register: `STARLING_SELECTION_REGISTER_0201_0300.md`.
- One 200-record Ledger: `AUDIT_LEDGER_201_400.md`; this grant occupies only its first half, IDs 0201–0300.
- Scope freeze verified against pinned Starling tree: 100 unique paths, each with exact blob SHA and byte size; none overlaps prior 200.
- At scope freeze: 0/100 reviewed. Current reconciled progress: 100/100 COMPLETE_STATIC; source records for all four 25-file checkpoints committed; checkpoints 1–4 read-back QA PASS. The 0201–0300 grant is complete; IDs 0301–0400 remain unauthorized until a separate user grant. The current grant fills only IDs 0201–0300, first half of the 200-ID Ledger 0201–0400. IDs 0301–0400 are outside the current grant and must not be read until a second explicit 100-file authorization.
- Selection focus: game launch, core primitives, protocol, world state, items and assets. At the original scope freeze, 0/100 source contents had been reviewed; the checkpoint records below document subsequent work.
- Source pin unchanged; main remains da9377fbbd1ba7207ed7077c5d29b0d595fa6469.

- Checkpoint 1 (0201–0225): all 25 selected text files read through EOF; long files were read in consecutive chunks of at most 400 lines. Ledger/TSV/QA committed at `b8e42b7f2f44d668dec6c457ba06a29095653db6`; independent read-back QA PASS. No tests/builds/APK/device execution.

- Checkpoint 2 (0226–0250): all 25 selected text files read through EOF; long files were read in consecutive chunks of at most 400 lines. Ledger/TSV/QA committed at `c24508c2714c1ae1692bb12d6aafc54ffb132c26`; independent read-back QA PASS. No tests/builds/APK/device execution.


- Checkpoint 3 (0251–0275): all 25 selected text files read through EOF; long files were read in consecutive non-overlapping chunks of at most 400 lines. Source records and TSV changes committed at `196fce962f2403bed893a7926cfe23c81d0f533f`; read-back QA PASS. Static review only; no Cargo tests/builds/APK/device execution.


- Checkpoint 4 (0276–0300): all 25 selected text files read completely through EOF. Long files were read in consecutive non-overlapping chunks of at most 400 lines. The 25 source records and TSV state transitions have been committed and independently read back; checkpoint 4 QA PASS.
- Static review only: no Cargo tests, fuzzers, benchmarks, builds, APKs or Android device runs have been executed. The active authorization ends at ID 0300; records 0301–0400 remain outside scope.


- Checkpoint 4 read-back QA: **PASS** at commit `d6b514ee8ae2f34dcd2e3066c6bef6eff913d3ae`. All 100 sequential Ledger records (0201–0300), their 15 ordered fields, source paths, source blob SHAs and byte sizes match the 100 frozen TSV rows. All TSV statuses are COMPLETE_STATIC. The audit branch head and parent are correct; `main` remains `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`.
- Authorization disposition: the granted 100-file review is complete. Stop at ID 0300. Do not inspect IDs 0301–0400 until a separate explicit 100-file grant is issued.


## Active authorization — Exceptional 100 (2026-11-29), IDs 0301–0400

- User explicitly granted exactly 100 additional source files. Active IDs are 0301–0400 only.
- Frozen selection: `STARLING_REVIEW_SELECTION_0301_0400.tsv`; register: `STARLING_SELECTION_REGISTER_0301_0400.md`.
- Continue in the one 200-ID Ledger `AUDIT_LEDGER_201_400.md`. Its first half, IDs 0201–0300, is complete (100/100, all four read-back checkpoints PASS); append the new 100 only as IDs 0301–0400.
- Scope freeze verified against the pinned Starling recursive tree: exactly 100 unique paths with matching blob SHAs and byte sizes; zero overlap with the previous 300 reviewed IDs.
- Group counts: 24 client-core, 19 client-input, 15 mobile-controls, 15 world-render-path, 27 GPU-render-pipeline. Focus is client models, input abstraction, touch/HUD controls, world rendering and GPU pipeline.
- At freeze: 0/100 reviewed. Work proceeds in checkpoints 0301–0325, 0326–0350, 0351–0375 and 0376–0400. A checkpoint is a commit/read-back gate, not permission to stop the active 100-file grant.
- Source pin remains `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`, tree `6acb102d50d80693b093ea955441659e2e438a09`. `main` remains `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`.
- IDs 0401–0500 require a new explicit user authorization and must not be inspected yet.
- Static review only unless actual test/build/APK/device execution is separately recorded. No such execution is claimed here.


### Checkpoint 1 — IDs 0301–0325 (review prepared; read-back pending)

- Source records 0301–0325 have been appended to the cumulative 200-record Ledger `AUDIT_LEDGER_201_400.md`.
- All 25 entries have 15 ordered fields, exact source paths, pinned SHA/byte size, explicit EOF coverage and COMPLETE_STATIC state.
- Selection TSV statuses for 0301–0325 are COMPLETE_STATIC; 0326–0400 remain UNREVIEWED.
- Independent read-back QA **PASS** at commit `5649cee82622f79f3148e55dc8f5099dd38a9069`. Checkpoint 2 (0326–0350) is now the next authorized range.


### Checkpoint 2 — IDs 0326–0350 (review prepared; read-back pending)

- Source records 0326–0350 have been appended to `AUDIT_LEDGER_201_400.md`.
- All 25 entries have 15 ordered fields, exact source paths, pinned SHA/byte size, explicit EOF coverage and COMPLETE_STATIC state.
- Selection TSV statuses for 0326–0350 are COMPLETE_STATIC; 0351–0400 remain UNREVIEWED.
- Independent read-back QA **PASS** at commit `a443d8669491e40b1a37cb7f903617b7f94aa15c`. Checkpoint 3 (0351–0375) is now the next authorized range.


### Checkpoint 3 — IDs 0351–0375 (review prepared; read-back pending)

- Source records 0351–0375 have been appended to `AUDIT_LEDGER_201_400.md`.
- All 25 entries have 15 ordered fields, exact source paths, pinned SHA/byte size, explicit EOF coverage and COMPLETE_STATIC state.
- Selection TSV statuses for 0351–0375 are COMPLETE_STATIC; 0376–0400 remain UNREVIEWED.
- Independent read-back QA **PASS** after TSV header repair at `d7155ba30a4d55abb4511a37541196c908161e89`. Checkpoint 4 (0376–0400) is now the next authorized range.


## Verified continuation snapshot — 2026-11-30, checkpoint 4 source records prepared

- Active repository/branch: rustchunkedition-blip/RustChunk, audit/initial-review; parent HEAD before this write: 9a056889855e4315380e909ff1bee660bb9ec564. main was independently read as da9377fbbd1ba7207ed7077c5d29b0d595fa6469 and remains out of scope.
- Source pin: rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976, pinned recursive tree 6acb102d50d80693b093ea955441659e2e438a09.
- Grant 0301–0400: all 100 selected source files have been read completely. Checkpoints 0301–0325, 0326–0350 and 0351–0375 already passed read-back QA; checkpoint 0376–0400 source records are included in this write and awaiting independent read-back.
- Cumulative Ledger: AUDIT_LEDGER_201_400.md continues the same 200-ID window and is expected to contain IDs 0201–0400 after this write. Do not create a new Ledger for IDs 0401–0500.
- Selection TSV STARLING_REVIEW_SELECTION_0301_0400.tsv transitions IDs 0376–0400 to COMPLETE_STATIC; expected final grant state 100/100.
- Checkpoint 4 patterns: range-aware binding identity, capability-driven surface setup, dense resident section indexing/column culling, bounded staging/readback and transactional surface configuration. Advanced mod views, HDR, GPU culling/flattening, driver injection and vendor-specific pipelines remain deferred.
- Static review only. No tests, fuzzing, benchmarks, build, APK, install or Android device/gameplay run is claimed.
- Do not inspect IDs 0401–0500 without a new explicit user grant. Keep main untouched; do not create branch protections/rulesets.


## Final verified state — 2026-11-30, 100-file grant 0301–0400 complete

- Active working repository/branch: `rustchunkedition-blip/RustChunk`, `audit/initial-review`. Checkpoint 4 review commit: `d62d9bd345a3c758da2f7b33e45f384abbebe5e1`, parent `9a056889855e4315380e909ff1bee660bb9ec564`; the following QA documentation commit records the independent PASS.
- `main` remains at `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`. Old repository remains read-only. No branch rulesets/protection were created or changed.
- Starling source pin: `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`, tree `6acb102d50d80693b093ea955441659e2e438a09`.
- Third 100-file grant IDs 0301–0400: **100/100 COMPLETE_STATIC**. Checkpoints 0301–0325, 0326–0350, 0351–0375 and 0376–0400 all passed read-back QA.
- Cumulative 200-ID Ledger `AUDIT_LEDGER_201_400.md`: exactly 200 sequential records 0201–0400, each with 15 ordered fields and COMPLETE_STATIC. Frozen selections for 0201–0300 and 0301–0400 each contain 100 unique rows; combined path set is 200 unique sources and every row matches its Ledger path/SHA/size.
- Key architectural disposition from checkpoint 4: reuse general patterns like range-aware bind caching, capability-driven surface setup, resident section indexing, bounded staging/in-flight work and transactional reconfiguration; defer GPU occlusion/flattening, mod world views, HDR, custom GPU-driver loading and vendor-specific fast paths until a stable 1.20.1 baseline and device measurements justify them.
- Static review only: no Cargo tests, fuzzing, benchmark, build, APK, install or Android device/gameplay run is claimed. Mobile defaults measured/reported for Snapdragon 8 Gen 2 are not evidence for Galaxy A22.
- Do not inspect IDs 0401–0500 without a new explicit user authorization. Implementation remains unauthorized; do not modify `main` before the full audit and explicit approval.



## New exceptional authorization registered — 2026-11-30 (IDs 0401–0500)

- User authorization: exactly 100 files, exceptional tier; scope is IDs 0401–0500 only.
- RustChunk branch before scope-freeze write: `audit/initial-review` HEAD `0d9560e8c3acbdaaa324a61b8ac9b0855c3334b6`; `main` `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`, unchanged.
- Starling source pin: `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`; recursive tree `6acb102d50d80693b093ea955441659e2e438a09`, 12,916 entries and not truncated.
- Three prior selection TSVs contain exactly 400 sequential IDs and 400 unique source paths. All 400 prior rows were rechecked against the pinned tree.
- New frozen set: 100 next unreviewed blobs under `crates/horizon-client-render/src/gfx/**`, case-sensitive ordinal order after subtracting all prior paths. Selected path/SHA/byte-size values match the pinned recursive tree; no duplicates or overlap.
- Selection artifacts: `STARLING_REVIEW_SELECTION_0401_0500.tsv` and `STARLING_SELECTION_REGISTER_0401_0500.md`.
- New 200-ID Ledger: `AUDIT_LEDGER_401_600.md`; only IDs 0401–0500 are currently authorized. IDs 0501–0600 remain unauthorized.
- Checkpoints: 0401–0425, 0426–0450, 0451–0475, 0476–0500. Scope freeze means 0/100 source reviews complete; do not report the files as reviewed until their records pass source EOF and QA checks.
- This authorization follows the completed 100/100 grant 0301–0400. It does not authorize changes to `main`, GitHub rulesets/protection, the old repository, or the pinned Starling source.


## Exceptional authorization 0401–0500 — checkpoint 1 staged (2026-11-30)

- IDs 0401–0425: 25 files read completely through EOF, blob SHA and byte size verified against the frozen TSV and pinned source tree.
- Long files read as consecutive non-overlapping chunks no larger than 400 lines: 0402 (1067 lines), 0407 (586), 0409 (489), 0410 (437), 0415 (889), 0417 (711), 0422 (739), 0425 (1104). All final chunks reached EOF.
- Ledger `AUDIT_LEDGER_401_600.md` now has 25 records in the 200-ID window; TSV statuses 0401–0425 COMPLETE_STATIC and 0426–0500 UNREVIEWED.
- Checkpoint read-back QA is pending. No tests/builds/APKs/installs/device runs are claimed.


- QA repair before checkpoint 1 PASS: post-commit read-back detected blank Ledger headings; all 25 headings were rebuilt from the frozen ID-to-path TSV mapping and must be re-read before PASS.


- **Checkpoint 1 read-back QA PASS — 2026-11-30:** IDs 0401–0425 are COMPLETE_STATIC, 25 fifteen-field records with headings matching TSV, all source SHA/byte sizes match the pinned tree; 0426–0500 remain pending. Main remains unchanged. Proceed to 0426–0450.


## Exceptional authorization 0401–0500 — checkpoint 2 source review staged (2026-11-30)

- IDs 0426–0450: all 25 files completely read through EOF; source SHA and byte size match frozen TSV/pinned source.
- Large files were fetched in contiguous, non-overlapping chunks no greater than 400 logical lines: entity_skin.rs; frame_gen.rs; interpolation.rs/wgsl; optical_flow.rs/wgsl; gpu_culling.rs (3,554 lines); gpu_culling.wgsl; hdr.rs (2,308 lines); hdr_written_tests.rs (1,230 lines); hud_coverage.rs.
- Ledger has 50 records (0401–0450); TSV status 50 COMPLETE_STATIC and 50 UNREVIEWED (0451–0500). 0501–0600 remain unauthorized.
- Read-back QA pending. Embedded test source was not executed; no tests/builds/APKs/installs/device gameplay are claimed.


- **Checkpoint 2 read-back QA PASS — 2026-11-30:** IDs 0426–0450 complete. Cumulative grant 0401–0450 = 50/100. Ledger 50 records, each 15 fields; TSV first 50 COMPLETE_STATIC, last 50 pending; source evidence verified. Main unchanged. Next checkpoint 0451–0475.


## Exceptional authorization 0401–0500 — checkpoint 3 source review staged (2026-11-30)

- IDs 0451–0475: 25 sources read completely through EOF, SHA and exact byte size match frozen selection and pinned source tree.
- Large sources read in contiguous non-overlapping ranges no larger than 400 lines: late_sky/tests.rs, lightning/tests/mod.rs, linear_blend_tests.rs, lod.rs, mod_pipelines.rs, native_material.rs, native_pack.rs, native_post.rs, native_shadow.rs, occlusion.rs, oit.rs, pack_atlas.rs, fade/midpoint/source-ownership tests, pack_center_depth.rs.
- Cumulative Ledger records 0401–0475 (75/200 window and 75/100 grant); TSV 75 COMPLETE_STATIC, 25 pending. IDs 0501–0600 remain unauthorized.
- Read-back QA pending. Tests in source were inspected, not executed; no build/APK/install/device gameplay was performed.


- **Checkpoint 3 read-back QA PASS — 2026-11-30:** IDs 0451–0475 complete; grant cumulative 75/100. Ledger 75 sequential records and 15 fields each; TSV 75 COMPLETE_STATIC and 25 pending; pinned source metadata and changed artifact read-back match. Main unchanged. Next 0476–0500.


## Exceptional authorization 0401–0500 — checkpoint 4 source review staged (2026-11-30)

- IDs 0476–0500: all 25 sources read fully through EOF; each selected SHA and exact byte size matches the frozen TSV and pinned recursive source tree.
- Long files: pack_entities.rs 1–1874; pack_images.rs 1–644; pack_post.rs 1–6709 (16 consecutive chunks, max 400 lines); depth_test.rs 1–949; destination_tests.rs 1–567. Other source files fit a single complete fetch (or were read in consecutive chunks where applicable).
- Ledger now contains 100 records 0401–0500 in the one 200-ID window 0401–0600. TSV statuses: 100 COMPLETE_STATIC; 0 UNREVIEWED. IDs 0501–0600 remain outside current authorization.
- Checkpoint 4 read-back QA pending. Test source was inspected only; no build, test, APK, install or device gameplay is claimed.


## Exceptional 100-file authorization COMPLETE — 2026-11-30

- IDs 0401–0500: 100/100 COMPLETE_STATIC; checkpoints 1–4 PASS.
- Canonical 200-ID ledger: `AUDIT_LEDGER_401_600.md`, with 100 current records 0401–0500. The second half 0501–0600 is not authorized and remains absent.
- Selection TSV has one header, 100 unique ordered source paths, all COMPLETE_STATIC; all paths/SHA/bytes match the immutable source tree `6acb102d50d80693b093ea955441659e2e438a09` at source commit `0e5bb58a44efa8e38ee067172a11e3c573829976`.
- Four checkpoint PASS entries: 0401–0425, 0426–0450, 0451–0475 and 0476–0500.
- Content commit `ec4a22bb7ab27a34a20c39a890aa7dd1d92aea80`; expected parent is prior CP3 PASS `02664d12b301cc14c333e62d9d11c12034444331`. Branch `main` remains `da9377fbbd1ba7207ed7077c5d29b0d595fa6469` unchanged.
- Only static source review was performed; no tests/build/APK/install/gameplay were executed.


## New exceptional authorization registered — 2026-11-30 (IDs 0501–0600)

- User grant: exactly 100 additional files, exceptional tier, IDs 0501–0600.
- Pre-write branch guard: `audit/initial-review` HEAD `778e7f92d458733991b54b6142f91e1122e80074`; `main` `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`.
- Source pin: `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`; tree `6acb102d50d80693b093ea955441659e2e438a09`, 12,916 entries, not truncated.
- Previous selections: exactly 500 sequential IDs and 500 unique source paths; every prior path/SHA/byte-size triple was rechecked against the pinned tree with zero mismatch.
- Selection scope expands from `src/gfx/**` to `crates/horizon-client-render/src/**`, taking the next 100 unreviewed paths in ordinal order after excluding the prior 500 paths. The remaining 60 gfx files are included before broader client-render source modules according to path order.
- New artifacts: `STARLING_REVIEW_SELECTION_0501_0600.tsv`, `STARLING_SELECTION_REGISTER_0501_0600.md`.
- Ledger remains `AUDIT_LEDGER_401_600.md`; this grant fills only 0501–0600, second half of the 200-ID window.
- All 100 rows initially UNREVIEWED; four checkpoints 0501–0525, 0526–0550, 0551–0575, 0576–0600.
- IDs 0601 onward remain unauthorized.


## Exceptional 100-file authorization 0501–0600 — checkpoint 1 staged (2026-11-30)

- IDs 0501–0525: all 25 selected files fully read through EOF. Long files used contiguous, non-overlapping chunks <=400 lines: assets.rs (699), atlas_sources.rs (715), audio.rs (3,457), auth.rs (1,014), ban_notice.rs (407), biome.rs (1,264), block_entities.rs (1,392), block_entity_anim.rs (1,050), block_entity_cem.rs (644), block_entity_render.rs (about 4,950), block_entity_render_tests.rs (1,570); other files fit one range.
- Every source blob SHA and exact byte size matches the frozen TSV and pinned recursive tree.
- Ledger now contains 125 consecutive records 0401–0525 in `AUDIT_LEDGER_401_600.md`; current grant TSV rows 0501–0525 COMPLETE_STATIC (25), 0526–0600 UNREVIEWED (75).
- Test code in selected files was inspected only, not executed. No build/APK/install/device run.
- Checkpoint 1 read-back QA pending.


- **Checkpoint 1 read-back QA PASS — 2026-11-30:** IDs 0501–0525 complete; current grant cumulative 25/100. Ledger has 125 sequential records 0401–0525 with 15 populated fields each; TSV has 25 COMPLETE_STATIC and 75 pending. Source metadata and five changed artifact SHAs verified. Main unchanged. Next checkpoint 0526–0550.


## Exceptional 100-file authorization 0501–0600 — checkpoint 2 staged (2026-11-30)

- IDs 0526–0550: all 25 sources read through EOF. Long files used sequential, non-overlapping chunks <=400 lines: bluemap.rs (2,109), bluemap_detect.rs (452), brewing.rs (1,017), chat.rs (2,403), chat_tests.rs (1,421), collisions.rs (1,200), connected.rs (1,401), containers.rs (1,131), core_shader.rs (1,008), glsl_fixups.rs (712); CIT, assets, block-entity model and tests also reached EOF.
- All 25 source SHA and exact bytes match TSV and pinned source tree.
- Ledger now contains 150 sequential records 0401–0550; current grant TSV first 50 COMPLETE_STATIC and last 50 UNREVIEWED.
- Embedded tests were inspected but not executed; no test/build/APK/install/device gameplay.
- Checkpoint 2 read-back QA pending.


- **Checkpoint 2 read-back QA PASS — 2026-11-30:** IDs 0526–0550 complete; cumulative current grant 50/100. Ledger has 150 sequential records 0401–0550; TSV has 50 COMPLETE_STATIC and 50 pending. Pinned source metadata and all five artifact SHA values verified. Main unchanged. Next checkpoint 0551–0575.


## Exceptional 100-file authorization 0501–0600 — checkpoint 3 staged (2026-11-30)

- IDs 0551–0575: all 25 selected sources were read completely through EOF. Long files used contiguous, non-overlapping chunks <=400 lines: crash.rs (994), datapack.rs (2,220), effects.rs (987), environment.rs (1,583), extras.rs (1,005), extras_ui.rs (571), fog.rs (911), font.rs (1,986), fusion.rs (648); fluid_models.rs (499) and other sources reached EOF as well.
- Each source SHA and byte size matched the frozen TSV and pinned Starling tree. The final five sources are tests/format helper files under pack_post; their embedded test code was inspected, not run.
- Ledger now contains 175 sequential records 0401–0575; current grant TSV statuses: 75 COMPLETE_STATIC, 25 UNREVIEWED.
- No test/build/APK/install/device run is claimed. Checkpoint 3 read-back QA pending.


## Exceptional 100-file authorization 0501–0600 — checkpoint 3 read-back QA PASS (2026-11-30)

- Content commit `0b0476daf6aa646d1753534481b70a5ec2bdd752`, parent `cb4733abef483baadce83a7dface6883d77e5adf`; its exact five-file change set and all five read-back blob SHAs were verified.
- IDs 0551–0575: 25 source blob SHAs and exact UTF-8 byte sizes independently matched the frozen TSV at Starling commit `0e5bb58a44efa8e38ee067172a11e3c573829976`.
- Ledger: 175 sequential records 0401–0575; all 25 new records match TSV paths and contain 15 ordered, populated fields with matching source SHA, size and COMPLETE_STATIC status.
- Grant TSV: 100 unique sequential IDs 0501–0600; 75 COMPLETE_STATIC and 25 UNREVIEWED. The 100 current paths are unique and disjoint from the previous 500 selected paths.
- Audit branch HEAD before the QA entry: `0b0476daf6aa646d1753534481b70a5ec2bdd752`. Main unchanged at `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`.
- Static review only; no tests/build/APK/install/device/gameplay. Next: checkpoint 4, IDs 0576–0600, under the existing authorization.


## Exceptional 100-file authorization 0501–0600 — checkpoint 4 staged (2026-11-30)

- IDs 0576–0600: all 25 sources read through EOF from Starling commit `0e5bb58a44efa8e38ee067172a11e3c573829976`; source SHA and exact UTF-8 bytes match the frozen selection metadata.
- IDs 0576–0596 are primarily shader-pack regression fixtures. They cover attachment sizing/format conversion, sampler fallback, sky/weather/depth behavior, terrain routing, render-target replacement, GLSL uniform typing and compute dispatch limits. Embedded tests were inspected but not run.
- IDs 0597–0600 are implementation modules: shadow resource allocation/clear lifecycle; vanilla sky geometry and per-frame celestial uniforms; custom texture format conversion/upload and stage binding; asynchronous GPU timestamp/statistics capture with bounded samples.
- Ledger is expected to contain 200 sequential records 0401–0600 after this content commit. Current grant TSV is expected to show 100 COMPLETE_STATIC rows once the checkpoint commit is applied.
- **Checkpoint 4 read-back QA pending.** Do not mark the grant complete until independent verification of commit ancestry, changed artifacts, source metadata, Ledger field schema and unchanged main.
- Static review only; no tests/build/APK/install/device/gameplay.


## Exceptional 100-file authorization 0501–0600 — COMPLETE, checkpoint 4 read-back QA PASS (2026-11-30)

- Checkpoint 4 IDs 0576–0600 passed independent read-back QA. Content commit `6e06ac70bc0233b9a30583b5f5a40d5526bec34a`, parent `4e34cb6586759da4d2a7cafde0968ca13b5e63ac`; exact five-file change set verified.
- All 25 new sources match the frozen Starling commit SHA and exact UTF-8 byte size. The long timing module was range-read through EOF.
- Ledger now contains 200 sequential records 0401–0600; each new record contains 15 ordered, populated fields matching the TSV and source metadata.
- Grant TSV 0501–0600: 100/100 COMPLETE_STATIC. Across all selection manifests 0001–0600: 600 unique IDs and 600 unique paths, no duplicates.
- QA PASS is independently read back in the QA log, index and continuity records. Audit branch before this QA entry: `6e06ac70bc0233b9a30583b5f5a40d5526bec34a`. Main unchanged at `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`.
- No new ID is authorized after 0600. Wait for a new explicit user authorization before beginning another range.
- Static review only; no tests/build/APK/install/device/gameplay.


## Active exceptional authorization — 0601–0700 (2026-12-01; scope frozen)

- User explicitly authorized exactly 100 additional files: IDs 0601–0700. This authorization is active and must be completed in full unless a genuine blocker or explicit stop occurs.
- Pre-freeze Git guards: `audit/initial-review` HEAD `36a0dddab6166d671c3f29aeb18a459e0c092d9b`; `main` `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`. Re-fetch both before every write; never change `main`.
- Source pin revalidated: `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`; recursive tree `6acb102d50d80693b093ea955441659e2e438a09`, 12916 entries, 11727 blobs, not truncated.
- Previous selection manifests 0001–0600 contain 600 sequential IDs and 600 unique paths. Every prior path/SHA/byte-size tuple matches the immutable pinned tree; no prior duplicates or mismatches.
- New frozen selection: `STARLING_REVIEW_SELECTION_0601_0700.tsv`; exactly 100 unique unreviewed paths, all under `crates/horizon-client-render/src/**`, the next paths in case-sensitive ordinal order after subtracting the previous 600. All path/SHA/size tuples match the pinned tree. 160 paths remain unselected in that subtree.
- File types: 76 rs, 8 wgsl, 1 inc, 1 txt, 14 png. The PNG files require actual binary/image inspection and LICENSE.txt requires a complete license review; none may be called reviewed from metadata alone.
- New 200-ID Ledger: `AUDIT_LEDGER_601_800.md`. This active grant fills only its first half (0601–0700); 0701–0800 remain unauthorized.
- Four checkpoints: 0601–0625, 0626–0650, 0651–0675 and 0676–0700. Stop at each checkpoint only until its independent read-back QA passes, then continue the same authorization.
- Current progress at scope freeze: 0/100 source files reviewed; TSV statuses 100 UNREVIEWED. First checkpoint is 0601–0625.
- No tests/build/APK/install/device/gameplay results are claimed.

## Exceptional authorization 0601–0700 — checkpoint 1 (0601–0625), content staged for QA

- User grant remains exactly 100 files: IDs 0601–0700; only frozen TSV paths may be reviewed.
- Source pin: `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`; tree `6acb102d50d80693b093ea955441659e2e438a09`.
- Checkpoint 1 source review is complete for 25/25 IDs 0601–0625. Each file was fetched at the pinned commit, its SHA matched the frozen TSV/tree, exact byte size matched the pinned tree, and full text was read to EOF. Long files used contiguous, non-overlapping chunks no larger than 400 lines, including 0601, 0605, 0608, 0610, 0611, 0612, 0615 and 0625.
- The 25 detailed records are appended to `AUDIT_LEDGER_601_800.md`; selection TSV rows 0601–0625 now COMPLETE_STATIC. IDs 0626–0700 remain UNREVIEWED (75).
- Checkpoint findings span pack-only shader uniforms/weather, draw-page batching, title panorama, GPU timing, prepared models, experimental ray-query scenes, screenshots, fade encoding, regression tests, sky, GLES texture sampling, transparency sorting, frustum culling and visbuffer.
- Candidate core-renderer follow-up: target-version 1.20.1 translucency sorting, frustum/depth planes, section fade and sky behavior. Keep all pack/ray-query/visibility-buffer and diagnostic code optional.
- Risk register includes screenshot path TOCTOU/root trust, prepared-model input/range validation, page-run integer/group bounds, ray-scene configuration bounds and visbuffer page/resource limits.
- No tests or builds were run; test files were inspected only. No APK, install, device execution or gameplay is claimed.
- Content commit is pending independent read-back QA. Do not start checkpoint 2 until checkpoint 1 read-back passes.

## Exceptional authorization 0601–0700 — checkpoint 2 (0626–0650), content staged for QA

- User grant remains exactly 100 files: IDs 0601–0700. Scope is limited to the frozen manifest.
- Source pin: `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`; tree `6acb102d50d80693b093ea955441659e2e438a09`.
- Checkpoint 2 source review complete for 25/25 IDs 0626–0650. Every file was fetched at the pinned commit, exact source SHA and byte size matched the frozen TSV/tree, and all content was read through EOF. Long files were read in contiguous, non-overlapping ranges no larger than 400 lines: 0626, 0628, 0632, 0633, 0636, 0641 and 0642.
- The 25 detailed records are appended to `AUDIT_LEDGER_601_800.md`; selection TSV rows 0626–0650 now COMPLETE_STATIC. IDs 0651–0700 remain UNREVIEWED (50).
- No binary or image files are in this checkpoint.
- Findings include native weather, WGSL symbol composition, TAA/post processing, render primitives/text, graphics preset/UI, HDR, HUD shader and animation, CIT glint, resource-pack text, lazy pictures, sprite modifiers and HUD kit. Decision counts: 11 Adaptable, 12 Unnecessary, 2 Rewrite required.
- Risk register includes shader-prefix lexical assumptions; quad-count invariant; post-process history and GPU memory; line degeneracy; text depth ordering; HDR/color output contract; sprite-array bounds; animation rectangle/millis assumptions; negative cache invalidation; image dimension/payload arithmetic and modifier UV/offset validation.
- No tests/build/APK/install/device/gameplay results are claimed. Source tests were inspected only.
- Content commit is pending independent read-back QA. Do not start checkpoint 3 until checkpoint 2 read-back passes.

## Exceptional authorization 0601–0700 — checkpoint 3 (0651–0675), content staged for QA

- User grant remains exactly 100 source blobs, IDs 0601–0700; only frozen TSV paths were used.
- Source pin: `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`; tree `6acb102d50d80693b093ea955441659e2e438a09`.
- Checkpoint 3 complete for 25/25 IDs 0651–0675. All 11 text/code files were read through EOF, including long files 0652, 0657, 0658 and 0659 in contiguous <=400-line ranges. The 1,076-byte LICENSE.txt was read fully.
- IDs 0663–0675: all 13 complete PNG blobs were fetched Base64, decoded to PNG, inspected visually and matched to exact pinned SHA/byte size. Dimensions ranged from 9×7 to 64×64; purposes are recipe UI button/icon/background assets.
- MIT text names mezz (2014–2015), requires inclusion of notice; precise per-image provenance is not proven by this file.
- Ledger now contains 75 records (0601–0675), each with 15 fields. TSV statuses 75 COMPLETE_STATIC / 25 UNREVIEWED.
- Canonical Index rows appended for all 25 new records.
- Findings: java_text.rs may accept trailing input after null/strict-list end and mishandles UTF-16 surrogate pairs; hud_overlays.rs has unchecked boss bar enum indices plus viewport/multiplier assumptions; custom HUD helpers require finite/bounded geometry and mobile interaction redesign.
- No tests/build/APK/install/device/gameplay results are claimed. PNG decoding/visual inspection is content inspection, not a game test.
- Content commit is pending independent read-back QA. Do not start checkpoint 4 until checkpoint 3 read-back passes.

## Grant 0601–0700 — checkpoint 4 content commit

- 0676–0700 (25/25) source review is now written to Ledger/Index/TSV. 0676 PNG was decoded/visually inspected. Long text files were read in contiguous <=400-line chunks through EOF.
- All 100 IDs 0601–0700 are COMPLETE_STATIC; 100 unique paths; all path/SHA/exact byte sizes match the pinned Starling source tree.
- Ledger is AUDIT_LEDGER_601_800.md. Only its first half 0601–0700 is authorized/populated; 0701–0800 remain unauthorized.
- Four checkpoint results: 0601–0625 PASS; 0626–0650 PASS; 0651–0675 PASS; 0676–0700 content written, QA pending.
- Main must remain da9377fbbd1ba7207ed7077c5d29b0d595fa6469. No tests/build/APK/install/device/gameplay claimed.

## Master selection register consolidation and pre-1000 global QA — 2026-12-01

- A pre-change backup branch was created: `backup/pre-master-register-20261201`, pointing exactly to the former `audit/initial-review` HEAD `80696b66cee44b1f1997d08aff6ada9303b136a4`. The active `main` branch was not touched.
- The six former Markdown selection/register files and six per-grant TSV manifests were consolidated into one canonical file: `STARLING_REVIEW_MASTER_REGISTER.md`. It contains all six authorization histories, tranche-specific rationale and deterministic rules, all checkpoint boundaries/results, and one continuous 700-row TSV manifest. The 12 former files are superseded on the active branch; their exact pre-consolidation versions remain reachable from the backup branch.
- Early global consistency check before IDs reach 1000: the pinned Starling tree is complete (12,916 entries; 11,727 blobs; 1,189 trees; `truncated:false`). The global selection manifest has exactly 700 sequential IDs (0001–0700), 700 unique paths, six columns per row, and 700 `COMPLETE_STATIC` statuses.
- All 700 selected path/SHA/byte-size tuples match the pinned Starling source tree exactly. All 700 corresponding Ledger records are sequential across `AUDIT_LEDGER_1_200.md`, `AUDIT_LEDGER_201_400.md`, `AUDIT_LEDGER_401_600.md`, and `AUDIT_LEDGER_601_800.md`; each has exactly 15 ordered fields and matches the master manifest on ID, path, SHA, size, and completion state. Zero mismatches.
- Ledger distribution: 200 records in 0001–0200; 200 in 0201–0400; 200 in 0401–0600; 100 in 0601–0800 (IDs 0601–0700 only). The unused IDs 0701–0800 remain absent from the final Ledger window.
- The current detailed Index table for IDs 0601–0700 was independently cross-checked against the matching Ledger/manifest for path, SHA, byte size, decision, Ledger name, and `COMPLETE_STATIC` status; 100/100 matched. The master Register is the scope/authorization source of truth; Index and Ledger retain their separate review-evidence roles.
- Scope boundary: no selection or Ledger records exist for IDs 0701–1000. They remain unauthorized and unreviewed; do not preselect or inspect source files in that range without a separate grant.
- This was a documentation/consistency migration only. No new Starling source content was reviewed; no tests, builds, APK, install, device execution, or gameplay were performed.
- `audit/initial-review` is the only branch changed by the migration. `main` remains `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`.

## Correction: backup policy and new Exceptional authorization 0701–0800 — 2026-12-01

- User correction: no backup was requested at 0700. The prior temporary branch `backup/pre-master-register-20261201` has been deleted by the user; GitHub ref lookup returned 404. Do not recreate it.
- Permanent backup cadence: only at completed 1,000-ID milestones (1000, 2000, 3000, ...). No backup at 700 or between milestones. At each milestone, first finish and independently QA all authorized work, then create/read-back a milestone backup from the verified HEAD. `main` remains untouched.
- User explicitly authorized the next Exceptional 100-file tranche: IDs 0701–0800. Working branch starts at `c1e0fb5166a0ea1dbb0350e1617a03ad461c07d0`; `main` remains `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`.
- Source pin remains `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`, tree `6acb102d50d80693b093ea955441659e2e438a09` (12,916 entries, complete and untruncated).
- 700 previous selection rows are contiguous/unique. In `crates/horizon-client-render/src/**`, 160 unselected blobs remained. IDs 0701–0800 freeze the next 100 by case-sensitive ordinal path order after subtracting all prior 700; 91 `.rs`, 9 `.wgsl`; all path/SHA/size triples come from the pinned tree.
- Append the 100 selection rows to the same `STARLING_REVIEW_MASTER_REGISTER.md` as `UNREVIEWED`. Do not create a new Register or TSV. Append all source evidence to the same `AUDIT_LEDGER_601_800.md`; no new Ledger.
- Four checkpoints: 0701–0725, 0726–0750, 0751–0775, 0776–0800. Complete all 100; commit and independently read back at each 25-file boundary before continuing.
- Current stage at freeze: 0/100 source files reviewed in this grant. IDs 0801+ remain unauthorized. No backup branch should be created before the 1000-ID milestone.
## Exceptional authorization 0701–0800 — checkpoint 1 source review 0701–0725 (2026-12-01)

- IDs 0701–0725: 25/25 selected sources were fetched at the pinned Starling commit, exact SHA matched the frozen master Register, and full content was read through EOF. Long files used contiguous, non-overlapping ranges no larger than 400 lines: 0704, 0709, 0710, 0711, 0718 and 0722.
- Records 0701–0725 appended to `AUDIT_LEDGER_601_800.md`, each with all 15 ordered/populated fields. The master Register rows 0701–0725 are `COMPLETE_STATIC`; 0726–0800 remain `UNREVIEWED`.
- The Index has 25 new canonical rows for IDs 0701–0725 in the same 200-ID Ledger window.
- Findings carried forward: packed-quad helpers rely on caller-enforced matching slice lengths/corner bounds; minimap column scan excludes `min_y`; mipmap API trusts image dimension/pixel-count invariants and mip limits; mod animation parser does not enforce timestamp ordering/range; mod browser treats any version mismatch as an update; model pipeline has schema/identifier/slot-bound validation follow-ups.
- Test-only sources 0701, 0703, 0704, 0706–0708, 0713, 0723–0724 were inspected but not executed. No tests/build/APK/install/device/gameplay were run.
- Four-grant scope remains exactly 0701–0800; next checkpoint is 0726–0750 only after checkpoint 1 read-back QA PASS. No backup is due before the 1000-ID milestone; `main` remains unchanged.
## Exceptional authorization 0701–0800 — checkpoint 1 read-back QA PASS (0701–0725)

- Source review/content commit: `fe5a03311c918ad2ec4ec411e07879ab6cce5312`, parent `695a037d461a91ca914631decd3ad0e1d27b3f4c`.
- Independent read-back verified 25 new Ledger records, each with exactly 15 ordered fields and matching master manifest ID/path/SHA/byte size/COMPLETE_STATIC status; 25 Index rows also match. No discrepancies.
- Ledger now has 125 sequential records 0601–0725 in the single `AUDIT_LEDGER_601_800.md`; 0726–0800 remain unreviewed.
- Checkpoint 1 PASS. Continue immediately with 0726–0750 under the same authorization. No backup before ID 1000; main unchanged.
## Exceptional authorization 0701–0800 — checkpoint 2 source review 0726–0750 (2026-12-01)

- IDs 0726–0750: all 25 selected sources were fetched at the pinned Starling commit, source SHA matched the frozen Master Register, exact bytes matched pinned-tree metadata, and content was read completely through EOF.
- Long sources were read in consecutive, non-overlapping chunks <=400 lines: `mods_screen.rs` (1,598 lines), `multiline_edit.rs` (785), `options_file.rs` (920), `options_ui.rs` (12,067), `options_ui/draw.rs` (649), `options_ui/layout.rs` (1,017), `options_ui_pages.rs` (510) and `own_skin.rs` (563).
- 25 fully populated 15-field records were appended to `AUDIT_LEDGER_601_800.md`; Master Register rows 0726–0750 are now `COMPLETE_STATIC`; Index rows 0726–0750 were appended in the same 200-ID window.
- Findings: mod/registry UI and Horizon hosted pages are optional extension layers; offline username generation affects profile identity and can collide; OIT requires multi-pass projection/depth/format contracts and is expensive; options schema and data-fix thresholds target 26.3, not 1.20.1; large Options UI is over-coupled to Horizon extension/wardrobe/mod systems; multiline editor can underfill replacement input under character limit; custom skin cloud/profile handling needs separate privacy/security scope.
- Source test modules were inspected only and not executed. No tests/build/APK/install/device/gameplay were run.
- Checkpoint 2 content commit pending independent read-back QA. Next checkpoint 0751–0775 may begin only after PASS. No backup before the 1000-ID milestone; main unchanged.
## Exceptional authorization 0701–0800 — checkpoint 2 read-back QA PASS (0726–0750)

- Source review/content commit: `54545e27b8ad0dfdd8f5c4fb85df9edf85c354a0`, parent `b4e306efc3010d9f4df39a0e78d2034d1e316def`.
- Independent read-back verified 25 new Ledger records, each with exactly 15 ordered fields and matching Master Register ID/path/SHA/byte size/COMPLETE_STATIC status; 25 Index rows also match. No discrepancies.
- Ledger now has 150 sequential records 0601–0750 in the single `AUDIT_LEDGER_601_800.md`; 0751–0800 remain unreviewed.
- Checkpoint 2 PASS. Continue immediately with 0751–0775 under the same authorization. No backup before ID 1000; main unchanged.
## Exceptional authorization 0701–0800 — checkpoint 3 source review 0751–0775 (2026-12-01)

- IDs 0751–0775: all 25 selected sources were fetched at the pinned Starling commit, their SHA values match the frozen Master Register, and full source content was read through EOF. Long files used consecutive non-overlapping chunks <=400 lines: `pack_browser.rs` (639 lines), `pack_screen.rs` (2,852), `packs.rs` (3,200), `packs/cache.rs` (1,302), `particles.rs` (6,248), and `particles/polytone.rs` (2,783).
- 25 fully populated 15-field records were appended to the existing `AUDIT_LEDGER_601_800.md`; Master Register rows 0751–0775 now `COMPLETE_STATIC`; 25 Index rows added in the same 200-ID window.
- Findings: resource-pack stack/cache/import architecture is useful but needs 1.20.1 format parity and Android-safe atomic cache/import behavior; online Modrinth, Polytone/OptiFine, pack-format hooks, PBR maps and mod particle groups are optional extensions; core particles require a 1.20.1 registry/protocol/RNG rewrite; particle collision/explosion structures may be adapted after target parity; the combined particle options model explicitly includes post-1.20.1 fields.
- Source test modules were inspected only and not executed. No tests/build/APK/install/device/gameplay were run.
- Checkpoint 3 content commit pending independent read-back QA. Next checkpoint 0776–0800 may begin only after PASS. No backup before the 1000-ID milestone; main unchanged.

## Exceptional authorization 0701–0800 — checkpoint 3 read-back QA PASS (0751–0775)

- Content commit `bf7d8134146095732c1b9f038cf3d59bfcda31c7`, parent `7903a4558a486a45822c655ff8fa16ede4afe0ac`; QA is recorded in a separate follow-up commit.
- Independent read-back verified all 25 Ledger records 0751–0775: exactly 15 ordered/populated fields each, matching Master Register ID/path/SHA/byte size/status. All 25 Index rows match the same metadata and primary decisions.
- Master Register remains 800 contiguous unique rows; grant 0701–0800 is 75 COMPLETE_STATIC / 25 UNREVIEWED. Ledger contains 175 sequential records 0601–0775.
- Checkpoint 3 PASS. Proceed with checkpoint 4, IDs 0776–0800, within the existing authorization. No backup before ID 1000; `main` remains unchanged.


## Exceptional authorization 0701–0800 — checkpoint 4 source review recorded (0776–0800)

- **Source pin:** `rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976`; 25/25 selected files were fetched in full and read through EOF. Exact source SHA and UTF-8 byte size match the frozen Master Register for every ID 0776–0800.
- **Long-file coverage:** `perf_capture.rs` (407 lines), `perf_capture/tests.rs` (686), `post_chain.rs` (2,620), `preedit.rs` (421), `pvp.rs` (1,836), `pvp_hud.rs` (793), `screen_draw.rs` (1,575), and `sculk.rs` (1,021) were re-read in consecutive, non-overlapping chunks of at most 400 lines.
- **Ledger:** appended 25 fully populated, ordered 15-field records 0776–0800 to the existing `AUDIT_LEDGER_601_800.md`; no per-grant ledger/register/TSV was created.
- **Master Register / Index:** IDs 0776–0800 changed from UNREVIEWED to COMPLETE_STATIC; 25 corresponding Index rows appended. The 0701–0800 grant is now 100 COMPLETE_STATIC / 0 UNREVIEWED, subject to independent read-back QA.
- **Findings:** optional Polytone model/post-chain, PvP/HUD extras, profiling and ray-tracing code excluded; particle spawn/tick, POI cache, RNG, Android IME, vanilla post effects, screen widgets/overlays and sculk identified for adaptation or target-version rewrite. Current 26.3 contracts are not accepted as 1.20.1 parity evidence.
- **Static review only:** source test modules were inspected but not executed. No tests/build/APK/install/device/gameplay were run.
- **Next gate:** independently read back all 25 Ledger entries (15 ordered fields), Master Register metadata/status and Index rows; only then mark checkpoint 4 PASS. No backup before the full 1000-ID milestone; `main` must remain unchanged.


## Exceptional authorization 0701–0800 — checkpoint 4 read-back QA PASS (0776–0800)

- Content commit `cc17bfa5cac2484a23f6fcc3732a8eb679ef51b9`, parent `18afe14ddeff090671a73bded367e7cd1236be85`; independent QA is recorded in this separate follow-up commit.
- Verified all 25 new Ledger records 0776–0800: exactly 15 ordered/populated fields each; ID/path/SHA/byte size/completion match the Master Register. All 25 Index rows match path/SHA/size/decision/state.
- Master Register has 800 contiguous unique rows; IDs 0701–0800 are all COMPLETE_STATIC. Ledger has 200 sequential entries 0601–0800.
- All four checkpoints 0701–0725, 0726–0750, 0751–0775 and 0776–0800 are PASS. The Exceptional 100-file authorization is complete.
- `main` remains `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`. No backup ref until the 1000-ID milestone is fully reviewed and independently verified.

## Exceptional authorization 0801–0900 — scope freeze (2026-12-01)

- User explicitly authorized exactly 100 additional sources, IDs 0801–0900. This is the first half of the 200-ID Ledger window 0801–1000; IDs 0901–1000 are not authorized.
- Group `01-world-core`: first 100 unselected `.rs` blobs in case-sensitive ordinal path order under `crates/horizon-world/src/**`, after excluding IDs 0001–0800.
- The metadata-only candidate pool contains 381 unselected Rust source blobs. The 100 selected paths are unique and disjoint from prior selections; their path, SHA and byte-size values are frozen from the pinned Starling tree. No source contents were read during this scope freeze.
- Four checkpoints: 0801–0825, 0826–0850, 0851–0875 and 0876–0900. Continue under the same authorization after each independent PASS.
- Use only `AUDIT_LEDGER_801_1000.md`; do not create per-grant or per-checkpoint Ledger/Register/TSV files.
- Checkpoints 0801–0825, 0826–0850, 0851–0875 and 0876–0900: 100/100 sources read through EOF and recorded; all four independently passed read-back QA. This 100-file authorization is closed. Backup is deferred until the complete and independently QA-verified 1000-ID milestone.


## Checkpoint 0801–0825 — source review completed (2026-12-01)

- IDs 0801–0825 were individually fetched from the pinned Starling commit and read through EOF. Files above 400 logical lines were read in sequential, non-overlapping chunks of at most 400 lines.
- All 25 source paths, SHA values and exact byte sizes match the frozen Master Register and pinned recursive tree.
- The 25 detailed 15-field records are in `AUDIT_LEDGER_801_1000.md`; canonical Index rows map to that Ledger. Master Register statuses 0801–0825 are COMPLETE_STATIC.
- IDs 0826–0900 remain authorized. Next checkpoint: 0826–0850. IDs 0901–1000 remain unauthorized.
- Static review only; no tests, build, APK, installation or device/gameplay execution.


## Checkpoint 0826–0850 — source review completed (2026-12-02)

- After the earlier interruption, all 25 sources 0826–0850 were fetched again from the pinned Starling commit and reread from the first line through EOF. Longer files were read in consecutive, non-overlapping chunks.
- Every path, blob SHA and byte size matched the frozen Master Register and the complete pinned source tree.
- Twenty-five distinct 15-field records were appended to `AUDIT_LEDGER_801_1000.md`; canonical Index rows and Master Register statuses were updated together.
- Checkpoint range 0826–0850 is the second PASS of the current authorization; next range 0851–0875. IDs 0901–1000 remain unauthorized.
- Static review only; source tests were not run; no build, APK, installation, device run or gameplay.


## Checkpoint 0851–0875 — source review completed (2026-12-02)

- IDs 0851–0875 were read through EOF from the pinned Starling source. Longer DataFixer/schema files were read in consecutive, non-overlapping chunks.
- All 25 paths, SHA values and byte sizes match the frozen Master Register and complete pinned source tree.
- The detailed 15-field Ledger records and canonical Index rows are recorded; Master Register statuses 0851–0875 are COMPLETE_STATIC.
- This is checkpoint 3/4 of the same Exceptional 100-file authorization 0801–0900. Next and final checkpoint: 0876–0900. IDs 0901–1000 remain unauthorized.
- Static review only; source tests were not run; no build, APK, installation, device run or gameplay.


## Exceptional authorization 0801–0900 — COMPLETE (2026-12-02)

- The user authorized exactly 100 additional sources, IDs 0801–0900. All four 25-file checkpoints are content-complete and independently read-back QA-verified PASS (see the final QA entry in `AUDIT_QA_LOG.md`). The authorization is closed; no source-review grant is currently active.
- Master Register statuses 0801–0900 are COMPLETE_STATIC; the single cumulative Ledger `AUDIT_LEDGER_801_1000.md` contains 100 detailed 15-field records for this authorized half of its 200-ID window.
- IDs 0901–1000 remain unselected/unreviewed and unauthorized. Do not fetch or inspect their source contents without a separate explicit user grant.
- No backup at 900. The next permitted backup point is only after ID 1000 has also been separately authorized, fully reviewed and independently QA-verified.
- No build, test execution, APK, installation, device run or gameplay was performed.

## Ordinary authorization 0901–0950 — checkpoint 1 completed (2026-12-04)

- Scope of this entry: exactly IDs 0901–0925. IDs 0926–0950 remain authorized but were not fetched or reviewed during this checkpoint.
- All 25 sources were fetched from rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976. Source path, Git blob SHA and exact byte size match the frozen Master Register. Each was read through EOF and recorded in the existing 200-ID Ledger AUDIT_LEDGER_801_1000.md with 15 populated fields.
- Long-file coverage: 0903 (1–400, 401–488), 0924 (1–400, 401–800, 801–1000, 1001–1200, 1201–1325), and 0925 (1–400, 401–494). All range sets are sequential, non-overlapping and through EOF.
- Correction: the earlier exploratory read of 0924 stopped at line 925 and was incorrectly treated as EOF. The full pinned file is 1,325 logical lines; this was corrected before any Ledger record was written.
- Codespace Runner answered a fresh ping and reported workspace /workspaces/RustChunk, branch audit/initial-review, base HEAD 378c451a7e0b69ffb8b25ad2fb64e8d9f89e5bf8, clean and synced. Starling sources are not checked out in that workspace; a temporary 0924 source copy was staged for Runner read-back, verifying 53,700 bytes and SHA-256 0a1e1cdbed2351cb8b6a581ab91a664a941ccbe7be738a387daa408f8fee5095. It was deleted; final Runner git status confirmed clean at the base HEAD.
- Static findings: component-era item defaults/catalog/stack storage/templates need a 1.20.1 rewrite; NeoForge data maps are outside strict Vanilla baseline; inventory/use/durability/bonemeal/buckets are behavioral references pending target parity.
- Checkpoint result after content commit and independent read-back QA: 25/25 COMPLETE_STATIC, 1/2 checkpoints PASS. Next checkpoint: 0926–0950 within the same already-authorized tranche. IDs 0951–1000 remain unauthorized.
- Static review only. No upstream tests, build, APK, installation, Android device run or gameplay were executed. main remains unchanged.

## Ordinary authorization 0901–0950 — checkpoint 2 completed (2026-12-04)

- Scope: exactly IDs 0926–0950, the second and final 25-file checkpoint of the already authorized Ordinary 50 grant. All 25 selected sources were fetched from the pinned Starling commit, read through EOF and recorded in the same cumulative Ledger.
- Every path, Git blob SHA and exact byte size matches the frozen Master Register. The source identities are: 0926 cake_tests.rs; 0927 creaking.rs; 0928 level/data/cache.rs; 0929 falling.rs; 0930 feature_world.rs; 0931 fertile_tests.rs; 0932 fire_tests.rs; 0933 fire_tick_tests.rs; 0934 growth.rs; 0935 growth_tests.rs; 0936 hooks.rs; 0937 infiniburn_tests.rs; 0938 interact.rs; 0939 orientation.rs; 0940 piston_carry_tests.rs; 0941 piston_reactions.rs; 0942 portal.rs; 0943 portal_travel.rs; 0944 rails.rs; 0945 redstone.rs; 0946 redstone/experimental.rs; 0947 removal.rs; 0948 sculk.rs; 0949 shapes.rs; 0950 shelf.rs.
- Long-file EOF coverage: 0928 (1–400, 401–800, 801–1175); 0930 (1–400, 401–410); 0934 (1–400, 401–527); 0935 (1–400, 401–800, 801–992); 0936 (1–400, 401–800, 801–812); 0938 (1–400, 401–800, 801–1113); 0943 (1–400, 401–628); 0944 (1–400, 401–798); 0945 (1–400, 401–800, 801–1200, 1201–1600, 1601–1667); 0948 (1–400, 401–800, 801–876); 0949 (1–400, 401–800, 801–1200, 1201–1401). Each range is non-overlapping, consecutive and no longer than 400 logical lines.
- Important target-version findings: the 26.3 creaking/pale-oak, orientation-aware experimental redstone and wooden shelves are not part of the 1.20.1 Vanilla baseline. The general updateShape dispatch needs a target-specific class chain. Redstone, portal, rail, sculk, falling-block, growth and interaction logic contain reusable behavioral references but require 1.20.1 filtering and parity checks. Snapshot caching is optional optimization, not source of truth.
- Test-only modules (cake, fertile, fire, fire_tick, growth, infiniburn and piston_carry) were statically read. Resource-dependent fixture skip paths and explicit ignored tests were recorded; no tests were executed.
- After the content commit and independent read-back QA, this checkpoint is 25/25 COMPLETE_STATIC and checkpoint 2/2 PASS. The Ordinary 50-file authorization 0901–0950 is now 50/50 complete and closed. IDs 0951–1000 remain unauthorized.
- Static source review only. No upstream or RustChunk tests, build, APK, installation, Android device run or gameplay was performed. `main` remains unchanged.


## Ordinary authorization 0951–1000 — checkpoint 1 completed (2026-12-04)

- **Authorization:** The user explicitly authorized all 50 sources 0951–1000. This checkpoint covers exactly 0951–0975. The second half, 0976–1000, remains authorized but has not been fetched or reviewed. No source after ID 1000 is authorized.
- **Selected sources:** 0951 `level/signal_access.rs`; 0952 `level/signals.rs`; 0953 `level/speleothem.rs`; 0954 `level/survive.rs`; 0955 `level/survive_tests.rs`; 0956 `level/tests.rs`; 0957 `level/tests/barrel.rs`; 0958 `level/tests/connections.rs`; 0959 `level/tests/fluid_tick.rs`; 0960 `level/tests/interact.rs`; 0961 `level/tests/pistons.rs`; 0962 `level/tests/redstone.rs`; 0963 `level/tests/removal.rs`; 0964 `level/tests/respawn_anchor.rs`; 0965 `level/tests/state_change.rs`; 0966 `level/tests/sticky.rs`; 0967 `level/ticks.rs`; 0968 `level/timeline.rs`; 0969 `liquid_collision.rs`; 0970 `live_attribute_updates.rs`; 0971 `living_air.rs`; 0972 `living_damage.rs`; 0973 `living_fall.rs`; 0974 `living_fluid.rs`; 0975 `living_health.rs`.
- **Source identity and coverage:** All 25 files were fetched from immutable Starling commit `0e5bb58a44efa8e38ee067172a11e3c573829976`; returned blob SHAs match the frozen Master Register and pinned tree byte sizes. All files were read through EOF. Long-file ranges: 0954 (1–400, 401–650); 0956 (1–200, 201–400, 401–600, 601–800, 801–1000, 1001–1200, 1201–1400, 1401–1600, 1601–1800, 1801–2000, 2001–2200, 2201–2400, 2401–2600, 2601–2800, 2801–3000, 3001–3200, 3201–3400, 3401–3600, 3601–3800, 3801–4000, 4001–4200, 4201–4400, 4401–4600, 4601–4741); 0961 (1–300, 301–505); 0962 (1–400, 401–800, 801–1200, 1201–1613); 0966 (1–400, 401–447); 0967 (1–400, 401–420); 0972 (1–400, 401–728). All ranges are consecutive, non-overlapping and no longer than 400 logical lines.
- **Target-version findings:** Signal-access and notification boundaries, pointed-dripstone, survival/placement, tick scheduling, fluid collision, living movement, fall, fluid and health logic are useful references. Starling 26.3 additions and contracts must be excluded or rebuilt: sulfur spikes, later vegetation/timeline blocks, later movement modifiers and impact context, and NeoForge Part/soil/damage extension hooks. The damage container is explicitly NeoForge-shaped and requires a Vanilla 1.20.1 rewrite. Test sources provide candidate regression scenarios only.
- **Test execution boundary:** Test-only modules 0955–0966 and inline tests in 0967, 0972 and 0973 were read. No upstream or RustChunk tests were executed; no build, APK, installation, Android device run or gameplay is claimed.
- **Codespace use:** Runner staged 0951 `signal_access.rs` at 3,633 bytes; read-back returned the same byte count and SHA-256 `28636148c07712932ef58cec04ed56b0b0ad794825d2482fde52b51f17507165`. Runner also staged 0967 `ticks.rs` at 16,212 bytes with staging SHA-256 `cfd4a337df766e90f02190849b729a55bc49c051ec88afe41dc2929db36c002f`; read-back returned the same 16,212 bytes and SHA-256. Cleanup jobs deleted 3,633 bytes for 0951 and 16,212 bytes for 0967. Starling itself is not checked out in the Codespace workspace; this is staged-source roundtrip validation, not a direct checkout read.
- **Index reconciliation:** During checkpoint preparation, the existing `AUDIT_INDEX.md` was found to contain 350 source rows despite earlier status text claiming 950. It omitted IDs 0001–0600 and 0801–0900. The index table was reconstructed from the five cumulative Ledgers (975 records) and cross-checked against the frozen Master Register for every ID, path, SHA and byte size; 975 unique IDs and paths matched with zero manifest mismatches. Fifty-two legacy decision fields do not contain a canonical primary choice or omit one; those Index rows are marked `Undetermined` and preserve the original phrase in Qualifiers rather than silently inventing a decision. This correction does not change source review states or prior Ledger evidence.
- **Checkpoint result:** 25/25 sources 0951–0975 are `COMPLETE_STATIC`. This is checkpoint 1/2 of the active Ordinary 50-file authorization. The next authorized checkpoint is 0976–1000.
- **Repository guard:** All documentation changes are on `audit/initial-review`; `main` remains unchanged at `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`.


## Ordinary authorization 0951–1000 — checkpoint 2 content complete (2026-12-04)

- **Authorization boundary:** This is the second and final checkpoint of the user's explicit 50-source grant 0951–1000. Exactly IDs 0976–1000 were reviewed and independently read-back QA-verified. The 50-source grant is 50/50 complete and closed. No source after ID 1000 was fetched or reviewed. The next global check remains unapproved and must not begin without the user's separate authorization.
- **Selected sources:** 0976 `living_hurt.rs`; 0977 `living_landing.rs`; 0978 `living_motion.rs`; 0979 `living_use_flags.rs`; 0980 `loot.rs`; 0981 `loot/fill.rs`; 0982 `loot/holder_sets.rs`; 0983 `loot/load_resources.rs`; 0984 `loot/query.rs`; 0985 `loot/tags.rs`; 0986 `loot_conditions.rs`; 0987 `loot_fill_tests.rs`; 0988 `loot_query.rs`; 0989 `loot_query_tests.rs`; 0990 `move_gate.rs`; 0991 `movement_emission.rs`; 0992 `movement_properties.rs`; 0993 `movement_restitution.rs`; 0994 `movement_statistics.rs`; 0995 `movement_support.rs`; 0996 `native_load_context.rs`; 0997 `native_load_context/recipe_properties.rs`; 0998 `native_load_hook_fixtures.rs`; 0999 `native_load_hooks.rs`; 1000 `native_worldgen_hooks.rs`.
- **Source identity and coverage:** All 25 files were fetched from pinned Starling commit `0e5bb58a44efa8e38ee067172a11e3c573829976`; returned blob SHAs match the frozen Master Register, with exact byte sizes from the pinned recursive tree. Every file was read through EOF. Long-file ranges: 0980 (1–400, 401–800, 801–1200, 1201–1600, 1601–2000, 2001–2400, 2401–2800, 2801–3200, 3201–3600, 3601–3693); 0982 (1–400, 401–407); 0996 (1–400, 401–735). All ranges are consecutive, non-overlapping and at most 400 logical lines.
- **Target-version findings:** Living hurt/movement, loot, movement emission/statistics/support and block movement coefficients are important to gameplay but must be rebuilt or reconciled with 1.20.1 APIs. The 26.3 loot engine uses component-era ItemStacks and NeoForge hooks, so `loot.rs` requires a target-specific rewrite. Loot query/conditional pack hooks, MoveGate, generalized restitution and native load/worldgen hook infrastructure are not Vanilla baseline requirements. Native-load context has significant filesystem hardening but exists for mod settings/hooks, not Vanilla game loading.
- **Test execution boundary:** Inline tests in 0978, 0982, 0980, 0985 and 0996, plus standalone test/fixture sources 0987, 0989 and 0998, were read only. No tests were executed; no build, APK, installation, Android device run or gameplay is claimed.
- **Codespace use:** The full 0980 loot source exceeded the single Bridge job payload size, so a 400-line source segment (lines 1–400) was staged instead. Runner read-back matched exactly: 15,067 bytes and SHA-256 `210786c1e94690907c22042573816f37b45ecdf30d5e6da3b5dbf914d888ea58`; cleanup deleted 15,067 bytes. This complements verified round-trips for 0951 and 0967 in checkpoint 1.
- **Index and register content:** The cumulative Ledger now contains all 200 records 0801–1000. The Master Register marks all 1,000 selected IDs COMPLETE_STATIC; the 0951–1000 Ordinary grant is recorded 50/50, with both 25-file checkpoints content-complete. The Index primary table has been rebuilt from all five cumulative Ledgers and now contains 1,000 unique IDs and paths, cross-checked against the frozen Master Register. The 52 historical noncanonical/incomplete decision fields remain marked Undetermined with their legacy text preserved.
- **Checkpoint result:** 25/25 sources 0976–1000 have COMPLETE_STATIC records with 15 populated ordered fields. Independent read-back QA PASS; checkpoint 2/2 is complete and the 0951–1000 grant is closed. Do not continue beyond 1000.
- **Repository guard:** All changes remain on `audit/initial-review`; `main` remains unchanged at `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`.


## Global review — 1,000-ID milestone (2026-12-05; Codespace verification pending)

- **Scope:** cross-document and source-provenance reconciliation of the completed IDs 0001–1000 package only. No source after ID 1000 was fetched or reviewed.
- **Repository guard:** audit/initial-review includes the two Ledger corrections below; main remains da9377fbbd1ba7207ed7077c5d29b0d595fa6469. Audit branch parent before this continuity update: 0dfc98038542f15826a4c8699502e49184730eed; verify the resulting branch ref after this commit.
- **Pinned source revalidation:** live commit rustchunkedition-blip/starling-fork@0e5bb58a44efa8e38ee067172a11e3c573829976 resolves to tree 6acb102d50d80693b093ea955441659e2e438a09. The live recursive tree is complete (truncated:false) with 12,916 entries (11,727 blobs, 1,189 trees; 180,651,889 blob bytes). Every path, object type, SHA and blob size in STARLING_TREE_MANIFEST.tsv matches the live tree; mismatch count 0.
- **1,000-record reconciliation:** five 200-ID Ledgers contain exactly 200 sequential records each, IDs 0001–1000. Every record has the exact 15 ordered field labels, all fields populated, unique source path, COMPLETE_STATIC state, and a source path/SHA/byte-size triple matching the pinned Manifest. The 1,000 Index rows and 1,000 Master Register rows match the Ledgers with zero ID/path/SHA/size/decision/status mismatches.
- **Decision rollup:** 3 Essential, 520 Adaptable, 83 Rewrite required, 342 Unnecessary, 52 Undetermined. The 52 Undetermined rows consist of 46 noncanonical legacy primary phrases and 6 explicitly Undetermined decisions. All 46 legacy phrases remain preserved in Index Qualifiers. A parser correction recognizes the abbreviated legacy token Rewrite as the canonical Rewrite required; it does not alter the original Ledger wording.
- **Ledger corrections:** record 0175 field 13 (RustChunk implementation mapping) and record 0923 field 14 (Evidence required before adoption) contained literal undefined. Both were replaced with explicit, evidence-based text. Record IDs, source hashes/sizes, completion states and primary decisions were unchanged. A fresh remote scan found no remaining standalone undefined, null, TBD, TODO or FIXME field values.
- **Codespace state:** the previous six-test global data-integrity suite passed. A deeper rerun was attempted, but the Codespace checkout remained at old local HEAD 4ba4077f1577c5aba196b34f302d6b765f489cfe, while GitHub had advanced to the corrected review commit. The stale workspace therefore still showed the two old undefined values and produced false mismatches; the test parser also initially failed to normalize the short Rewrite token. These are test/workspace defects, not evidence of a source-tree mismatch. Runner ping returned pong. A one-test cleanup job passed and removed the generated test file plus audit_tmp/ and __pycache__/. A post-clean git_status was queued but had not returned at this entry. The last status before cleanup reported those two untracked directories. The local checkout still needs a fast-forward from 4ba4077f1577c5aba196b34f302d6b765f489cfe to the latest audit branch head.
- **Backup:** user explicitly authorized the milestone backup after the global review. No backup ref has been created yet. Create exactly one backup from the final reconciled and read-back-verified audit HEAD; do not modify main.
- **Not completed by this review:** architecture-discovery Phases 2–8 and artifacts 4–11 in ARCHITECTURE_DISCOVERY.md remain incomplete. No architecture pillar is approved; no implementation, build, tests of the game, APK, installation, device launch or gameplay is claimed.
- **Resume point:** update the Codespace audit/initial-review checkout to the latest GitHub audit HEAD using a fast-forward only; remove only the temporary audit_tmp/ and __pycache__/ artifacts created by this QA run; rerun the corrected deep review tests; verify clean status and unchanged main; then create and read back the single 1,000-ID milestone backup branch.
