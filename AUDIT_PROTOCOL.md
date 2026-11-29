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
- The TSV's sequence positions are globally unique planned review IDs, not proof of review. For later authorizations, continue from the next unused ID after the prior authorization (here 0201–0300); never reset to 0001, skip, swap, reuse, or silently renumber a row.
- **One Ledger per 200-record ID window, not per 100-file authorization.** Each Ledger covers one consecutive 200-ID range.
- Canonical names follow the full 200-ID window: IDs 0001–0200 use `AUDIT_LEDGER_1_200.md`; IDs 0201–0400 use `AUDIT_LEDGER_201_400.md`; IDs 0401–0600 use `AUDIT_LEDGER_401_600.md`; continue the same pattern.
- A user grant of 100 source files fills only the next 100 IDs in the active 200-record Ledger. The current grant covers 0201–0300, the first half of `AUDIT_LEDGER_201_400.md`.
- The second half, IDs 0301–0400, may be reviewed only after the user explicitly grants a further 100 source files. That second 100-file grant completes the same `AUDIT_LEDGER_201_400.md`; it does not create a new Ledger.
- After IDs 0201–0400 are complete, the next separately authorized 100-file grant starts IDs 0401–0500 in the new `AUDIT_LEDGER_401_600.md`. Do not create a new Ledger at ID 0301.
- A 200-file grant fills one complete 200-ID Ledger; a 50-file grant fills only its explicitly authorized 50-ID segment. Never infer a later grant from a prior one.
- Selection TSV/register files name and freeze each grant's authorized subset (for example, `STARLING_REVIEW_SELECTION_0201_0300.tsv`); they do not determine Ledger filename or capacity.
- The Ledger filename always identifies the full 200-ID window, not the number of records currently present. The Index, selection TSV, Continuity and QA log report actual grant and completion state.
- At every 25-file checkpoint, append to the same active 200-ID Ledger and update the relevant companion records. Do not create a separate Ledger for a 25-file checkpoint or 100-file grant.
- Maximum capacity is 200 records per Ledger. Do not place records outside its named 200-ID window in that file.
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
- exactly one Ledger file is active for each 200-ID window; its filename matches the full 200-ID span, and present records are sequential and limited to the user-authorized subrange(s);
- out-of-scope files were not inspected or counted;
- reported build/test/runtime claims have actual execution evidence.

When correcting a mistake, add a correction event identifying the earlier record and exact change. Preserve the original finding where chronology matters. A QA PASS applies only to the checks stated; it does not imply semantic correctness or runtime success.

## 9. Review authorization, checkpoints, and work cadence

Grant sizes remain explicit and independent: 50, 100, or 200 source files. These are user authorization sizes, not Ledger sizes.

| Authorization | Source files | 25-file checkpoints |
|---|---:|---:|
| **Ordinary** | 50 | 2 |
| **Exceptional** | 100 | 4 |
| **Global** | 200 | 8 |

One reviewed source file produces one review record. Divide each grant into consecutive checkpoints of **25 files**. At the end of every checkpoint, complete Ledger records and relevant Index/QA/Continuity/Protocol/Media updates, commit to GitHub, then read back every changed file. Verify commit/parent, blob SHAs, byte sizes, field labels and values, source evidence, EOF/coverage, Index/Ledger consistency, and branch state. Begin the next 25 files only after read-back QA passes.

**Two consecutive 100-file grants fill one 200-record Ledger.** Complete the first 100 and report it at its exact authorized boundary; do not read the next 100 until the user explicitly issues that second grant. When granted, append those next 100 IDs to the remaining half of the same Ledger. The third 100-file grant after IDs 0201–0400 starts the next Ledger at IDs 0401–0500.

**An authorization is a completion obligation, not a discretionary stopping limit.** When the user grants 50, 100, or 200 source files, complete exactly that many files before treating the task as finished. Do not stop, ask for renewed approval, or end with only a proposed next step at a 25-file checkpoint, a 50-file reporting boundary, or any other partial point. Immediately continue to the next checkpoint after its QA PASS, until the full active authorization is complete. A 25-file checkpoint exists only to save verified progress and protect against interruption; it never closes the work session by itself.

