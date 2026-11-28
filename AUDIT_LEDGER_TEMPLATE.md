# RustChunk — Audit Ledger Record Template

Copy this template for each numbered source record. Preserve historical numbering. The record number and source path are in the heading; the following 15 fields must remain in this exact order.

## <RECORD NUMBER> — <SOURCE PATH>

1. **Source repository/ref:** <repository and immutable commit SHA>
2. **Source SHA:** <Git blob SHA>
3. **Size:** <exact byte size>
4. **Coverage:** <complete EOF / consecutive line ranges / binary inspection method; identify any gaps>
5. **Purpose:** <what the file is for, based on evidence>
6. **Dependencies / cross-references:** <verified paths, modules, formats, or systems>
7. **Implementation / logic:** <observed behavior or structure; distinguish source claims from direct observations>
8. **Findings:** <material observations, risks, limitations, and uncertainties>
9. **RustChunk relevance:** <why this file matters or does not matter to RustChunk>
10. **Decision:** <Essential / Adaptable / Rewrite required / Unnecessary / Reference / Version-specific / Optional-future; explain>
11. **Target-version implications:** <compatibility impact; state explicitly when RustChunk target is unresolved>
12. **Follow-up checks:** <specific checks still required>
13. **RustChunk implementation mapping:** <candidate subsystem or state that no mapping is approved yet>
14. **Evidence required before adoption:** <tests, license review, parser/runtime proof, or other gates>
15. **Completion state:** <UNREVIEWED / IN_PROGRESS / COMPLETE_STATIC / COMPLETE_PARSED / BLOCKED / REMOVED_IN_TARGET>

## Evidence rules

- Confirm the path, blob SHA, and byte size against the pinned source tree.
- For text, verify the full content through EOF. If chunked, use consecutive ranges with no gaps or overlaps and record them.
- For binary/media content, record the exact inspection tool and whether parsing, rendering, or playback actually completed.
- A static review must not be described as a build, test, APK, device, game, Forge, or multiplayer result.
- Never mark an item complete when content was truncated, unavailable, or inferred.
- If the source path is absent, preserve the historical record and use `REMOVED_IN_TARGET`; do not erase its original evidence.
- A candidate mapping is not permission to copy code, assets, binaries, or game data.
