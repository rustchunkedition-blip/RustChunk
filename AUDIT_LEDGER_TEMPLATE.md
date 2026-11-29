# RustChunk — Source Review Ledger Template

This template is derived from the 15-field record structure used in the Old RustChunk audit, with explicit fixes for gaps observed in its QA history. The Old project had no standalone template file; this document formalizes the schema for the new project.

Create one record per in-scope source file actually fetched and reviewed; a tree listing alone is not a review.

## <NEW ID> — <SOURCE PATH>

1. **Source repository/ref:** <exact owner/repository and immutable commit SHA>
2. **Source SHA:** <exact Git blob SHA>
3. **Size:** <exact byte size from the pinned tree/blob>
4. **Coverage:** <complete EOF / exact consecutive line ranges / binary inspection method; state gaps>
5. **Purpose:** <actual role of the file, based on its content; do not repeat only the path>
6. **Dependencies / cross-references:** <verified modules, paths, libraries, formats, or systems>
7. **Implementation / logic:** <observed structure and behavior; separate source claims from direct observations>
8. **Findings:** <technical findings, risks, limits, unknowns, and contradictions>
9. **RustChunk relevance:** <why it matters to the approved first milestone>
10. **Decision:** <one primary decision plus separate qualifiers and a reason>
11. **Target-version implications:** <compatibility observations; explicitly mark BLOCKED when the target is unresolved>
12. **Follow-up checks:** <specific unresolved checks, not vague reminders>
13. **RustChunk implementation mapping:** <candidate pillar/subsystem; do not imply approval to implement>
14. **Evidence required before adoption:** <license, tests, parser, parity, build, device, or other required proof; never write "undefined">
15. **Completion state:** <UNREVIEWED / IN_PROGRESS / COMPLETE_STATIC / COMPLETE_PARSED / BLOCKED / OUT_OF_SCOPE>

## Decision field format

Field 10 must contain:
- **Primary:** Essential / Adaptable / Rewrite required / Unnecessary / Undetermined
- **Qualifiers:** zero or more of Reference / Version-specific / Optional-future / Test-only / Fixture-only / License-review-required / Media-image / Media-video
- **Reason:** a concise evidence-based explanation

A qualifier is not a primary decision. In particular, never use Reference as the sole decision.

## Coverage and line-count rules

- Verify the exact blob SHA and byte size before review.
- For UTF-8 text, count logical lines consistently. A single final LF terminates the last line and does not create an extra empty logical line.
- For long files, record consecutive, non-overlapping ranges no larger than 400 logical lines and confirm the final range reaches EOF.
- Do not normalize file content before calculating byte size or comparing hashes.
- For binary files, record the parser/renderer/playback method and actual coverage instead of inventing a line count.
- If content was truncated, inaccessible, or partially inspected, the state cannot be COMPLETE_STATIC or COMPLETE_PARSED.

## Evidence rules

- A static source review is not a test execution.
- Reading a test or fixture is not running it.
- A passing unit test does not prove APK creation, device launch, playable Minecraft, Forge support, or multiplayer compatibility.
- Do not treat upstream marketing claims, README statements, screenshots, or old Ledger findings as independent verification.
- A candidate implementation mapping is not permission to copy upstream code, assets, binaries, or Minecraft files.


## Ledger file capacity and naming
- A Ledger covers exactly one **200-record ID window**, independent of how the user splits authorization.
- Canonical windows include `AUDIT_LEDGER_1_200.md` for IDs 0001–0200, `AUDIT_LEDGER_201_400.md` for IDs 0201–0400, and `AUDIT_LEDGER_401_600.md` for IDs 0401–0600.
- Two consecutive explicit 100-file grants fill one 200-record Ledger: the first grant fills the first 100 IDs; only after a second explicit 100-file grant may the next 100 IDs be reviewed and appended to the same file.
- A 100-file selection TSV/register names the authorized half-range (for example, 0201–0300) but does not change the 200-ID Ledger filename. Never inspect the ungranted half.
- The filename identifies the full 200-ID span, not the current number of records. Actual progress is tracked in the Index, TSV, Continuity and QA log.
- Each 25-file checkpoint commits the updated cumulative Ledger. Do not create a separate file per checkpoint or per 100-file grant.
- Maximum capacity is 200 records in one Ledger.
