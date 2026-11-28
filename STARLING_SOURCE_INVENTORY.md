# Starling Source Inventory — pinned structural snapshot

## Identity and verification

| Field | Value |
|---|---|
| Repository | `rustchunkedition-blip/starling-fork` |
| Branch observed at inventory time | `starling` |
| Immutable commit | `0e5bb58a44efa8e38ee067172a11e3c573829976` |
| Recursive tree SHA | `6acb102d50d80693b093ea955441659e2e438a09` |
| Git tree result | Complete; `truncated=false` |
| Total Git tree entries | 12,916 |
| Blob/file entries | 11,727 |
| Tree/directory entries | 1,189 |
| Sum of blob byte sizes | 180,651,889 bytes |
| Inventory date | 2026-11-28 |
| RustChunk target | Minecraft Java Edition **1.20.1 Vanilla** |
| Version labels in pinned Starling snapshot | Starling **v0.9.0** / Minecraft Java Edition **26.3** |

The Starling release number and the Minecraft version are different values. This inventory does not establish compatibility with Minecraft 1.20.1.

The machine-readable companion `STARLING_TREE_MANIFEST.tsv` records every returned tree and blob entry as `kind, size_bytes, object_sha, path`. Directory sizes are blank because Git tree objects do not report a directory byte-size. For a blob, size and SHA are the values returned by the pinned Git tree.

## What this inventory proves — and does not prove

This is a **structural Git-tree inventory**. It proves which paths and Git objects were present in the pinned tree response and records their reported blob sizes and object SHAs. It does not prove that a file's contents were read, understood, built, tested, executed, or found compatible with RustChunk's target.

No source-review record ID is assigned by this inventory. The 11,727 blobs remain unreviewed until they are individually selected under an explicit source-review authorization, fetched, checked against this pin, read through EOF (or processed by the approved binary-evidence method), and recorded in the Ledger. Inventory work does not count as a completed source-review file.

The source tree contains both implementation candidates and non-source material: documentation, images, compiled/generated or prepared data, test fixtures, benchmarks, third-party code, mod content, build configuration, and release packaging. These categories must not be treated as equivalent implementation candidates.

## Top-level inventory

| Top-level path | Files | Directories | Blob bytes |
|---|---:|---:|---:|
| `.cargo` | 1 | 1 | 224 |
| `.claude` | 1 | 3 | 4,006 |
| `.dockerignore` | 1 | 0 | 114 |
| `.gitattributes` | 1 | 0 | 768 |
| `.githooks` | 2 | 1 | 1,244 |
| `.github` | 24 | 4 | 97,336 |
| `.gitignore` | 1 | 0 | 913 |
| `AGENTS.md` | 1 | 0 | 34,339 |
| `benchmarks` | 71 | 14 | 8,130,589 |
| `Cargo.lock` | 1 | 0 | 175,263 |
| `Cargo.toml` | 1 | 0 | 7,855 |
| `CLAUDE.md` | 1 | 0 | 9 |
| `clippy.toml` | 1 | 0 | 2,098 |
| `CONTRIBUTING.md` | 1 | 0 | 6,223 |
| `crates` | 7,445 | 699 | 102,620,733 |
| `docs` | 479 | 48 | 13,103,226 |
| `flake.lock` | 1 | 0 | 567 |
| `flake.nix` | 1 | 0 | 6,636 |
| `GOVERNANCE.md` | 1 | 0 | 44,250 |
| `launcher` | 416 | 59 | 21,365,067 |
| `LICENSE` | 1 | 0 | 1,099 |
| `licenses` | 2 | 1 | 2,512 |
| `mods` | 416 | 29 | 3,863,346 |
| `native-mods` | 9 | 4 | 24,353 |
| `nix` | 8 | 2 | 24,138 |
| `packaging` | 186 | 59 | 1,635,743 |
| `README.md` | 1 | 0 | 17,570 |
| `research-lock.json` | 1 | 0 | 3,444 |
| `roadmap` | 5 | 2 | 152,444 |
| `ROADMAP.md` | 1 | 0 | 63,741 |
| `SYNC.md` | 1 | 0 | 2,545 |
| `tests` | 293 | 5 | 1,843,154 |
| `third_party` | 529 | 100 | 11,743,162 |
| `THIRD_PARTY_NOTICES.md` | 1 | 0 | 40,249 |
| `tools` | 1,817 | 155 | 15,598,014 |
| `xtask` | 5 | 3 | 34,915 |

