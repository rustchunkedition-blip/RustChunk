# RustChunk — Audit Continuity and Handover

## Current objective

Review the pinned Starling source to identify reusable engineering concepts, adaptation candidates, rewrite requirements, replacement needs, and gaps for RustChunk. This remains an audit/preparation phase, not implementation.

## Working location

- RustChunk repository: `rustchunkedition-blip/RustChunk`
- Working branch: `audit/initial-review`
- `main` is not a working branch and must remain unchanged during this phase.
- The Old account and historical RustChunk repository are read-only.

## Active source pin

- Starling fork: `rustchunkedition-blip/starling-fork`
- Commit: `0e5bb58a44efa8e38ee067172a11e3c573829976`
- Recursive tree: `6acb102d50d80693b093ea955441659e2e438a09`
- Verified tree: 12,916 entries; complete, not truncated
- Source identifies Starling v0.9.0 and Minecraft Java Edition 26.3.

Do not substitute a moving branch for this pin. Revalidate the commit and tree before each source-review session.

## Unresolved project decision

RustChunk's final Minecraft compatibility target has not been selected. The old RustChunk audit historically targeted Minecraft Java 1.20.1, while the currently pinned Starling snapshot identifies Minecraft Java Edition 26.3. These are source/history facts, not a decision for the new project. Keep version-specific recommendations conditional until the project explicitly chooses a target.

## Historical material to reconcile

- Historical RustChunk repository: `imamirhosein/RustChunk`
- Historical branch: `starling-1.20.1-port-audit`
- Historical source snapshot recorded by the old audit: `5432370d573642041585c69b40fb045b27133488`
- Historical review claims records 1–3700.
- The old repository contains 18 ledger files according to the initial inventory; actual ranges and record continuity still require reconciliation.
- The file named `AUDIT_LEDGER_3601_3800.md` contains records 3601–3700 in the inspected content. Its filename must not be treated as evidence for records 3701–3800.
- The old media archive explicitly reports incomplete historical media backfill.
- No write operation is permitted on the Old account or repository.

## Readiness status

The audit-administration setup is defined by:
- `AUDIT_PROTOCOL.md` — rules and evidence requirements
- `AUDIT_INDEX.md` — historical record reconciliation and current tracking
- `AUDIT_LEDGER_TEMPLATE.md` — fixed 15-field record template
- `AUDIT_QA_LOG.md` — append-only QA evidence
- `AUDIT_MEDIA_ARCHIVE.md` — media provenance and inspection evidence
- this file — current handover and resume point

The current-source file re-audit has **NOT STARTED**. Do not mark any of the historical 1–3700 records as revalidated against the active source merely because a historical review exists.

## Required next actions

1. Re-fetch the active pinned commit and recursive tree; verify exact SHA, tree SHA, entry count, and non-truncated status.
2. Reconcile the historical index with all ledger files. Establish actual record ranges, gaps, duplicates, overlaps, and path/decision mismatches.
3. Confirm the QA evidence boundary and list unresolved historical media coverage.
4. Only after the readiness gate passes, begin comparing historical entries from the start, preserving numbering.
5. Work in 100-record batches with 25-record internal checkpoints. Report and stop at every 100-record boundary for explicit authorization.

## Evidence boundary

Prior work in the historical repository was static review. It does not establish a complete Minecraft port, an APK for RustChunk's final target, successful device launch, Forge support, multiplayer support, or server compatibility. Keep static review, parsing, test, build, and runtime evidence distinct.
