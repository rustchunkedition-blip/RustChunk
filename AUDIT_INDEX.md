# RustChunk — Fresh Source-Study Index

## Clean-start declaration

This Index belongs only to the new RustChunk project. It does not continue or import Old-account audit IDs 1–3700. Historical Old records remain in Old and are read-only.

New record IDs begin at **1** only when the initial source-study scope, selected path set, and deterministic ordering rule are approved. No current Starling source entry has yet been reviewed under this fresh sequence.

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

The initial selected path set and its scope must be approved before ID 1 is assigned.

Default ordering rule once approved: case-sensitive lexicographic ordering of selected blob paths. Exclude paths already present in this Index when selecting the next authorized batch. Do not switch to raw recursive-tree order midway through a sequence.

Do not fetch or review paths beyond the authorized batch. Paths discovered outside scope remain unreviewed and are not counted as completed work.

## Initial readiness state

| Gate | State | Evidence required |
|---|---|---|
| Project target and device baseline | CONFIRMED | Minecraft 1.20.1 Vanilla; Galaxy A22 4G / 6 GB RAM / 128 GB |
| Source commit/tree pin | VERIFIED AT SETUP; RECHECK REQUIRED BEFORE REVIEW | Commit SHA, tree SHA, entry count, \`truncated:false\` |
| Selected source-path scope | NOT STARTED | Complete Starling inventory, approved categories/paths, deterministic order |
| Ledger schema | DEFINED | \`AUDIT_LEDGER_TEMPLATE.md\` |
| QA method | DEFINED | \`AUDIT_QA_LOG.md\` and protocol checks |
| Media evidence policy | DEFINED | \`AUDIT_MEDIA_ARCHIVE.md\` |
| Architecture-pillar map | NOT STARTED | Discovery evidence and reviewed pillar specifications |
| Implementation | NOT AUTHORIZED | Pillar map and explicit implementation approval |

## Active records

**No new source-review records yet.**

| ID range | Reviewed | Blocked | Status |
|---|---:|---:|---|
| None | 0 | 0 | WAITING FOR ARCHITECTURE-DISCOVERY SCOPE AND FIRST REVIEW AUTHORIZATION |

## Decision changes and corrections

Never overwrite an earlier decision without an auditable correction. Add a QA event, update the Ledger, and then update this Index. Keep the Index as a compact summary, not a substitute for source evidence.