## File extension distribution

Counts are by final filename suffix across all blobs; extension is only a locator, not a semantic classification.

| Suffix | Blob count |
|---|---:|
| `rs` | 7,530 |
| `py` | 1,576 |
| `md` | 476 |
| `java` | 430 |
| `json` | 402 |
| `png` | 261 |
| `toml` | 195 |
| `txt` | 155 |
| `tsv` | 125 |
| `svg` | 117 |
| `wgsl` | 57 |
| `sh` | 37 |
| `c` | 33 |
| `mcmeta` | 26 |
| `fsh` | 21 |
| `vsh` | 21 |
| `h` | 21 |
| `[no extension]` | 19 |
| `yml` | 19 |
| `webp` | 15 |
| `ttf` | 14 |
| `gitignore` | 12 |
| `lock` | 12 |
| `jsonl` | 11 |

## Rust workspace crate directories

The recursive tree contains **75 immediate crate directories** under `crates/`. The table below is a path-count inventory, not a dependency graph or a claim about each crate's runtime role.

| Crate directory | Files | Nested directories | Blob bytes |
|---|---:|---:|---:|
| `horizon-client` | 2,913 | 216 | 56,293,022 |
| `horizon-mod-vocab` | 1,335 | 24 | 4,177,584 |
| `horizon-world` | 634 | 32 | 8,054,988 |
| `horizon-client-render` | 536 | 55 | 12,864,079 |
| `horizon-mod-api-gen` | 284 | 20 | 1,507,544 |
| `horizon-mod-wasm` | 183 | 28 | 1,162,698 |
| `horizon-mod-api` | 161 | 12 | 750,810 |
| `horizon-perf` | 148 | 10 | 776,941 |
| `horizon-protocol` | 133 | 22 | 2,783,737 |
| `horizon-theme` | 105 | 5 | 1,638,609 |
| `horizon-core` | 97 | 17 | 1,134,979 |
| `horizon-mod-package` | 78 | 21 | 952,316 |
| `horizon-shaders` | 77 | 11 | 1,067,111 |
| `horizon-shader-api` | 47 | 16 | 288,984 |
| `horizon-items` | 46 | 6 | 724,218 |
| `horizon-server` | 46 | 4 | 879,921 |
| `cargo-horizon-mod` | 40 | 9 | 274,105 |
| `horizon-port-pack` | 39 | 6 | 770,167 |
| `horizon-assets` | 38 | 6 | 486,149 |
| `horizon-threads` | 30 | 6 | 295,937 |
| `horizon-optifine` | 27 | 5 | 430,890 |
| `horizon-perf-format` | 27 | 9 | 137,383 |
| `horizon-telemetry-server` | 27 | 4 | 316,654 |
| `horizon-client-core` | 25 | 2 | 481,860 |
| `horizon-client-input` | 22 | 2 | 460,756 |
| `horizon-command` | 21 | 2 | 518,951 |
| `horizon-mod-runtime` | 19 | 3 | 230,950 |
| `horizon-prepare` | 19 | 3 | 337,403 |
| `horizon-cosmetics` | 17 | 2 | 236,122 |
| `horizon-polytone` | 17 | 2 | 164,639 |
| `horizon-mod-surface` | 15 | 1 | 429,525 |
| `horizon-friends` | 14 | 1 | 184,230 |
| `horizon-server-files` | 14 | 2 | 113,558 |
| `horizon-mod-registry` | 13 | 2 | 208,532 |
| `horizon-relay` | 13 | 2 | 105,453 |
| `horizon-mod-points` | 12 | 2 | 38,221 |
| `horizon-hooks` | 10 | 1 | 64,660 |
| `horizon-release-sign` | 10 | 2 | 122,391 |
| `horizon-telemetry` | 10 | 2 | 77,354 |
| `horizon-mod-point-shape` | 9 | 4 | 55,699 |
| `horizon-narrator` | 9 | 3 | 52,563 |
| `starling-account` | 9 | 2 | 122,614 |
| `horizon-game` | 8 | 2 | 23,654 |
| `horizon-mod-host` | 8 | 2 | 33,007 |
| `horizon-dualsense` | 7 | 2 | 57,399 |
| `starling-catalog` | 6 | 3 | 51,897 |
| `horizon-chat-filter` | 5 | 2 | 41,332 |
| `horizon-mod-api-macros` | 5 | 1 | 63,737 |
| `horizon-mod-source` | 5 | 1 | 45,659 |
| `horizon-perf-share` | 5 | 2 | 31,658 |
| `horizon-server-launch` | 5 | 1 | 78,566 |
| `horizon-anticheat` | 4 | 1 | 29,226 |
| `horizon-bench` | 4 | 1 | 39,479 |
| `horizon-engine-slots` | 4 | 1 | 10,133 |
| `horizon-mod-render` | 4 | 1 | 19,844 |
| `horizon-official` | 4 | 1 | 3,651 |
| `horizon-game-discovery` | 3 | 1 | 18,643 |
| `horizon-guest-stack` | 3 | 1 | 11,773 |
| `horizon-hdr` | 3 | 1 | 16,075 |
| `horizon-mod-dimension-game` | 3 | 2 | 9,750 |
| `horizon-system` | 3 | 1 | 59,828 |
| `horizon-addresses` | 2 | 1 | 4,777 |
| `horizon-bots` | 2 | 1 | 77,297 |
| `horizon-client-lib` | 2 | 0 | 12,469 |
| `horizon-discord` | 2 | 1 | 28,455 |
| `horizon-heartbeat` | 2 | 1 | 3,716 |
| `horizon-hot-paths-game` | 2 | 1 | 2,659 |
| `horizon-internals` | 2 | 1 | 406 |
| `horizon-java-properties` | 2 | 1 | 16,832 |
| `horizon-mcp` | 2 | 1 | 19,349 |
| `horizon-mod-deps` | 2 | 1 | 3,014 |
| `horizon-mod-point-emit` | 2 | 1 | 10,224 |
| `horizon-official-servers` | 2 | 1 | 13,248 |
| `horizon-platform` | 2 | 1 | 6,700 |
| `horizon-android` | 1 | 0 | 1,969 |

