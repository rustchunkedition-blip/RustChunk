# RustChunk — Current Continuity

## Project mode

**Fresh start.** The new RustChunk project does not inherit the Old account's 1–3700 audit numbering, Ledger entries, Index rows, QA counts, media entries, or implementation decisions. Old is a read-only source of process lessons.

## Repositories and branches

- New RustChunk: \`rustchunkedition-blip/RustChunk\`
- Active preparation branch: \`audit/initial-review\`
- \`main\`: keep unchanged until the user explicitly approves a reviewed merge.
- Old RustChunk: \`imamirhosein/RustChunk\`; read-only.
- Starling reference: \`rustchunkedition-blip/starling-fork\`; read-only at the pinned commit below.

## Pinned Starling reference

- Commit: \`0e5bb58a44efa8e38ee067172a11e3c573829976\`
- Recursive tree: \`6acb102d50d80693b093ea955441659e2e438a09\`
- Tree inventory checked: 12,916 entries, complete and not truncated.
- Source identifies Starling v0.9.0 and Minecraft Java Edition 26.3.

Re-fetch and verify the pin before starting a source-study batch. Do not substitute a moving branch.

## Target and product decisions

RustChunk's target Minecraft Java version is **UNRESOLVED**. The Old project historically used Minecraft Java 1.20.1 / Forge 47.x / Android. The current Starling pin identifies Minecraft Java Edition 26.3. Neither is automatically the new project's target.

The first milestone, Vanilla/mod-loader scope, Android minimum version, supported ABIs, device performance baseline, runtime/Java arrangement, and distribution model are also pending explicit project decisions.

## What has been completed in this fresh setup

- The existing Old-account methodology documents were inspected read-only.
- The Old standalone Ledger template file did not exist; the 15-field structure was learned from actual Ledger records and QA.
- The current foundation documents have been rewritten for a clean start and to prevent known historical process errors.
- The new source-review record sequence has not started.
- No current Starling source file has been approved as reviewed under the new sequence.
- No architecture pillar has been created or implemented.
- No build, test, APK, device-launch, gameplay, Forge, or multiplayer result is claimed.

## Lessons retained from Old

- Pin repository, commit, tree, path, blob SHA, and byte size; never rely on a moving branch or incomplete listing.
- Read text files completely through EOF; use contiguous chunks for long files.
- Use a single exact 15-field Ledger schema.
- Keep QA append-only and verify Index/Ledger alignment.
- Keep the primary decision separate from qualifiers.
- Keep media entries linked to the same audit ID; do not claim a video was reviewed without playback.
- Verify file-range boundaries and do not count out-of-scope reads.
- Distinguish static inspection from executed tests, builds, and runtime evidence.

## Current stage

**FOUNDATION DOCUMENTATION — READY FOR FINAL READ-BACK QA.**

The next project activity after this setup is an architecture-discovery session: map Starling's relevant modules and runtime flow, identify candidate RustChunk pillars, document interfaces/dependencies/risks, and submit the proposed pillar map for approval. Do not begin implementation during discovery.

## Resume rules

Before resuming:
1. Re-read this document and \`AUDIT_PROTOCOL.md\`.
2. Re-fetch the audit branch HEAD and confirm \`main\` remains untouched.
3. Re-verify the Starling source pin and tree.
4. Check \`AUDIT_QA_LOG.md\` for the last completed event.
5. Continue only within the user's current authorization boundary.