If checkpoint QA fails, do not proceed to the next source file. Repair the affected checkpoint in the same authorization, append a correction event, re-read and re-verify it, then resume the remaining authorized files. A failed QA is a temporary quality gate, not permission to abandon the authorization. Only an explicit user stop, an unresolved blocker that genuinely prevents safe/accurate work, or completion of the full authorized count may end the run. Report a material decision/blocker accurately and preserve all verified records. Never inspect beyond the active authorization.

A 50-file boundary inside an active 100/200 authorization is internal reporting only and does not cancel the larger grant. Future grants use the exact number the user explicitly states; a usual preference for 100-file grants does not create standing authorization beyond a specific grant.

There is exactly one Ledger file for each 200-ID window. Each checkpoint and each separately granted 100-ID half appends to and commits the same cumulative file; a 25-file boundary or a 100-file authorization boundary never creates a new Ledger. The filename identifies the 200-ID window, while the Index/TSV/QA log track the current grant and actual completed count. Maximum capacity is 200 records.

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
## 13. Operating commands and collaboration controls

The following user-issued controls apply to all RustChunk work and must be followed together:

- `/NO AUTOPILOT`: do not expand scope, choose an unapproved architecture, change repositories/branches, or take irreversible action without authorization. Execute the full scope already explicitly authorized; do not use this rule as a reason to under-deliver or stop at an internal checkpoint.
- `/DELIBERATE THINKING`: reason carefully, sequence work, check source/repository state, and verify before claiming completion.
- `/BLINDSPOT`: look for missing evidence, hidden assumptions, incomplete fields, gaps and edge cases.
- `/SECONDORDER`: assess downstream effects of decisions and corrections before acting.
- `/REGRET`: prefer reversible, auditable actions and avoid unnecessary future cost.
- `/ANTI_ME`: do not agree automatically with the user or prior assistant output; respectfully challenge incorrect assumptions and correct assistant mistakes.

Progress updates and checkpoint commits are allowed during a grant, but they do not replace completion. Do not end at a checkpoint and ask the user to prompt the next one. After checkpoint QA PASS, continue automatically under the same grant.

Durable user decisions, corrections and operating-rule changes must be reflected promptly in the canonical external project records (`AUDIT_PROTOCOL.md`, `AUDIT_CONTINUITY.md`, and `AUDIT_QA_LOG.md`, as applicable). At every resume, re-read these records and follow the latest verified state. Do not claim ChatGPT account-level saved memory was edited unless that capability actually confirms the write.

## User collaboration rules — 2026-11-29

- **Exact-scope completion:** An explicit authorization for N source files means complete all N files. Do not stop at a 25-file checkpoint, at a 50-file internal reporting boundary, at 100 within a 200-file grant, or because the work has become lengthy. A checkpoint is only a commit/read-back/QA boundary; it never renews or limits authorization.
- **Checkpoint discipline:** Retain 25-file Git/QA checkpoints. After a failed checkpoint, repair and rerun QA, then continue the already authorized scope; do not silently abandon the remaining grant or ask for renewed permission. Stop at the exact authorized count, or for an actual unresolved blocker, explicit user stop or safety boundary.
- **Future batch sizes:** The user expects future grants to commonly be 100 files, but each task must follow the exact N explicitly granted; never assume a default amount.
- **Single Ledger:** One authorization uses one cumulative Ledger file. For the completed Global grant, all IDs 0001–0200 are in `AUDIT_LEDGER_1_200.md`; 25-file checkpoints update that same file.
- **Assistant operating commands:** `/NO AUTOPILOT` (no unapproved scope expansion or irreversible action); `/DELIBERATE THINKING` (deliberate reasoning and sequencing); `/BLINDSPOT` (look for omissions and unsupported assumptions); `/SECONDORDER` (consider downstream consequences); `/REGRET` (prefer reversible/auditable choices); `/ANTI_ME` (do not agree blindly; correct mistakes explicitly).
- **Memory continuity:** Keep project decisions and current progress reflected in the active conversation and durable project documentation. Do not claim account-level Saved Memory changed unless that capability actually confirms a change. Use the audit branch for external project records and leave `main` untouched until separately authorized.
