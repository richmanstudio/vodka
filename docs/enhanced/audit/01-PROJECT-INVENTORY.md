# D01.01 — Project inventory

Status: complete path and lockfile inventory and retained history metadata verified; D01.01 remains IN_PROGRESS. Actual physical/logical LOC, feature-aware reachability, all third-party licenses and historical patch-level review remain open.
Baseline: `6a4f304a73eb96a7ba3504a956ec93f4d6527614` (upstream v0.7.7); tree `24811f3a46392e116c27bb63344d4b9301627035`. Source tree retrieved recursively, not truncated. Counts refer to tracked blobs, not unique blob IDs, logical source lines or installed artifacts.

## Census

- 1,496 tree entries; 1,308 tracked file entries; 495 Rust files; 86,412,038 bytes of tracked blobs (uncompressed sum).
- 13 workspace library crates, one CLI app and separate Tauri workspace.
- No gitlink/submodule entries in this tree.
- Extensions include 174 .h, 159 .c, 115 .hlsl, 64 .ts, 64 .views, 36 .mjs, 15 .py and 12 .ps1 files. Extension is not a semantic source classifier.
- Vendor source trees: third-party/libdeflate-1.27 and third-party/opus-1.5.2.
- Cargo lock contains 104 package records; launcher Cargo lock contains 497 (including workspace/root packages and multiple versions; not a vulnerability count). Frontend uses pnpm lock v9; evidence tooling has requirements.lock.

| Path group | Files | Rust files | Tracked bytes |
|---|---:|---:|---:|
| .agents | 21 | 0 | 33072 |
| .cargo | 1 | 0 | 260 |
| .github | 17 | 0 | 829441 |
| .gitignore | 1 | 0 | 705 |
| .larp-root | 1 | 0 | 228 |
| AGENTS.md | 1 | 0 | 3835 |
| apps | 28 | 27 | 1034802 |
| Cargo.lock | 1 | 0 | 22895 |
| Cargo.toml | 1 | 0 | 3200 |
| CHANGELOG.md | 1 | 0 | 158852 |
| CLAUDE.md | 1 | 0 | 11 |
| CONTRIBUTING.md | 1 | 0 | 3392 |
| crates/larp-core | 7 | 6 | 55165 |
| crates/larp-deflate | 3 | 2 | 7710 |
| crates/larp-formats | 13 | 10 | 495480 |
| crates/larp-game | 13 | 11 | 498767 |
| crates/larp-gpu | 186 | 178 | 9818291 |
| crates/larp-hle | 72 | 71 | 2217158 |
| crates/larp-loader | 21 | 20 | 326495 |
| crates/larp-opus | 3 | 2 | 21072 |
| crates/larp-pe | 5 | 4 | 20549 |
| crates/larp-pipeline | 3 | 2 | 13528 |
| crates/larp-shader | 89 | 82 | 17750603 |
| crates/larp-tracy | 2 | 1 | 17493 |
| crates/larp-ultrawide | 9 | 6 | 150551 |
| docs | 11 | 0 | 64548 |
| evals | 5 | 0 | 18946 |
| launcher | 188 | 73 | 4022069 |
| LICENSE | 1 | 0 | 35149 |
| linux | 12 | 0 | 76357 |
| README.md | 1 | 0 | 35180 |
| rust-toolchain.toml | 1 | 0 | 123 |
| rustfmt.toml | 1 | 0 | 48 |
| scripts | 40 | 0 | 462797 |
| shaders | 210 | 0 | 44904369 |
| third-party | 337 | 0 | 3308897 |

## All library crates (manifest descriptions and direct dependency observations)

