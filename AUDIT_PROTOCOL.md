# RustChunk — Source Audit Protocol

## 1. Purpose and limits

This protocol governs a read-only engineering review of the pinned Starling source so RustChunk can classify what may be reused as a concept, adapted, rewritten, replaced, or newly implemented.

The audit is evidence gathering, not implementation. Do not copy source code, assets, binaries, or game data into RustChunk as part of this phase. Do not modify application code, build workflows, patches, or submodules while performing the source review.

RustChunk's final Minecraft compatibility target is **UNRESOLVED**. Do not assume Minecraft 1.20.1 because the historical RustChunk audit used that target. Do not assume Minecraft 26.3 merely because the currently pinned Starling snapshot identifies that game version. Starling release version and Minecraft game version are separate facts. The pinned source identifies Starling v0.9.0 and Minecraft Java Edition 26.3; neither fact authorizes selecting RustChunk's target. A target-version decision requires an explicit project decision before version-specific implementation planning.

Static source inspection does not prove a successful build, a complete game port, APK creation, device launch, gameplay, Forge compatibility, multiplayer compatibility, or server interoperability.

## 2. Repositories, branches, and immutable source pins

### RustChunk working repository
- Repository: `rustchunkedition-blip/RustChunk`
- Audit branch: `audit/initial-review`
- Keep `main` untouched during audit preparation and review.
- All audit-administration changes belong on the audit branch.
- Do not write to the historical Old account or its repositories.

### Current Starling review source
- Repository: `rustchunkedition-blip/starling-fork`
- Pinned commit: `0e5bb58a44efa8e38ee067172a11e3c573829976`
- Pinned recursive tree: `6acb102d50d80693b093ea955441659e2e438a09`
- Verified tree size at pinning: 12,916 entries
- The recursive tree response was complete and not truncated.
- The pinned snapshot identifies Starling v0.9.0 and Minecraft Java Edition 26.3.
- Use the exact commit and tree above. Do not silently substitute the moving `starling` branch or a newer release.

Before each audit session, fetch the pinned commit and recursive tree again. Confirm the commit SHA, tree SHA, entry count, and non-truncated status. If any value differs, stop and record the discrepancy; do not continue against a moving source.

### Historical audit source — read-only
- Historical RustChunk repository: `imamirhosein/RustChunk`
- Historical branch: `starling-1.20.1-port-audit`
- Historical source snapshot recorded in the old audit: `5432370d573642041585c69b40fb045b27133488`
- Treat the Old account and repository as read-only. Read for lessons and provenance only.
- A previous old protocol incorrectly associated another fixed Starling commit with the Old account's Starling repository. Do not copy that repository-path claim. The active review pin for this project is the Main-account fork and commit listed above.

The historical audit is claimed to cover entries 1–3700. That claim is a starting point for reconciliation, not proof that all records, files, ranges, or media are complete. In particular, the old file named `AUDIT_LEDGER_3601_3800.md` contains records through 3700 in its inspected content; do not infer records 3701–3800 from the filename.

## 3. Readiness gate before reviewing source entries

Complete and document all of the following before beginning the first source-entry re-review:

1. Verify the current Starling commit and complete recursive tree against the fixed pin.
2. Inventory every historical ledger file and its actual numbered range.
3. Reconcile the historical index against ledger records: identify gaps, duplicates, overlaps, missing paths, and mismatched decisions.
4. Confirm the exact historical range represented by the records. Preserve existing numbering; do not manufacture missing records to make a range look complete.
5. Check the historical QA log for what was actually evidenced versus what was merely claimed.
6. Review media-archive coverage and retain its known incomplete status until reconciled.
7. Record source-tree metadata needed for deterministic path, blob-SHA, and byte-size comparison.

If the readiness gate finds inconsistencies, document and resolve or explicitly bound them before entry 1 is re-reviewed. Do not hide uncertainty behind a green completion status.

## 4. Re-audit method

Keep historical record numbers and chronology stable. Re-review records in their existing order.

For every historical record, compare its historical source path and blob SHA with the pinned current tree:

- **Same path and same blob SHA:** carry forward the prior review as an unchanged historical result. No re-reading is required solely for that unchanged blob. Record the comparison evidence and preserve the original review attribution.
- **Same path, different blob SHA:** inspect the entire current file. Verify path, blob SHA, byte size, and complete end-of-file coverage. Compare the new content with the historical finding and update the existing record without erasing its history.
- **Historical path absent:** mark the historical item as removed from the pinned target snapshot. Preserve the old record and its original review.
- **Possible rename or move:** path/SHA matches are leads, not proof. Verify the relationship using repository history or content evidence. Until verified, preserve the old path and queue the new path as an addition.
- **New path:** inventory separately as an addition. Do not silently insert it into historical numbering or change the prior record sequence.

