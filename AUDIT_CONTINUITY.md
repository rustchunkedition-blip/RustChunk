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

At every 25-file checkpoint, complete records and relevant documents, commit to the audit branch, read back changed files, and pass SHA/size/content/schema/Index-Ledger/EOF checks before continuing. Current progress: 50/200 static reviews complete; checkpoints 1 and 2 QA PASS; 150 remain. A checkpoint is not a new-authorization boundary. A 50-file boundary inside an active 100/200 grant is internal reporting only. Stop at the full granted boundary, or earlier for a blocker, failed QA, material decision, or explicit stop.

Each source file receives one review record. **A Ledger file may contain at most 200 records.** This capacity is independent of authorization size. Filenames must match actual record ranges and counts.

## Completed work and limitations
- Old study was limited to branch `starling-1.20.1-port-audit`, read-only.
- That branch had 104 tree entries: 85 files (67 non-Ledger, 18 Ledger).
- Non-Ledger file contents were examined. Only one Ledger sample, `AUDIT_LEDGER_3601_3800.md`, was read; it contained IDs 3601–3700 (100 records). Other Ledger contents and historical 1–3700 records were not reread.
- Old QA evidenced the three authorization levels and 25-file checkpoints; its standalone protocol did not consolidate them accurately.
- Two static review checkpoints cover 50 Starling files, IDs 0001–0050, in `AUDIT_LEDGER_0001_0025.md` and `AUDIT_LEDGER_0026_0050.md`. This is not a runtime/build/test assessment. No pillar is approved or implemented.
- No build, test, APK, device launch, gameplay, Forge, or multiplayer result is claimed.

## Lessons retained
Pin repository/commit/tree/path/blob SHA/byte size; read text through EOF; validate all 15 Ledger fields and values; keep QA append-only; verify Index/Ledger alignment; separate decisions from qualifiers; don't claim video review without playback; verify actual ranges; distinguish static inspection from executed tests; commit and read back each checkpoint.

## Current stage
**FIRST 200-FILE SOURCE SCOPE FROZEN; STRUCTURAL INVENTORY COMPLETE; CHECKPOINTS 0001–0050 STATIC REVIEW COMPLETE; 150 SELECTED FILES REMAIN; FORMAL BRANCH PROTECTION WAIVED BY USER.**
- Method: `ARCHITECTURE_DISCOVERY.md`.
- Inventory summary: `STARLING_SOURCE_INVENTORY.md`.
- Full path/type/SHA/size manifest: `STARLING_TREE_MANIFEST.tsv`.
- Pinned Starling tree: 12,916 entries (11,727 blobs, 1,189 trees), `truncated:false`.
- The structural inventory remains metadata-only, while two subsequent source-review checkpoints now contain 50 complete static Ledger records (IDs 0001–0050).
- Frozen first selection: 200 unique paths from 11,727 blobs; 11,527 remain queued. See `STARLING_REVIEW_SELECTION_0001_0200.tsv` and `STARLING_SELECTION_REGISTER.md`.
- The TSV order is authoritative. Each text file must be read to EOF; files over 400 lines use exact consecutive, non-overlapping chunks of at most 400 lines. Any missing/unverifiable chunk blocks progression; no skipping or replacement.
- The prior protocol's "one Ledger per 50-record batch" wording has been corrected: one Ledger file holds up to 200 records, independent of authorization/checkpoint boundaries.
- The user inspected GitHub Settings → Branches and Rulesets and found no configured protections; the user explicitly refused creating any. This decision is accepted. Never change those settings without new authorization. Operational controls in Protocol §10 are mandatory for all writes.
- Do not propose pillars until discovery evidence is sufficient. Do not implement during discovery.

## Resume rules
1. Re-read this document and `AUDIT_PROTOCOL.md`.
2. Re-fetch audit branch HEAD and confirm `main` is unchanged.
3. Re-verify Starling source pin and tree.
4. Check `AUDIT_QA_LOG.md` for the last event.
5. Continue only within the user's active authorization.