Complete directory-name list:

`cargo-horizon-mod`, `horizon-addresses`, `horizon-android`, `horizon-anticheat`, `horizon-assets`, `horizon-bench`, `horizon-bots`, `horizon-chat-filter`, `horizon-client`, `horizon-client-core`, `horizon-client-input`, `horizon-client-lib`, `horizon-client-render`, `horizon-command`, `horizon-core`, `horizon-cosmetics`, `horizon-discord`, `horizon-dualsense`, `horizon-engine-slots`, `horizon-friends`, `horizon-game`, `horizon-game-discovery`, `horizon-guest-stack`, `horizon-hdr`, `horizon-heartbeat`, `horizon-hooks`, `horizon-hot-paths-game`, `horizon-internals`, `horizon-items`, `horizon-java-properties`, `horizon-mcp`, `horizon-mod-api`, `horizon-mod-api-gen`, `horizon-mod-api-macros`, `horizon-mod-deps`, `horizon-mod-dimension-game`, `horizon-mod-host`, `horizon-mod-package`, `horizon-mod-point-emit`, `horizon-mod-point-shape`, `horizon-mod-points`, `horizon-mod-registry`, `horizon-mod-render`, `horizon-mod-runtime`, `horizon-mod-source`, `horizon-mod-surface`, `horizon-mod-vocab`, `horizon-mod-wasm`, `horizon-narrator`, `horizon-official`, `horizon-official-servers`, `horizon-optifine`, `horizon-perf`, `horizon-perf-format`, `horizon-perf-share`, `horizon-platform`, `horizon-polytone`, `horizon-port-pack`, `horizon-prepare`, `horizon-protocol`, `horizon-relay`, `horizon-release-sign`, `horizon-server`, `horizon-server-files`, `horizon-server-launch`, `horizon-shader-api`, `horizon-shaders`, `horizon-system`, `horizon-telemetry`, `horizon-telemetry-server`, `horizon-theme`, `horizon-threads`, `horizon-world`, `starling-account`, `starling-catalog`

