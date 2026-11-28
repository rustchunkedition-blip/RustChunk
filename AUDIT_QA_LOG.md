# RustChunk — Fresh-Start QA Log

This log is append-only. It records setup checks, source-review checkpoints, corrections, failures, and read-back verification for the new RustChunk project. Do not import Old QA entries or rewrite past events.

## 2026-11-28 — Read-only study of Old audit method

- **Old repository/ref:** \`imamirhosein/RustChunk\` at branch \`starling-1.20.1-port-audit\`, HEAD \`24d207aa628cf4e497dd9023e1cd2bfa12f65fa3\`.
- **Access:** read-only. No write operation was performed on Old.
- **Documents examined:** \`.gitignore\`, \`AUDIT_PROTOCOL.md\`, \`AUDIT_CONTINUITY.md\`, \`AUDIT_INDEX.md\`, \`AUDIT_QA_LOG.md\`, \`AUDIT_MEDIA_ARCHIVE.md\`, and a representative Ledger file \`AUDIT_LEDGER_3601_3800.md\`.
- **Observed Old blob SHAs:**
  - \`.gitignore\`: \`340617c75f6830aed1411d03a6de4fc88f00f28d\`
  - \`AUDIT_PROTOCOL.md\`: \`72cc7c43e32c02e5ffc526c3b9013dd8351f7322\`
  - \`AUDIT_CONTINUITY.md\`: \`1754d57b3ddbf36c64031e4667815dda6a917687\`
  - \`AUDIT_INDEX.md\`: \`b91c79b7f8f72a3d9996360e4c2e987f34fd4e43\`
  - \`AUDIT_QA_LOG.md\`: \`4facb822c678e337d3a3ea5928546c21c1f29e80\`
  - \`AUDIT_MEDIA_ARCHIVE.md\`: \`b6af446f5c99760b3122be85178d0d2263845c31\`
  - \`AUDIT_LEDGER_3601_3800.md\`: \`f231e5364df14d0834a958f2360b0c7080382580\`
- **Template finding:** Old did not contain a standalone \`AUDIT_LEDGER_TEMPLATE.md\`. The 15-field schema was derived from actual Ledger records and protocol/QA instructions.
- **Historical range caution:** the inspected Ledger file named \`AUDIT_LEDGER_3601_3800.md\` documents an authorized range of 3601–3700 and contains entries only through 3700. Do not infer 3701–3800 from the filename.
- **Method lessons retained:** immutable source pin; complete tree verification; path/SHA/size verification; EOF coverage; contiguous chunks for long files; exact 15-field validation; Index/Ledger cross-check; append-only QA; media evidence separated from source claims; user authorization boundaries.
- **Known failure patterns to prevent:** trailing-LF off-by-one line counts; adjacent fields/Index rows joined by missing newlines; malformed source SHA; Ledger filename/range mismatch; Index/Ledger decision drift; use of a qualifier as a primary decision; accidental out-of-scope reads; flawed numeric range selection during read-back; media archive treated as complete despite documented backfill gaps.
- **Historical target boundary:** Old records describe a 1.20.1 / Forge 47.x / Android project. The active Main-account Starling pin identifies Minecraft Java Edition 26.3. RustChunk's new target remains unresolved; no historical target is inherited.
- **Repository-path caution:** an old protocol source-reference path was not carried forward without verification. New source identity must always include the exact repository owner/name and immutable commit, not SHA alone.
- **New-project disposition:** no Old record IDs, findings, QA counts, or media entries have been imported into the new Index. No current Starling source file has been audited by this event.

## 2026-11-28 — New project baseline

- **RustChunk repository:** \`rustchunkedition-blip/RustChunk\`.
- **Working branch:** \`audit/initial-review\`.
- **Initial branch HEAD before this document refresh:** \`1676520369a9ed43cbd31faccc51b2f7d71388ee\`.
- **main HEAD observed:** \`da9377fbbd1ba7207ed7077c5d29b0d595fa6469\`.
- **Pinned Starling source:** \`rustchunkedition-blip/starling-fork @ 0e5bb58a44efa8e38ee067172a11e3c573829976\`.
- **Pinned recursive tree:** \`6acb102d50d80693b093ea955441659e2e438a09\`; 12,916 entries; complete and not truncated at setup.
- **Target Minecraft version:** UNRESOLVED.
- **Source-review records created:** 0.
- **Architecture pillars created:** 0.
- **Builds/tests/APKs/device/gameplay results:** none claimed.

## Future QA event template

### YYYY-MM-DD — <CHECK OR AUTHORIZED RANGE>

- **Scope:** <exact record IDs, paths, source pin, or operation>
- **Expected state:** <expected SHA, byte size, ref, or result>
- **Observed state:** <actual result and immutable identifiers>
- **Method and coverage:** <tool/method, line ranges, EOF, parser, or runtime coverage>
- **Cross-document checks:** <Index/Ledger/Media relationships and counts>
- **Result:** <PASS / FAIL / BLOCKED / INCONCLUSIVE>
- **Evidence:** <commit, tree, blob, test report, screenshot, or other verifiable evidence>
- **Limitations:** <what this evidence does not establish>
- **Follow-up:** <one concrete next action>

## QA invariants

- Never record PASS for an operation that did not complete.
- Preserve exact errors and identifiers.
- Never claim tests/build/runtime checks merely because source or test files were inspected.
- Keep QA append-only; use a correction event to repair a previous record.
- Verify the actual first and last IDs in every Ledger filename range.
- Verify all 15 fields exactly once per record.
- Verify Index/Ledger ID, path, SHA, and primary-decision consistency.
- Confirm user authorization before crossing a batch boundary.
- After each repository write, read back the changed files and confirm \`main\` did not move.

## 2026-11-28 — Foundation refresh commit verification

- **Scope:** clean-start rewrite of the seven foundation documents; no source-code implementation or Starling file review.
- **Commit:** `79fd7426c1ad2419c37b8b593dbe921398025687`.
- **Parent:** `1676520369a9ed43cbd31faccc51b2f7d71388ee`.
- **New audit branch HEAD after update:** `79fd7426c1ad2419c37b8b593dbe921398025687`.
- **Files read back from GitHub:** `.gitignore`, `AUDIT_PROTOCOL.md`, `AUDIT_CONTINUITY.md`, `AUDIT_INDEX.md`, `AUDIT_LEDGER_TEMPLATE.md`, `AUDIT_QA_LOG.md`, and `AUDIT_MEDIA_ARCHIVE.md`.
- **Read-back result:** all seven returned blob SHAs matched the expected tree entries; content was present for every file.
- **Tree:** `09b2b4c38c2a09e8eb428d97ec6600db615744a3`; recursive result complete, not truncated; seven target paths present.
- **main:** remained at `da9377fbbd1ba7207ed7077c5d29b0d595fa6469`.
- **Old:** no write operations performed.
- **Disposition:** foundation documentation refresh verified. New source-review records remain at 0; architecture pillars remain at 0; target Minecraft version remains unresolved. No implementation, build, test, APK, device, or gameplay result is claimed.
