# RustChunk — Media and Binary Evidence Archive

## Purpose

This file records provenance and actual inspection evidence for image, video, audio, archive, and other binary files encountered during the Starling audit. It is not a catalogue of files that were merely listed by a tree API.

## Source and coverage status

- Active source: `rustchunkedition-blip/starling-fork` at `0e5bb58a44efa8e38ee067172a11e3c573829976`.
- Active source tree: `6acb102d50d80693b093ea955441659e2e438a09`.
- The recursive source tree contains 12,916 entries and was verified complete at setup.
- A complete media-path inventory for the active source has not yet been performed.
- The historical media archive in `imamirhosein/RustChunk` explicitly reports incomplete backfill. Historical media coverage is therefore **INCOMPLETE / NOT RECONCILED**.

Do not claim media coverage is complete until both historical records and the active pinned tree have been reconciled.

## Inspection standards

For every media/binary item that receives a review record:

- Verify source path, immutable source commit, Git blob SHA, and exact byte size.
- Identify the actual format using a reliable parser or file signature where possible; do not rely only on the extension.
- Images: record whether the full-resolution image was rendered and visually inspected. Record dimensions only when measured.
- Video: record whether the video was actually played and what portion was viewed. A thumbnail or metadata listing is not playback.
- Audio: record whether it was actually decoded or played.
- Archives: record whether the archive was opened, whether extraction completed, and whether every relevant member was inventoried.
- Structured binary formats: record parser/tool version and parse outcome.
- If actual rendering, playback, parsing, or extraction was unavailable, mark the item pending or blocked and state the limitation.

A file's presence, filename, extension, hash, or metadata does not establish its visual or runtime meaning.

## Per-item record template

### <SOURCE PATH>

- **Source repository/ref:** <repository and immutable commit SHA>
- **Source SHA:** <Git blob SHA>
- **Size:** <exact bytes>
- **Detected format:** <format and detection method>
- **Purpose/context:** <verified context or unknown>
- **Inspection method:** <renderer, player, parser, or tool and version>
- **Coverage:** <full render/playback/parse, partial range, metadata-only, or unavailable>
- **Observed details:** <concise factual observations>
- **Dependencies/cross-references:** <verified related paths>
- **RustChunk relevance:** <candidate relevance; no adoption implied>
- **Decision:** <reference/adaptable/unnecessary/version-specific/pending>
- **Limitations:** <what was not inspected or established>
- **Evidence:** <captured metadata, tool output, or user-review status>
- **Completion state:** <COMPLETE_VISUAL / COMPLETE_PLAYBACK / COMPLETE_PARSE / METADATA_ONLY / PENDING_USER_REVIEW / BLOCKED>

## Prohibited conclusions

- Do not claim an image was visually reviewed unless the image itself was rendered and inspected.
- Do not claim a video or audio file was reviewed from its filename, thumbnail, or metadata.
- Do not infer that a game asset is licensed for redistribution because it exists in the source repository.
- Do not copy upstream media or Minecraft game assets into the public RustChunk repository as part of this audit.
