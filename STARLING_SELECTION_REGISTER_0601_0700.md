# Starling — Exceptional 100-File Review Selection Register (0601–0700)

## Authorization and immutable source

- User authorization: exactly 100 additional source files, exceptional tier, issued 2026-12-01.
- Global record IDs: 0601–0700, continuing after completed IDs 0001–0600. No reset, reuse, skip or renumbering.
- RustChunk repository/write branch: `rustchunkedition-blip/RustChunk`, `audit/initial-review`; `main` remains unchanged.
- Source: `rustchunkedition-blip/starling-fork`.
- Immutable source commit: `0e5bb58a44efa8e38ee067172a11e3c573829976`.
- Recursive source tree: `6acb102d50d80693b093ea955441659e2e438a09`; 12,916 entries, 11,727 blobs, `truncated:false`.
- Previous frozen selections 0001–0200, 0201–0300, 0301–0400, 0401–0500 and 0501–0600: exactly 600 sequential IDs and 600 unique paths; all 600 path/SHA/byte-size triples match the pinned tree.
- New selection: `STARLING_REVIEW_SELECTION_0601_0700.tsv`.
- 200-record Ledger window: `AUDIT_LEDGER_601_800.md`; this grant fills only IDs 0601–0700, the first half of that window. IDs 0701–0800 are not authorized.

## Selection rationale and deterministic rule

The previous grant selected the first 100 unreviewed blobs in the client-render source tree and ended at `crates/horizon-client-render/src/gfx/pack_timing.rs`. There are 260 blobs in the same source subtree that remain unreviewed after subtracting the previous 600 selections.

The frozen set is the first 100 unreviewed blob paths in **case-sensitive ordinal (ASCII/code-point) path order** from `crates/horizon-client-render/src/**`, after subtracting every path in all five prior frozen selection TSVs (IDs 0001–0600). The selection was sorted using direct ordinal path comparison, not locale-dependent collation.

- Group: `01-client-integration` — 100 files.
- File-type inventory: 1 `.inc`, 14 `.png`, 76 `.rs`, 1 `.txt`, 8 `.wgsl`.
- The selection continues through GPU pack uniforms/weather, graphics and HUD rendering, JEI recipe UI assets, LOD, and meshers.
- The 14 PNGs are binary image assets and the LICENSE.txt is a text licensing artifact; they must be handled under the protocol's binary-format and license review rules, not treated as Rust source.
- The frozen TSV is authoritative for record ID, path, source SHA and exact byte size. All 100 source tuples match the immutable pinned tree.
- All selected paths are unique and disjoint from all 600 prior paths. 160 client-render paths remain unselected after this freeze.
- At selection freeze, all 100 rows are `UNREVIEWED`. Selection metadata is not source-content review.

## Review and checkpoint rules

- For each source, verify the pinned commit/tree, exact path, Git blob SHA and byte size before reading.
- Read every UTF-8 text source fully through EOF. Files longer than 400 logical lines must be read in contiguous, non-overlapping chunks of at most 400 lines, confirming the last range reaches EOF.
- For binary image assets, record the format/parser or renderer actually used and the observed dimensions/content; do not claim visual inspection without performing it.
- Inspect LICENSE.txt fully and record the actual license/provenance findings; do not assume inclusion implies permission to redistribute.
- Produce one Ledger record per selected blob, exactly 15 ordered fields, with heading path/ID/SHA/size matching the frozen TSV. Check fields for empty, undefined or placeholder values as well as field count.
- Four checkpoints: 0601–0625, 0626–0650, 0651–0675, 0676–0700.
- After every checkpoint update the same 200-ID Ledger, TSV statuses, Index, QA Log and Continuity. Commit only to `audit/initial-review` with expected-HEAD guard and non-force update; independently fetch/read back changed files and validate content, parent, exact file list and unchanged `main` before proceeding.
- If a source cannot be fully read, or SHA/size/structure/QA mismatches, repair the same checkpoint and do not silently skip or replace a row.
- Static review only. Source-contained tests are inspected but not executed unless explicitly and separately authorized.

## Scope boundary

The current exceptional grant ends at ID 0700. IDs 0701 onward are outside this authorization. Do not fetch or review them until a separate user grant.
