# RustChunk — Permanent Image and Video Archive

## Purpose and scope

This is the single chronological archive for image and video files reviewed during the new RustChunk source study. It is an evidence archive, not a generic catalogue of every binary file.

Follow the useful Old-project rule: every image/video review has one record in the normal Ledger and a corresponding entry here, using the same new audit ID, source path, and media type. Neither document replaces the other.

The Old archive was explicitly incomplete. Its old numbering, media entries, estimates, and coverage are not imported. New-project media coverage starts as **NOT STARTED**.

## Source and review boundaries

- Active Starling source: \`rustchunkedition-blip/starling-fork\`.
- Pinned commit: \`0e5bb58a44efa8e38ee067172a11e3c573829976\`.
- Pinned tree: \`6acb102d50d80693b093ea955441659e2e438a09\`.
- Verify path, source SHA, and exact byte size against this pin before creating an archive entry.
- Do not fetch or visually review media outside the currently authorized source-review range.

Images and videos are archived here. Other binary formats are documented in their ordinary Ledger records using a format-appropriate parser/tool.

## Image review rules

When rendering is available:
- Render the actual image, not only its filename, metadata, or a reference screenshot.
- Record dimensions only when measured.
- Describe visible content, readable UI text, layout, context, notable details, and relevant limitations.
- Distinguish visible facts from claims printed inside the image. A screenshot's claim is not independent proof of the feature it describes.
- Record whether the review was full-resolution or limited.

When rendering is unavailable, mark **NEEDS USER REVIEW**. Do not call it visually reviewed.

## Video review rules

- Identify the file as video and record verified format/metadata where available.
- Unless actual playback and inspection are performed, mark **NEEDS USER WATCH**.
- A filename, poster frame, thumbnail, or metadata record is not video review.
- Record the exact inspected duration/range if playback does occur.

## Entry format

### Audit entry <NEW ID> — IMAGE|VIDEO — <REVIEW STATUS>

- **Source path:** <path>
- **Source repository/ref:** <exact repository and immutable commit>
- **Source SHA:** <blob SHA>
- **Source size:** <exact bytes>
- **Media type/format:** <verified format>
- **Inspection method:** <renderer/player and method>
- **Review status:** <VISUALLY REVIEWED / PLAYBACK REVIEWED / NEEDS USER REVIEW / NEEDS USER WATCH / BLOCKED>
- **Observed content:** <factual description>
- **Claims shown:** <claims visible in the asset, explicitly unverified unless independently tested>
- **RustChunk relevance:** <context only; no adoption implied>
- **Limitations/follow-up:** <what remains unknown>

## Completeness and safety

- Keep entries in the same order as their corresponding new audit IDs.
- Verify every Ledger image/video record has exactly one matching archive entry and vice versa.
- Do not create a separate media-only numbering system.
- Do not infer total image/video counts from estimates or file extensions alone.
- Do not copy Starling or Minecraft assets into the public RustChunk repository as part of an audit.
- Media provenance does not grant redistribution rights. Review the exact asset/dependency license before any use.
