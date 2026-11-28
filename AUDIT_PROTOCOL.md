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

## 3. Decisions that must not be guessed

The following project decisions remain open until explicitly decided:

- RustChunk's target Minecraft Java version.
- The first supported gameplay scope (for example, Vanilla single-player versus additional server, mod-loader, or multiplayer requirements).
- Android minimum OS/API level, supported ABIs, and the reference device/performance class.
- Runtime and Java strategy, including which components run natively and which are supplied by an Android runtime.
- Distribution, licensing, asset acquisition, and update model.

The Old project historically targeted Minecraft Java 1.20.1, Forge 47.x, and Android. The current Starling pin identifies Minecraft Java 26.3. These are not interchangeable. Do not select 1.20.1, Forge 47.x, or 26.3 by inheritance or convenience. Until the target is decided, mark version-sensitive architecture and implementation choices as BLOCKED / TARGET UNRESOLVED.

## 4. Foundation gates

Work proceeds through these gates in order. A later gate cannot be marked complete by assumptions from an earlier one.

### Gate A — Project definition
Record the product goal, first milestone, target game version, supported platform/device baseline, runtime model, and explicit exclusions. Separate the first playable milestone from future features. Do not allow launcher polish, mod systems, or multiplayer features to silently expand the first milestone.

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

- \`AUDIT_INDEX.md\` is the canonical global list of new review records.
- \`AUDIT_LEDGER_TEMPLATE.md\` defines the record schema; it is not evidence that any file has been reviewed.
- Use one Ledger file per authorized 50-record batch, with a filename whose range exactly matches the first and last record IDs it contains (for example, \`AUDIT_LEDGER_0001_0050.md\`).
- Do not append records outside the filename's range. Do not split or merge Ledger stages without updating and verifying all cross-references.
- Choose and record one deterministic path-ordering rule before the first batch. The default is case-sensitive lexicographic path order over the explicitly selected blob paths, after excluding paths already indexed.
- Never mix raw Git tree ordering and a separately sorted path ordering in the same sequence.
- New source paths discovered outside the active approved range are queued in the Index as unreviewed additions only if the current scope permits inventory; do not read them ahead of authorization.

## 8. QA discipline

\`AUDIT_QA_LOG.md\` is append-only. Record each setup check, review checkpoint, correction, failure, and verification as a dated event. Do not rewrite older QA events to make the history appear cleaner.

At each checkpoint, verify:
- record IDs are sequential and unique within the authorized range;
- source paths are unique unless an explicit exception is documented;
- every Ledger record has each of the 15 fields exactly once;
- path, SHA, and byte size match the pinned tree;
- text coverage ranges are consecutive, complete, and end at EOF;
- Index and Ledger IDs, paths, and primary decisions agree;
- Decision values use the approved primary/qualifier distinction;
- filename ranges match the exact Ledger contents;
- out-of-scope files were not inspected or counted;
- reported build/test/runtime claims have actual execution evidence.

When correcting a mistake, add a correction event identifying the earlier record and exact change. Preserve the original finding where chronology matters. A QA PASS applies only to the checks stated; it does not imply semantic correctness or runtime success.

## 9. Work cadence and user authorization

- Work in groups of 50 source records when a source-review batch is authorized.
- Use 25-record internal checkpoints to detect ordering, coverage, and schema errors early.
- If the user's authorization explicitly covers all 50, continue through the 25-record checkpoint unless a blocker or material decision arises.
- At the 50-record boundary, report completed range, unchanged/changed/removed/blocked counts where applicable, key findings, QA results, and the next proposed range; then stop for fresh authorization.
- Never inspect files beyond the authorized boundary merely to get ahead.
- Related low-risk checks inside the authorized scope may be batched. Do not bundle unrelated work or bypass a separate approval gate.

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

The foundation stage is ready only when:
- this protocol and its companion documents have been read back and QA-checked;
- repository and branch protections are verified;
- the target-version and first-milestone decision gates are either resolved or explicitly listed as blockers;
- the Starling source pin and legal/provenance boundaries are recorded;
- no historical Old records have been silently imported;
- the initial architecture-pillar proposal is ready for user review.

Only after this stage is declared ready may pillar design begin. Implementation begins only after the pillar map and each implementation scope are explicitly approved.
