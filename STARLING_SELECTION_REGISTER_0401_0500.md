# Starling — Exceptional 100-File Review Selection Register (0401–0500)

## Authorization and immutable source

- User authorization: exactly 100 additional source files, exceptional tier, issued 2026-11-30.
- Global record IDs: 0401–0500, continuing immediately after completed IDs 0001–0400. No reset, reuse, skip or renumbering.
- RustChunk repository/write branch: `rustchunkedition-blip/RustChunk`, `audit/initial-review`; `main` remains unchanged.
- Source: `rustchunkedition-blip/starling-fork`.
- Immutable source commit: `0e5bb58a44efa8e38ee067172a11e3c573829976`.
- Recursive tree: `6acb102d50d80693b093ea955441659e2e438a09`; 12,916 entries, `truncated:false`.
- Previously frozen selections: IDs 0001–0200, 0201–0300 and 0301–0400; 400 unique source paths have completed static review.
- New selection file: `STARLING_REVIEW_SELECTION_0401_0500.tsv`.
- 200-record Ledger window: `AUDIT_LEDGER_401_600.md`; this exceptional grant covers only its first half, IDs 0401–0500. IDs 0501–0600 require a separate grant.
- This register and TSV freeze scope and metadata; they are not source-content review.

## Selection rationale and deterministic rule

This tranche continues the client rendering/GPU-pipeline study from IDs 0374–0400. It selects the next 100 unreviewed blobs, in case-sensitive ordinal path order, from `crates/horizon-client-render/src/gfx/**`, after subtracting every source path in the three prior frozen selections (0001–0200, 0201–0300 and 0301–0400).

- Group: `01-gpu-render-core` — 100 files.
- Coverage includes GPU rendering support modules and shader sources, plus the source-level test files in this subtree. Test source is inspected as code/evidence only; it is not executed.
- The frozen TSV sequence is authoritative. IDs 0401–0500 are contiguous, unique and each path is absent from all prior selections.
- Each selected path resolves to a blob in the pinned recursive Git tree; the TSV SHA and exact byte size are copied from that tree.
- The selected suffixes are text-source formats (`.rs`, `.wgsl`, `.txt`); no binary parser or visual-inspection claim is required.

## Review and checkpoint rules

- At file start, verify repository, pinned commit/tree, exact path, blob SHA and byte size.
- Read each UTF-8 file completely through EOF. Files longer than 400 logical lines must be read in consecutive, non-overlapping chunks of at most 400 lines, recording exact coverage and the final line.
- One file produces one stable Ledger record with all 15 fields; its ID, path, SHA and size must match the frozen TSV row.
- Process the grant in four consecutive checkpoints: 0401–0425, 0426–0450, 0451–0475 and 0476–0500.
- At each checkpoint, update the cumulative Ledger `AUDIT_LEDGER_401_600.md`, this TSV's statuses, Index, QA log and Continuity; commit only to `audit/initial-review` with expected-SHA non-force guard; fetch and read back every changed file; verify source evidence, schema, sequence, byte sizes, blob SHAs, parent and unchanged `main`. Continue only after read-back QA PASS.
- Any unavailable file, SHA/size mismatch, incomplete line range, truncation or failed QA blocks progression. Repair the same checkpoint and continue this authorization; do not skip or replace a row.
- Static review only. Do not infer Minecraft 1.20.1 compatibility from Starling 26.3 source, and do not claim tests/build/device runs unless actually executed.

## Queue boundary

The current user grant ends at ID 0500. IDs 0501–0600 are outside this authorization and must not be inspected. The next full Ledger window is `AUDIT_LEDGER_401_600.md`; do not create a separate 100-record Ledger.
