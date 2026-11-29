# Starling — First Global Review Selection Register

## Frozen source identity

| Field | Value |
|---|---|
| Repository | `rustchunkedition-blip/starling-fork` |
| Immutable commit | `0e5bb58a44efa8e38ee067172a11e3c573829976` |
| Recursive tree | `6acb102d50d80693b093ea955441659e2e438a09` |
| Complete source inventory | 12,916 Git entries: 11,727 blobs and 1,189 trees |
| Selected source files | **200**, unique |
| Remaining source files | **11,527**, retained in the master inventory queue |
| Selection list | `STARLING_REVIEW_SELECTION_0001_0200.tsv` |

This register is a selection/coverage control, not a substitute for the Ledger. A row leaves UNREVIEWED only after its blob is SHA/size matched, read through EOF (or parsed by an approved binary method), and recorded in all 15 Ledger fields. Rows 0001–0200 now have COMPLETE_STATIC records; all eight checkpoints passed read-back QA and the global source-tree/cross-document audit. No selected file remains unreviewed. All 200 records for this authorization must be held in exactly one file: `AUDIT_LEDGER_1_200.md`. Each 25-file checkpoint updates that same cumulative file; no separate checkpoint Ledgers are permitted.

## Why this selection

The initial 200 are deliberately an Android-startup/build/runtime discovery tranche, not the first 200 paths in global alphabetical order. This prioritizes the workspace's build/dependency map, Android packaging and Java/native bridge, runtime preparation, Android-facing client entry points, rendering and input integration. It avoids accidentally spending a large share of the first grant on benchmark artifacts merely because their paths sort early.

The 200 selected paths are partitioned in this fixed group order. Paths within each group are sorted by case-sensitive ordinal path comparison. The TSV row number is authoritative; never regenerate IDs/order from Git tree order or by sorting all 11,727 paths together.

| Group | Selection rule | Files |
|---|---|---:|
| 01 | All root-level blobs except the 9-byte `CLAUDE.md` placeholder | 17 |
| 02 | Cargo configuration | 1 |
| 03 | All `.github/**` files, including CI workflows | 24 |
| 04 | Every immediate workspace crate manifest `crates/<crate>/Cargo.toml` | 75 |
| 05 | Every file under `packaging/android/**` | 38 |
| 06 | All remaining files under `crates/horizon-prepare/**` (its Cargo manifest is already in group 04) | 18 |
| 07 | Every file under `native-mods/**` | 9 |
| 08 | Every file under `xtask/**` | 5 |
| 09 | `launcher/Cargo.toml` and `launcher/build.rs` | 2 |
| 10 | Explicit Android client, launcher-runtime, rendering, and input trace files listed in the TSV | 11 |
| **Total** |  | **200** |

`CLAUDE.md` is not discarded: it remains among the 11,527 queued blobs. No path outside this selection has been marked reviewed.

## No-missing-file control

The authoritative universe is the complete pinned-tree manifest, not a hand-maintained shortlist. Each selected TSV row contains the exact source path, blob SHA, and byte size copied from that manifest. The selection is accepted only if:
- there are exactly 200 rows after the header;
- all 200 paths are unique;
- every selected path resolves to exactly one blob in the complete manifest;
- every selected SHA and byte size match that blob;
- 11,527 remaining blob paths stay queued as the manifest set minus the selected path set.

At each file start, re-check repository, pinned commit, path, blob SHA, and byte size. A path mismatch, changed SHA, absent object, or unavailable body is a blocker—not a reason to silently skip the file.

## No-missing-line control

For each UTF-8 text file:
1. Establish the complete logical-line count from the exact source bytes. Do not normalize line endings or content.
2. Read from line 1 through EOF. If a file exceeds 400 logical lines, use consecutive ranges of at most 400 lines: `1–400`, `401–800`, and so on, adjusting the final range to the actual EOF.
3. Record every range in Ledger field 4. Verify that ranges start at 1, are contiguous, do not overlap, have no gaps, and end at the actual final logical line.
4. Reconcile the exact fetched bytes, reported byte size, blob SHA, final line, and EOF. A terminal LF does not create an extra empty logical line.
5. If any chunk is missing, repeated, truncated, out of order, or cannot be reconciled, mark the record `BLOCKED` or `INCOMPLETE` and stop at that file. Do not jump ahead to a later selection row.

For binary files, replace line coverage with a format-specific parser/renderer/playback record and verify the complete object. Never report visual or playback inspection unless it actually occurred.

A file is not complete because its first/last lines were seen or because the fetch tool returned a response. Completion requires byte/object verification and exhaustive coverage.

## Checkpoint boundaries

The 200-row sequence is processed as eight consecutive checkpoints:
- 0001–0025
- 0026–0050
- 0051–0075
- 0076–0100
- 0101–0125
- 0126–0150
- 0151–0175
- 0176–0200

At each boundary, finish records and companion updates, commit to `audit/initial-review`, read back every changed file, and pass the full checkpoint QA before continuing. The authorization does not permit reading beyond row 0200. If a blocker or failed QA occurs, stop; never skip, renumber, or quietly replace the blocked row.

## Scope limitation

This first tranche is not a complete review of Starling, and reaching row 0200 does not mean no other upstream files exist. It means exactly 200 of 11,727 blobs have been selected for this authorization; the other 11,527 remain explicitly visible in the master inventory and must receive a later scope/authorization before review.