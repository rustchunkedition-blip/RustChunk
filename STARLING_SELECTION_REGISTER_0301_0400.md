# Starling — Exceptional 100-File Review Selection Register (0301–0400)

## Authorization and immutable source

- User authorization: exactly 100 additional source files, issued 2026-11-29.
- Global record IDs: 0301–0400, continuing after completed IDs 0001–0300. No reset, reuse, skip or renumbering.
- RustChunk write branch: `audit/initial-review`; `main` remains unchanged.
- Source: `rustchunkedition-blip/starling-fork`.
- Immutable source commit: `0e5bb58a44efa8e38ee067172a11e3c573829976`.
- Recursive tree: `6acb102d50d80693b093ea955441659e2e438a09`; 12,916 entries, 11,727 blobs, 1,189 trees; `truncated:false`.
- Prior frozen selections: IDs 0001–0200 and 0201–0300 (300 unique completed records).
- New selection file: `STARLING_REVIEW_SELECTION_0301_0400.tsv`.
- 200-record Ledger: `AUDIT_LEDGER_201_400.md`; IDs 0201–0300 remain preserved as the first 100 records; this authorization fills only IDs 0301–0400.
- This register and TSV freeze metadata and scope; they are not source-content review.

## Selection rationale

This tranche follows the previous launch/primitives/protocol/world/assets study by examining the client-facing structures required to render and control a playable game on Android. It is intentionally split across the client data model, input abstraction, mobile controls/HUD, client world-to-render path, and low-level GPU pipeline. The selected files are architectural evidence from Starling 26.3, not proof of compatibility with RustChunk's Minecraft Java 1.20.1 Vanilla target.

| Group | Frozen selection rule | Files |
|---|---|---:|
| 01-client-core | Every blob under `crates/horizon-client-core/**`, excluding its already-reviewed Cargo manifest | 24 |
| 02-client-input | Every remaining blob under `crates/horizon-client-input/**`, excluding its already-reviewed Cargo manifest, `src/input.rs`, and `src/gamepad/android.rs` (already reviewed in IDs 0190–0191) | 19 |
| 03-mobile-controls | Explicit Android touch/control, gamepad bridge, controller UI, HUD, keypad, radial and widget paths listed in the TSV | 15 |
| 04-world-render-path | Explicit camera, chunk, lighting, meshing, terrain, section and world-render path files listed in the TSV | 15 |
| 05-gpu-render-pipeline | Explicit graphics entry, GPU driver discovery and core surface/submit/upload/output/view/world-pipeline files listed in the TSV | 27 |
| **Total** | **100 unique paths** | **100** |

## Deterministic order and coverage

- The TSV sequence is authoritative. Groups are ordered 01 through 05; paths inside each group are sorted case-sensitive ordinal ascending.
- The selected set has exactly 100 unique paths. Every path resolves to one blob in the pinned recursive tree; each TSV SHA and byte size is copied from that tree.
- The selection is disjoint from both previous frozen TSV files (IDs 0001–0200 and 0201–0300).
- The active scope is exactly IDs 0301–0400. No source path outside this frozen 100 may be read, summarized as inspected, or counted in this authorization.

## Review and checkpoint rules

- At file start, verify repository, pinned commit/tree, exact path, blob SHA and byte size.
- Read UTF-8 text completely through EOF. Files longer than 400 logical lines must be read in consecutive, non-overlapping chunks of at most 400 lines. Record exact coverage and verify the final line.
- Binary files require a format-specific parser and honest result; no visual, playback or extraction claim without actual inspection.
- One file produces one stable Ledger record with all 15 fields. The ID, path, SHA and size must match its TSV row.
- Process the grant in four consecutive checkpoints: 0301–0325, 0326–0350, 0351–0375 and 0376–0400.
- At each checkpoint, update the cumulative Ledger, this TSV's statuses, Index, QA log and Continuity; commit only to `audit/initial-review` with expected-SHA non-force guard; fetch and read back every changed file; verify source evidence, schema, sequence, byte sizes, blob SHAs, branch parent and unchanged `main`. Continue only after read-back QA PASS.
- Any unavailable file, SHA/size mismatch, incomplete line range, truncation or failed QA blocks progression. Repair the same checkpoint and continue the existing authorization; do not skip or replace a row.
- Static review only unless a separately evidenced test/build/device event is recorded. Do not infer Minecraft 1.20.1 compatibility from Starling 26.3 source.

## Queue boundary

The current user grant ends at ID 0400. IDs 0401–0500 belong to the next 200-ID Ledger window, `AUDIT_LEDGER_401_600.md`, and remain unauthorized. Do not inspect them without a separate explicit user grant.