A source-tree listing is not a file review. A file is not complete merely because a partial response was returned. For text files over 400 lines, read consecutive chunks of at most 400 lines, with no gaps or overlaps, and verify the final line/EOF. For shorter text files, verify the entire content. For binary files, verify blob SHA and byte size and use a format-appropriate parser or renderer when available.

When a tool truncates or rejects content, mark the item blocked or incomplete and choose another reliable retrieval method. Never fill gaps from assumptions.

## 5. Ledger schema and evidence quality

Every detailed ledger record uses the same 15 fields, in this order:

1. Source repository/ref
2. Source SHA
3. Size
4. Coverage
5. Purpose
6. Dependencies / cross-references
7. Implementation / logic
8. Findings
9. RustChunk relevance
10. Decision
11. Target-version implications
12. Follow-up checks
13. RustChunk implementation mapping
14. Evidence required before adoption
15. Completion state

The source path and historical record number belong in the record heading. Keep the 15 fields intact. Do not replace missing evidence with a confident-sounding summary.

Separate statements made by the source project, observations directly verified in the reviewed file, results produced by parsers/tests/builds/runtime checks, and assumptions or unanswered questions.

Use explicit decision labels where applicable: Essential, Adaptable, Rewrite required, Unnecessary, Reference, Version-specific, and Optional/future. Multiple labels may apply; explain each briefly. A recommendation in a ledger is not permission to copy code or assets.

Completion states must describe the evidence actually obtained. Use states such as `UNREVIEWED`, `IN_PROGRESS`, `COMPLETE_STATIC`, `COMPLETE_PARSED`, `BLOCKED`, or `REMOVED_IN_TARGET` as appropriate. Do not use COMPLETE to imply runtime validation when only static inspection was performed.

## 6. Media and binary review

Maintain media provenance separately in `AUDIT_MEDIA_ARCHIVE.md`. Record source path, pinned source SHA, byte size, media type, inspection method, and concise observations.

- For images, record whether the actual image was rendered and visually inspected. Metadata or a filename alone is not visual review.
- For video, record whether playback was actually performed. A file listing, thumbnail, or metadata inspection is not video review.
- For audio, record whether it was actually played or decoded.
- For archives and structured binary data, record the parser/tool and whether extraction or parsing completed.
- If the required renderer or playback capability is unavailable, mark the item pending user review. Do not claim inspection.

The historical media archive is known to be incomplete. Do not claim complete historical media coverage until every relevant range and source item has been reconciled.

## 7. Work cadence and approval boundaries

Review historical records in batches of 100. Within each batch, use 25-record checkpoints to validate progress and catch drift early.

At the end of each 100-record batch, report:
- record range completed;
- unchanged, changed/re-read, removed, added, blocked, and unresolved counts;
- material engineering or compatibility findings;
- source and evidence limitations;
- exact next range proposed.

Stop at the 100-record boundary and wait for explicit user authorization before starting the next batch. Do not automatically cross an approval boundary. Related low-risk checks inside an authorized batch may be grouped, but unrelated or separately authorized work must remain separate.

## 8. Git and repository safety

Before every Git write:
1. Fetch the audit branch HEAD and compare it with the expected SHA.
2. Fetch `main` and record its SHA.
3. Confirm the target ref is `audit/initial-review`.
4. Confirm the proposed tree contains only authorized audit-administration files or specifically approved audit updates.

After every commit:
1. Fetch the new commit and branch ref.
2. Read back every changed file and verify its path and content.
3. Confirm the commit parent is the expected audit-branch HEAD.
4. Confirm `main` is unchanged.
5. Report the resulting commit SHA and exact changed-file list.

Never force-push. Never write to `main` as a workaround for permission or API errors. Never modify the Old repository, historical branches, or pinned Starling source.

## 9. Public-repository and licensing boundary

RustChunk is public. Do not commit credentials, tokens, private keys, signing files, `local.properties`, private user data, private crash data, private generated game data, Minecraft JARs, game assets, downloaded proprietary inputs, or decompiled/proprietary source.

Keep necessary local game inputs outside the public repository. Commit metadata, hashes, provenance, and original RustChunk-authored tooling only where appropriate. Before any future source-code reuse, review the exact file's license, copyright notices, dependency license, and applicable distribution conditions. A general project license or an upstream README is not sufficient proof that every file or game asset may be copied.

This protocol controls audit conduct. It does not choose RustChunk's final Minecraft version, authorize implementation, or authorize merging audit work into `main`.
