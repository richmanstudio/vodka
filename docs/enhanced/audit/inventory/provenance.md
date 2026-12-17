# D01.01 — Provenance, licensing and source classification

Baseline: `6a4f304a73eb96a7ba3504a956ec93f4d6527614`. This is evidence for inventory, not a legal clearance or a reachability proof.

## Origin

GitHub repository metadata reports fork=true, parent and source skuza-oss/vodka. The parent annotated v0.7.7 tag resolves to the baseline commit. [README:277–303](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/README.md#L277-L303) credits VIctory as the original compatibility layer, CNF/larp as direct source base, and upstream larp, Darner, vodka-rdna and other contributors. The retained root commit ce75e9b696e159f76ac6d45427e4dc7a2c90056f has subject "base: upstream cnf src_3 (67a25de)"; this is evidence of a source import, not a reconstruction of pre-import history. [History](history.json) contains 354 reachable commit metadata records, one root, 10 author identifiers, no missing parents. This does not imply a line-by-line audit of 354 patches. Preserve existing credits and exact upstream provenance for adopted changes.

## Third-party evidence

| Component | License evidence in baseline | Distribution obligation / limitation |
|---|---|---|
| VODKA | [LICENSE](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/LICENSE), [README](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/README.md#L277-L279), workspace Cargo.toml GPL-3.0-or-later | Preserve license/credits and provide corresponding source matching distributed binaries. |
| libdeflate 1.27 | [COPYING](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/third-party/libdeflate-1.27/COPYING) MIT | Preserve copyright and permission notice. |
| Opus 1.5.2 | [COPYING](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/third-party/opus-1.5.2/COPYING) BSD-3-Clause-style text and separate patent references | Retain notices and disclaimer; review patent grants and binary notice inclusion. |
| D3D12 Memory Allocator | [LICENSE](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/crates/larp-gpu/d3d12ma/LICENSE.txt), [NOTICES](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/crates/larp-gpu/d3d12ma/NOTICES.txt) MIT | Preserve upstream AMD and additional third-party notices. |
| tstack workflow adaptations | [TSTACK-LICENSE.txt](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/.agents/skills/TSTACK-LICENSE.txt) MIT; source commit identified | Keep attribution and license. |
| Archivo fonts | [OFL.txt](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/launcher/src/fonts/OFL.txt) OFL-1.1 | Maintain font license and reserved-name restrictions where applicable. |
| VI-Ultrawide | [CREDITS.txt](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/crates/larp-ultrawide/CREDITS.txt) v0.1.9, upstream commit 2368fc4 | Credits verified; independently verify upstream license at pinned revision before distribution. |
| Downloaded native runtimes | [get-runtimes.ps1](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/scripts/get-runtimes.ps1) separate pinned hashes and component list; README documents downloader | Hashes are integrity evidence, not permission to redistribute. Check each supplier's terms and package inclusion separately. |
| Registry and Python dependencies | [dependencies.json](dependencies.json) lock inventory | Individual SPDX expressions, exceptions, licenses and transitive Python metadata not yet verified. Do not claim release clearance. |

## Source classification evidence

- All 1,308 baseline paths have exactly one primary path-based classification in [files.csv](files.csv). A primary category can hide secondary roles (e.g. vendor license notices sit under vendored, and the font license sits under launcher support); this is deliberate, not proof of semantic classification.
- [shaders/disabled/README.md](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/shaders/disabled/README.md) states that its four mesh replacements and one common include are not built or shipped since v0.4.9. Its directory has six entries including README. Preserve them as historical evidence; do not re-enable or delete merely because disabled.
- [retired_shaders.rs](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/crates/larp-gpu/src/retired_shaders.rs) contains 18 retired replacement names, including the disabled mesh names. This is a live compatibility guard for old installed files, NOT dead code.
- [shaders/replace/README.md](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/shaders/replace/README.md) distinguishes handwritten replacements and ones developed from translation. The whole replacement directory must not be labeled autogenerated without file-level provenance.
- [translation/manifest.txt](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/crates/larp-shader/translation/manifest.txt) and five .digests files are tracked reference artifacts. They are separate from compiled replacement output and proprietary user-derived caches.
- Cargo lockfiles identify generated dependency data. Do not count as handwritten source.
- Explicit diagnostics/replay/Tracy/PGO flush features and optional hardware paths are not dead just because plain release excludes them. Legacy migration paths can be necessary for users upgrading.

## Remaining acceptance gaps

Need an actual baseline checkout for physical and logical source counts, feature-aware reachability checks and per-file generated/experimental provenance. Need verified target-resolved package metadata, license expressions and native runtime distribution terms. Commit catalog covers retained history, not every patch or imported predecessor history. Do not treat this partial inventory as D01.01 closure.
