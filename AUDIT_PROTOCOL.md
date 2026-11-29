# RustChunk — Project Foundation and Source-Study Protocol

## 1. Purpose

RustChunk is being established as a fresh project in the Main GitHub account. The purpose of this protocol is to prepare a reliable foundation, study the pinned Starling source as an engineering reference, identify the architecture pillars RustChunk actually needs, and only then begin implementation.

This is a clean start. The historical Old-account audit is methodological reference material only. Do not import its audit numbering, Index rows, Ledger findings, QA counts, media records, implementation decisions, or unfinished work into the new project. New source-review records begin at 1 only after the scope and selection rules have been explicitly established.

Studying Starling does not mean copying Starling wholesale. RustChunk must have its own requirements, boundaries, architecture, code, provenance, tests, and release criteria.

## 2. Repositories, access, and branch policy

### New RustChunk project
- Repository: \`rustchunkedition-blip/RustChunk\`
- Preparation and review branch: \`audit/initial-review\`
- Keep \`main\` unchanged during foundation preparation, source study, and architecture design.
- Make approved documentation and audit-administration changes on the audit branch.
- Do not merge or move work to \`main\` until review gates are complete and the user explicitly approves.

### Explicit branch-protection decision (2026-11-29)
The user inspected GitHub Settings → Branches and Rulesets. No classic branch protection rules or repository rulesets were present. The user explicitly declined creating any rule and instructed that no repository settings be imposed or changed. This is accepted and does not block source review. Do not create or change rules without new explicit user authorization. Operational controls in Section 10 are mandatory substitutes; they do not mean formal GitHub branch protection exists.

### Old project
- Repository: \`imamirhosein/RustChunk\`
- Account and repository are strictly read-only.
- Use its documents and implementation history to learn methods, identify prior mistakes, and avoid repeating them.
- Do not create branches, commits, files, comments, patches, or other changes in Old.
- Do not assume an Old decision or target automatically applies to the new RustChunk project.

### Starling reference source
- Repository: \`rustchunkedition-blip/starling-fork\`
- Pinned commit: \`0e5bb58a44efa8e38ee067172a11e3c573829976\`
- Pinned recursive tree: \`6acb102d50d80693b093ea955441659e2e438a09\`
- Verified inventory at setup: 12,916 entries; recursive result complete and not truncated.
- The pinned snapshot identifies Starling v0.9.0 and Minecraft Java Edition 26.3.
- Treat the source as read-only. Use this exact commit for any review performed under this protocol; never substitute a moving branch without recording and approving a new pin.

The Starling application release and the Minecraft Java version it contains are distinct facts. Neither one decides RustChunk's target version.

## 3. Confirmed project definition and remaining decisions

Confirmed:
- Target: **Minecraft Java Edition 1.20.1 Vanilla**. Forge is not part of the first playable target.
- Goal: bring up a working, playable game on Android by whichever technically reliable route is simplest.
- Reference device: **Samsung Galaxy A22 4G, 6 GB RAM, 128 GB storage**.
- Direction: Starling is an Android-oriented project derived from Horizon, whose primary project is for PC. No suitable existing Starling release is known to run Minecraft 1.20.1. RustChunk must comprehensively study and document Starling's files and architecture, then port/rewrite what is required for 1.20.1 Vanilla.

Still to be discovered: exact first playable boundary and measurable stability criteria; Android minimum API/ABIs beyond the A22 baseline; Java/runtime arrangement, native boundaries, rendering/input and packaging; distribution, licensing, assets and updates; and which Starling components can be reused conceptually, adapted, or rewritten after full review.

Do not treat Starling 26.3 as compatible with 1.20.1. Do not silently switch to Forge or another Minecraft version. Report blockers and propose alternatives rather than changing the target.

## 4. Foundation gates

Work proceeds through these gates in order. A later gate cannot be marked complete by assumptions from an earlier one.

### Gate A — Project definition
Record the confirmed goal (playable Android game by the simplest reliable route), Minecraft 1.20.1 Vanilla target, Galaxy A22 4G / 6 GB RAM / 128 GB baseline, and exclusions. Derive first-playable scope and stability criteria from complete Starling/Horizon discovery. Keep future features separate.

### Gate B — Repository and source foundation
Verify repository ownership, branch policy, source commit/tree pin, license/provenance boundaries, .gitignore protection, and documentation read-back. Confirm that Old is read-only and main remains unchanged.

### Gate C — Architecture discovery
Study relevant Starling manifests, module boundaries, runtime entry points, Android integration, rendering/input flow, world/data systems, networking boundaries, asset preparation, persistence, and build pipeline. Record what was actually inspected. Do not infer a working end-to-end client from crate names, README claims, screenshots, test fixtures, or source presence.

### Gate D — Pillar design
For each proposed RustChunk architecture pillar, write a short specification with:
- purpose and first-milestone responsibility;
- explicit non-responsibilities;
- public interfaces/data contracts;
- dependencies and dependency direction;
- lifecycle and ownership rules;
- platform/version assumptions;
- test strategy and measurable acceptance criteria;
- risks, unknowns, and alternatives.

Keep pillars loosely coupled and independently testable. Do not create code or package/module scaffolding merely because a pillar name sounds plausible. The user reviews and approves the pillar map before implementation starts.

### Gate E — Implementation readiness
Before coding a pillar, verify that its prerequisites and interfaces are stable, target-version assumptions are known, required source/data inputs are legally obtainable, tests are defined, and the user has approved implementation scope.

## 5. Source pinning and review evidence

Before a source-study session:
1. Fetch the pinned Starling commit and recursive tree.
2. Verify commit SHA, tree SHA, total entry count, and \`truncated:false\`.
3. Record the exact repository owner/name as well as the SHA. A correct SHA attached to the wrong repository path is not valid provenance.
4. Select only files within the authorized review scope.
5. Verify each selected path, blob SHA, and exact byte size against the pinned tree.

For UTF-8 text:
- Read the complete file through EOF.
- Files longer than 400 logical lines must be read in consecutive chunks of no more than 400 lines, with no gaps or overlaps.
- Record exact line ranges and verify the final line.
- Count logical lines consistently: a terminal LF does not create an additional empty logical line. Preserve exact byte size from the blob; do not calculate size from normalized text.
- If content is truncated, unavailable, or cannot be verified, mark the record BLOCKED or INCOMPLETE.

For binary files:
- Verify path, blob SHA, and byte size.
- Identify the format using a reliable signature/parser where available.
- Record the actual parser, renderer, or playback method and its result.
- Do not claim visual inspection, playback, extraction, or parsing unless it actually happened.

## 6. Review records and decisions

Each reviewed source path receives one stable record ID. Do not reuse IDs, silently renumber records, or assign two IDs to the same source path unless a documented reason is approved.

Each detailed Ledger record uses the exact 15-field schema in \`AUDIT_LEDGER_TEMPLATE.md\`. The path and record ID belong in the heading.

Use one primary decision per record:
- **Essential** — required for the approved RustChunk milestone, subject to implementation and license review.
- **Adaptable** — the concept or limited implementation can be adapted after target-specific validation.
- **Rewrite required** — useful behavior or design is relevant, but implementation must be independently rewritten.
- **Unnecessary** — outside the approved scope or offers no meaningful value.
- **Undetermined** — evidence or project decisions are insufficient.

Use qualifiers separately, where useful: Reference, Version-specific, Optional/future, Test-only, Fixture-only, Media-image, Media-video, or License-review-required. A qualifier such as Reference must never appear as the sole primary decision.

Every decision must have a reason tied to inspected evidence. An Index row and its Ledger record must agree on record ID, path, and primary decision.

## 7. Index and Ledger organization

- `AUDIT_INDEX.md` is the canonical global list of source-review records actually created. A selected/unreviewed path is not a completed record.
- `AUDIT_LEDGER_TEMPLATE.md` defines the exact 15-field schema; it is not evidence that any file has been reviewed.
- The frozen path set and sequence for the first 200-file authorization are in `STARLING_REVIEW_SELECTION_0001_0200.tsv`; its rules and coverage controls are in `STARLING_SELECTION_REGISTER.md`.
- The TSV's sequence positions 0001–0200 are planned review order, not proof of review. When a row is actually processed, its sequence position becomes its stable new record ID. Keep IDs aligned with the row order; never skip, swap, reuse, or silently renumber a row.
- **Exactly one Ledger file per authorization.** The file contains the entire authorized range and is updated cumulatively as checkpoints complete. For this active Global authorization, the exact canonical path is `AUDIT_LEDGER_1_200.md`; all 200 records 0001–0200 must remain in this one file.
- Use the matching authorization-range name for future grants: `AUDIT_LEDGER_1_50.md` for Ordinary 50 and `AUDIT_LEDGER_1_100.md` for Exceptional 100. Do not create one Ledger per 25-file checkpoint or split at 50.
- The filename identifies the full authorized range, not the currently completed record count. At present `AUDIT_LEDGER_1_200.md` has records 0001–0050; after each checkpoint, append the next 25 records to this same file. The Index, selection TSV and QA log—not the filename—state the actual completion count.
- The authorization-wide file capacity is capped at **200 records**. This Global authorization therefore fits in one Ledger file without splitting.
- At every 25-source-file checkpoint, finish the next records in the same Ledger file and update relevant companion documents, commit the cumulative state, read it back, and pass QA before starting the next checkpoint.
- Never mix raw Git tree order with a different selection order. For the first 200, the selection TSV's row order is definitive. For a later authorization, freeze a new explicit selected set and ordering rule before assigning IDs.
- Paths outside the frozen authorization remain queued/unreviewed. Do not fetch or inspect them ahead of authorization.

## 8. QA discipline

\`AUDIT_QA_LOG.md\` is append-only. Record each setup check, review checkpoint, correction, failure, and verification as a dated event. Do not rewrite older QA events to make the history appear cleaner.

At each checkpoint, verify:
- record IDs are sequential and unique within the authorized range;
- source paths are unique unless an explicit exception is documented;
- every Ledger record has each of the 15 fields exactly once;
- path, SHA, and byte size match the pinned tree;
- the selection sequence is complete and unique; every selected path/SHA/size matches the pinned master manifest, and the queued remainder equals the master manifest minus the selected set;
- text coverage ranges are consecutive, complete, and end at EOF; every expected line is covered exactly once, with no gaps, overlaps, or skipped chunks;
- Index and Ledger IDs, paths, and primary decisions agree;
- Decision values use the approved primary/qualifier distinction;
- exactly one Ledger file is active for the authorization; its name matches the authorized range, and all present record IDs are sequential and within that range;
- out-of-scope files were not inspected or counted;
- reported build/test/runtime claims have actual execution evidence.

When correcting a mistake, add a correction event identifying the earlier record and exact change. Preserve the original finding where chronology matters. A QA PASS applies only to the checks stated; it does not imply semantic correctness or runtime success.

## 9. Review authorization, checkpoints, and work cadence

Exactly three review authorizations exist:

| Authorization | Source files | 25-file checkpoints |
|---|---:|---:|
| **Ordinary** | 50 | 2 |
| **Exceptional** | 100 | 4 |
| **Global** | 200 | 8 |

One reviewed source file produces one review record. Divide each authorization into consecutive checkpoints of **25 files**. At the end of every checkpoint, complete Ledger records and relevant Index/QA/Continuity/Protocol/Media updates, commit to GitHub, then read back every changed file. Verify commit/parent, blob SHAs, byte sizes, field labels and values, source evidence, EOF/coverage, Index/Ledger consistency, and branch state. Begin the next 25 files only after read-back QA passes.

A 25-file checkpoint is a mandatory registration/verification boundary, not a new-authorization boundary. A 50-file boundary inside an active 100/200 authorization is internal reporting only and does not cancel the larger grant. Stop for fresh authorization only after the full granted amount (50, 100, or 200 files), or earlier for a blocker, material decision, failed checkpoint, or explicit user stop. Never inspect beyond the active authorization.

There is exactly one Ledger file for the active authorization. Each checkpoint appends to and commits the same cumulative file; a 25-file boundary never creates a new Ledger. The filename identifies the authorization range, while the Index/TSV/QA log track how many records are actually complete. Maximum capacity is 200 records.

## 10. Git safety and verification

Before every write:
1. Fetch \`audit/initial-review\` and confirm its exact expected HEAD.
2. Fetch \`main\` and record its SHA.
3. Confirm the target branch is \`audit/initial-review\`.
4. Confirm the proposed tree contains only approved files and changes.
5. Use a non-force update with an expected-SHA guard.

After every commit:
1. Fetch the commit and branch ref.
2. Verify the commit parent equals the expected prior branch HEAD.
3. Read back every changed file.
4. Verify changed paths, blob SHAs, and byte sizes.
5. Confirm \`main\` is unchanged.
6. Record the commit SHA and verification result in the QA log.

Never force-push. Never write to \`main\` to work around a permission error. Never write to the Old repository or pinned Starling source.

## 11. Public repository, security, and licensing

The new RustChunk repository is public. Never commit:
- access tokens, passwords, OAuth secrets, private keys, signing keystores, or \`.env\` secrets;
- local machine paths or personal data;
- private crash reports, memory dumps, or diagnostic logs;
- downloaded Minecraft JARs, game assets, proprietary inputs, private generated game data, or decompiled proprietary source;
- build outputs or local game/runtime data that are meant to remain on the user's device.

Keep private inputs outside Git and record only lawful provenance, metadata, hashes, and original RustChunk-authored tools when appropriate. Inspect the exact license and notices for every dependency and candidate file. The upstream repository license does not automatically grant rights to redistribute Minecraft assets or every third-party component.

## 12. Completion definition for the foundation stage

The foundation stage is ready only when this protocol and companion documents pass read-back QA; the user-approved branch-safety decision and its operational controls are recorded (formal GitHub protections remain absent by choice); Minecraft 1.20.1 Vanilla and the Galaxy A22 4G / 6 GB RAM / 128 GB baseline are recorded; Starling source pin and provenance boundaries are recorded; complete source inventory and architecture-discovery method are ready without importing Old records; and the initial architecture-pillar proposal is grounded in discovery evidence and ready for user review.

Pillar design may begin only after the foundation is declared ready. Implementation begins only after the pillar map and each implementation scope are explicitly approved.