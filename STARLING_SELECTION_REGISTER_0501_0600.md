# Starling — Exceptional 100-File Review Selection Register (0501–0600)

## Authorization and immutable source

- User authorization: exactly 100 additional source files, exceptional tier, issued 2026-11-30.
- Global record IDs: 0501–0600, continuing after completed IDs 0001–0500. No reset, reuse, skip or renumbering.
- RustChunk repository/write branch: `rustchunkedition-blip/RustChunk`, `audit/initial-review`; `main` remains unchanged.
- Source: `rustchunkedition-blip/starling-fork`.
- Immutable source commit: `0e5bb58a44efa8e38ee067172a11e3c573829976`.
- Recursive source tree: `6acb102d50d80693b093ea955441659e2e438a09`; 12,916 entries, `truncated:false`.
- Prior frozen selections 0001–0200, 0201–0300, 0301–0400, 0401–0500: exactly 500 sequential IDs and 500 unique paths; every prior path/SHA/byte-size was rechecked against the pinned tree.
- New selection: `STARLING_REVIEW_SELECTION_0501_0600.tsv`.
- 200-record Ledger window: `AUDIT_LEDGER_401_600.md`; this grant fills only IDs 0501–0600, the second half of that window.

## Selection rationale and deterministic rule

The previous grant completed the remaining selected GPU-render-core paths, leaving only 60 unreviewed blobs in `crates/horizon-client-render/src/gfx/**`. This grant widens the audit from the graphics subdirectory to the enclosing client-render source tree.

The frozen set is the first 100 unreviewed blob paths in case-sensitive ordinal path order from `crates/horizon-client-render/src/**`, after subtracting every path in all four prior frozen selection TSVs (IDs 0001–0500).

- Group: `01-client-integration` — 100 files.
- Scope is limited to this client-render source tree. No source outside `crates/horizon-client-render/src/**` is authorized by this selection.
- The frozen TSV is authoritative for record ID, path, source SHA and exact byte size.
- All selected paths are unique and disjoint from all 500 prior paths.
- At selection freeze, all 100 are UNREVIEWED. Selection metadata is not source-content review.

## Review and checkpoint rules

- For each source, verify the pinned commit/tree, exact path, Git blob SHA and byte size before reading.
- Read every text source fully through EOF. Files longer than 400 logical lines must be read in contiguous, non-overlapping chunks of at most 400 lines, confirming the last range reaches EOF.
- Produce one Ledger record per selected source, exactly 15 ordered fields, with heading path/ID/SHA/size matching the frozen TSV. Check fields for empty, undefined or placeholder values as well as field count.
- Four checkpoints: 0501–0525, 0526–0550, 0551–0575, 0576–0600.
- After every checkpoint update the same 200-ID Ledger, TSV statuses, Index, QA Log and Continuity. Commit only to `audit/initial-review` with expected-HEAD guard and non-force update; independently fetch/read back changed files and validate content, parent, exact file list and unchanged `main` before proceeding.
- If a source cannot be fully read, or SHA/size/structure/QA mismatches, repair the same checkpoint and do not silently skip/replace a row.
- Static review only. Source-contained tests are inspected but not executed unless explicitly and separately authorized.

## Scope boundary

The current exceptional grant ends at ID 0600. IDs 0601 onward are outside this authorization. Do not start them without a separate user grant.