## Other important source groups

- `launcher/`: 416 files and 59 directories; immediate subdirectories are `assets/`, `docs/`, `lang/`, `src/`, and `tests/`. This is a large distinct area and must be mapped separately rather than assumed to be a thin wrapper.
- `mods/`: 416 files and 29 directories; includes the `horizon/` subtree. The tree contains 412 Java files under this top-level area.
- `packaging/`: 186 files and 59 directories; immediate areas include Android, Linux, macOS, Windows, server, shaderpacks, touch and other packaging/resource groups.
- `tools/`: 1,817 files and 155 directories; includes CI, fixtures, layering, port-map, sync, Starling-related and many parity/evidence tools. Most files use the `.py` suffix, but this alone does not establish test coverage or reliability.
- `tests/`: 293 files and 5 directories, mostly Python test/support files. The names of tests are leads for later inspection, not proof that tests pass or cover an end-to-end playable client.
- `third_party/`: 529 files and 100 directories. Every candidate dependency needs provenance, version, license and boundary review before reuse.
- `docs/`: 479 files and 48 directories. Documentation claims should be cross-checked against source and executed evidence.
- `benchmarks/`: 71 files and 14 directories. Recorded benchmark artifacts do not establish performance on the Galaxy A22 4G.
- `native-mods/`: 9 files and 4 directories. Must be examined as a separate native integration/mod boundary.
- `xtask/`: 5 files and 3 directories. Build/repository task automation requires separate mapping.

## Provisional investigation domains (names only; not verified architecture)

The crate names suggest several useful discovery workstreams: client/core/render/input; game/world/protocol/server; asset/item/theme/shader/resource handling; Android/platform/runtime/launcher/packaging; accounts, discovery, friends, relay and telemetry; mod API, mod host/runtime/package/registry/vocabulary/WASM; and performance, diagnostics, tools and parity validation.

These are **navigation labels only**. They are not approved architecture pillars. They do not establish ownership, dependency direction, runtime linkage, Android reachability, or compatibility with 1.20.1. Those conclusions require manifests, imports, call sites, public interfaces, target-specific configuration and runtime traces.

## Priority inventory questions

1. Where is the actual Android application entry point, and which build target produces each APK ABI?
2. Which Rust crates are compiled into the Android app, which are desktop-only, and which are tooling/test-only?
3. Where do Java/Kotlin, Rust, C/C++, JNI/FFI and Android lifecycle boundaries occur?
4. What path connects cold app start, account/session handling, Java/runtime preparation, game process startup, rendering, input, save/load and shutdown?
5. Does the Android path embed or launch the Java runtime, and how are the target Minecraft assets and libraries resolved? Do not assume from README claims.
6. Which rendering backend and graphics APIs are actually used on Android, and what are their device/API constraints?
7. Which source components are version-bound to Minecraft 26.3, and what must change for 1.20.1?
8. What is the license/provenance status of each dependency, generated source, asset, fixture and packaged resource?

## Readiness state

- Structural inventory: **COMPLETE for the pinned tree response**.
- Source contents read/reviewed under RustChunk's new Ledger: **0 files**.
- Runtime execution performed in this stage: **none**.
- Android build/APK/device launch/gameplay validated in this stage: **none**.
- Architecture dependency graph: **not yet established**.
- Architecture pillars: **not yet proposed or approved**.

Next discovery work must follow `ARCHITECTURE_DISCOVERY.md`, use the exact pinned source identity, and remain within the user's active source-review authorization.
