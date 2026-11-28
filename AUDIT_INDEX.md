# RustChunk — Audit Index and Reconciliation Register

## Active audit scope

- Target repository: `rustchunkedition-blip/RustChunk`
- Working branch: `audit/initial-review`
- Active Starling source: `rustchunkedition-blip/starling-fork` at `0e5bb58a44efa8e38ee067172a11e3c573829976`
- Active source tree: `6acb102d50d80693b093ea955441659e2e438a09`
- Tree inventory at pinning: 12,916 entries; recursive result complete and not truncated.
- RustChunk's final Minecraft compatibility target: **UNRESOLVED**.

The active source snapshot identifies Starling v0.9.0 and Minecraft Java Edition 26.3. Keep those facts separate from RustChunk's still-unselected target version.

## Historical baseline — provisional until reconciled

The historical audit in `imamirhosein/RustChunk`, branch `starling-1.20.1-port-audit`, claims entries 1–3700 against historical source snapshot `5432370d573642041585c69b40fb045b27133488`.

The historical material is a comparison baseline only. It is not a completed review of the active source pin above.

Initial inventory recorded 18 historical ledger files. The file named `AUDIT_LEDGER_3601_3800.md` contains entries 3601–3700 in the inspected content. Do not infer entries 3701–3800 from that filename. The exact record count, continuity, and index-to-ledger agreement remain pending the readiness reconciliation.

The historical `AUDIT_MEDIA_ARCHIVE.md` states that media backfill is incomplete. Media coverage must remain marked incomplete until independently reconciled.

## Reconciliation checklist

| Check | Status | Required evidence |
|---|---|---|
| Verify active source commit and tree pin | VERIFIED AT SETUP | Exact commit SHA, tree SHA, entry count, and non-truncated recursive result |
| Inventory all historical ledger files | PENDING | Full path list and actual first/last record numbers per file |
| Reconcile historical record numbering | PENDING | Gap, duplicate, overlap, and boundary report |
| Reconcile Index against ledger records | PENDING | Path, decision, and record-number consistency |
| Validate historical QA claims | PENDING | Evidence-backed versus unsupported claim classification |
| Reconcile historical media archive | PENDING | Media path inventory and inspection-status gaps |
| Begin active-source file comparison | NOT STARTED | Readiness gate completed and user-approved batch start |

## Active review tracking

Do not populate this section from an unverified assumption. Add a row only after the readiness gate has passed and a review batch has been authorized.

| Record range | Unchanged | Changed/re-read | Removed | Added paths queued | Blocked | Status |
|---|---:|---:|---:|---:|---:|---|
| Not started | 0 | 0 | 0 | 0 | 0 | WAITING FOR READINESS RECONCILIATION |

## New-source additions

New paths found in the active source tree must be inventoried separately from historical record numbers. Do not silently insert them into the historical sequence. For each addition, record its path, blob SHA, byte size, category, reason it was not represented historically, and disposition. Additions do not become reviewed merely by being inventoried.

## Decision vocabulary

Use explicit, justified labels where applicable: Essential, Adaptable, Rewrite required, Unnecessary, Reference, Version-specific, and Optional/future. A decision is a review recommendation, not an implementation approval or permission to copy upstream code/assets.

## Record maintenance

- Preserve historical numbering and chronology.
- Update an existing historical record in place when its active-source counterpart changes.
- Preserve the original historical conclusion and clearly append/revise the new comparison result.
- Do not delete historical records for removed source paths.
- Do not renumber to conceal missing, duplicate, or inconsistent records.
- Keep QA evidence append-only.
- Update this index only from verified ledger/checkpoint results.

## Batch reporting

The audit cadence is 100 historical records per authorized batch, with internal 25-record checkpoints. At each 100-record boundary, report counts, material findings, blockers, and the next proposed range; then stop for explicit user authorization.