| Crate | Responsibility | Main internal relationships from manifest |
|---|---|---|
| larp-core | Shared paths, configuration, policy and logging | foundational |
| larp-deflate | Vendored libdeflate whole-buffer decoding | C build.rs, storage consumer |
| larp-formats | Texture layouts, compressed textures and audio formats | fast-bcpack |
| larp-game | Title-specific settings and containers | core, formats; loader on Windows |
| larp-gpu | D3D12.X to host D3D12 and GPU memory | formats, pipeline, shader, Tracy |
| larp-hle | Xbox system API surface | core, GPU, loader, PE, formats, game, deflate, opus, Tracy |
| larp-loader | Native x86-64 image loader and lifecycle | core, PE, Tracy |
| larp-opus | Vendored reference Opus decoder | C build.rs, HLE consumer |
| larp-pe | Read-only PE32+ and COFF parsing | foundational |
| larp-pipeline | Content-addressed offline conversion cache | core, Tracy |
| larp-shader | Shader container parsing and host translation | Tracy, zlib-rs; host features |
| larp-tracy | Feature-gated instrumentation | optional host dependencies |
| larp-ultrawide | Resolution support | CLI consumer |
 
Every crate's Cargo.toml was fetched at baseline. [Workspace](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/Cargo.toml), [CLI](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/apps/larp/Cargo.toml), [launcher Rust manifest](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/launcher/src-tauri/Cargo.toml), [launcher JS manifest](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/launcher/package.json).

## Artifact boundaries

The five translation/*.digests are large tracked reference outputs (about 2.8 MB each); treat as reference data, not handwritten Rust. Large HLSL replacement files must be audited for provenance and behavior rather than counted as equivalent to handwritten source. Third-party C trees are separate vendor scope. Cargo locks are generated, not manually edited. No file is declared dead solely from size or extension. The release tree contains no path named pgo/profdata/profraw (case-insensitive); this does not exclude external training artifacts.

## Reproduction and follow-up

From the exact baseline checkout use git ls-tree -r -l HEAD for paths and bytes. For logical/physical LOC obtain the same checkout and run a pinned source counter with generated, third-party and shader categories separated; publish tool version and exclusions. Compare upstream history, check reachability across feature gates and inspect source before declaring unused code. Neither actual LOC nor reachability has been measured here. No proprietary inputs or user paths were inspected.

## Increment 2 — independently re-read machine inventory

| Evidence | Observed result | Remaining limitation |
|---|---|---|
| [files.csv](inventory/files.csv) and [summary.json](inventory/summary.json) | 1,308 distinct paths, 1,304 distinct blob IDs; 86,412,038 bytes; category counts sum to 1,308 | Primary path-based categories, not semantic reachability |
| [dependencies.json](inventory/dependencies.json) | Runtime 104 nodes/215 edges, launcher 497/1,622, pnpm 79 snapshots/84 edges; zero unresolved parsed references; eight pinned Python packages | Target features, external runtime packages, Python edges and individual licenses not established |
| [history.json](inventory/history.json) | 354 reachable metadata records, one root, no missing parents; complete API pagination | Not pre-import ancestry or review of all historical diffs |
| [provenance.md](inventory/provenance.md) | Source credits and six principal license texts examined; additional upstream and runtime terms pending | Not a release license clearance |
| [count_inventory.py](inventory/count_inventory.py) | Local synthetic Git test passed: text, empty file, binary, nonblank counts and mismatched inventory rejection; committed Git blob 175460680ef950192f211937e21d7e5dea3ec8cc equals the tested local blob | Not executed on VODKA baseline; no measured project LOC |

## Exact line count reproduction

From the audit branch checkout, run Python 3 and Git (no execution of VODKA runtime or build scripts required):

```powershell
python docs/enhanced/audit/inventory/count_inventory.py --inventory docs/enhanced/audit/inventory/files.csv --output ../vodka-d01-loc.json
````

The script defaults to the immutable baseline commit, validates all paths, modes, sizes and object IDs, reads the committed blobs, separates UTF-8 text from binary/non-UTF-8 and reports physical and nonblank lines by language, category and group. Nonblank lines include comments; do not call this logical SLOC. For logical SLOC run a version-pinned language-aware counter against the same immutable snapshot and document exclusions. The tool refuses overwrite of an existing output file.

## Current blocker and strict gate

The local environment could not resolve github.com for git ls-remote; the connected GitHub tool provides metadata and text but not a full archive or local checkout. Exact LOC and full semantic analysis are not yet proven. Provide a pinned source archive or Git bundle for local analysis, or execute the counter in a checkout and retain the output. Do not start D01.02 until D01.01 acceptance gaps are resolved. No runtime source, defaults or main-branch changes.
