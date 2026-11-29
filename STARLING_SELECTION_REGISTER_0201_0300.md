# Starling — Exceptional 100-File Review Selection Register (0201–0300)

## Authorization and immutable source

- User authorization: exactly 100 source files, issued 2026-11-29.
- Global record IDs: 0201–0300; IDs continue after the completed 0001–0200 grant and are never reused.
- RustChunk write branch: `audit/initial-review`; main remains unchanged.
- Source: `rustchunkedition-blip/starling-fork`.
- Immutable source commit: `0e5bb58a44efa8e38ee067172a11e3c573829976`.
- Recursive tree: `6acb102d50d80693b093ea955441659e2e438a09`; 12,916 entries, 11,727 blobs, 1,189 trees, `truncated:false`.
- Selection file: `STARLING_REVIEW_SELECTION_0201_0300.tsv`.
- 200-record Ledger window: `AUDIT_LEDGER_201_400.md`; this authorization covers only its first half, IDs 0201–0300.
- This register and TSV are selection/coverage controls; they do not count as source-content review.

## Selection rationale

The completed 0001–0200 tranche concentrated on Android launcher/bootstrap, platform services, rendering entry points and packaging. This second 100-file tranche deliberately broadens discovery into the engine's underlying gameplay and data path: game launch orchestration; Java-compatible core primitives and world-generation math; protocol framing and version adapters; world/chunk/level state; and item/resource/model loading. It is a focused architecture tranche, not a claim that the selected modules are compatible with Minecraft 1.20.1.

Groups and exact counts:
- 01-game-entry: 7 files — game crate entry/build and launch tests.
- 02-core-primitives: 30 files — identifiers, positions, NBT, palettes, storage, Java-compatible random/noise/density and geometry.
- 03-protocol-wire: 20 files — adapter/session boundaries, 1.20.x adapters, framing, connection, packet states and registry.
- 04-world-state: 25 files — chunk/level state, block collision/properties, registries and world-generation entry points.
- 05-items-assets: 18 files — item/block data, equipment/enchantment/mining, resource loading, zip, model and blockstate baking.

## Deterministic order

The TSV order is authoritative. Group order is 01 through 05 as listed above; paths within each group are sorted case-sensitive ordinal ascending. The selected set contains exactly 100 unique paths, each absent from the first 200 selection and matched to the pinned source tree's blob SHA and byte size.

## Review rules

- At file start, verify repository, immutable commit/tree, exact path, blob SHA and byte size.
- Read UTF-8 text completely through EOF. More than 400 logical lines: consecutive non-overlapping chunks of at most 400 lines.
- Record all 15 fields in the one 200-ID-window Ledger; this grant may append only IDs 0201–0300. IDs must match TSV positions 0201–0300.
- Binary content requires a real format parser and honest coverage evidence; no visual/playback claim without actual inspection.
- At each 25-file checkpoint: update Ledger/TSV/Index/QA/Continuity, commit on audit branch with expected-SHA non-force guard, read back every changed file, verify all source evidence and main unchanged, then continue.
- Any inaccessible file, mismatch, missing range or failed QA blocks progression. Do not skip or replace a path.
- This is static review only unless a separate executed test/build/device event is recorded. Starling's 26.3 source is not presumed compatible with Minecraft 1.20.1 Vanilla.

## Queue boundary

This authorization covers exactly IDs 0201–0300, the first half of `AUDIT_LEDGER_201_400.md`. IDs 0301–0400 belong to the second half of that Ledger but remain unauthorized until the user explicitly grants another 100 source files. Do not fetch or review those IDs under the current grant. All other unselected paths remain queued.
