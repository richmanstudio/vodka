# Enhanced: D01 baseline and acceptance plan

Status: initial architecture review; hardware baseline pending. No runtime changes.
Upstream: skuza-oss/vodka v0.7.7 (annotated tag 017c1d7170cee45af29a36bcb2b7063bc06158f0, commit 6a4f304a73eb96a7ba3504a956ec93f4d6527614). Fork main matched this commit at kickoff. Upstream tag is unsigned.

## Scope and safeguards

Target Windows 11, Ryzen 5 5500 (6C/12T), RTX 3060 12 GB, 16 GB system RAM. Target 1080p output, stable native/base 30 fps without frame generation and with visual parity to the chosen unchanged profile. Series X parity is a stretch goal, not a measured result. Do not ship proprietary title data, saves, caches, personal paths or dumps. Preserve upstream GPL-3.0-or-later licensing and attribution. Do not alter entitlement checks or copy protection.

## Initial source map

Reviewed AGENTS.md, CONTRIBUTING.md, Cargo.toml, CHANGELOG.md, docs/development/{architecture,performance,testing,agents}.md, benchmark skill, scripts/virage/budgets.v1.json and PR template. This is a documentation-level review, not a complete line-by-line runtime audit.

| Concern | Producer / consumer to inspect | Next discriminating test |
| --- | --- | --- |
| Startup | apps/larp/src, crates/larp-loader/src, launcher/src-tauri/src/process.rs (verify exact path) | time to first interactive frame, separate cold prep and warm restart |
| CPU scheduling | crates/larp-gpu/src, DirectStorage services in larp-hle | compare CPU busy, runnable/blocked time and queue gaps on fast-drive |
| GPU | larp-gpu/src/host.rs and draw.rs | matched GPU busy, queue waits and device removal telemetry |
| RAM/VRAM | larp-gpu resource residency, larp-hle storage | peak commit, working set, hard faults, DXGI budget/headroom, stalls |
| Shader cache | larp-shader, larp-pipeline, shaders/replace | warm shader_misses=0, compare preparation and startup manifests |
| Settings | larp-game/src/settings.rs, launcher and standalone CLI | profile round trip, effective settings parity, no global default changes |

Upstream 0.7.7 already includes PGO, absolute frame-cap deadlines, slab reuse, streaming improvements and profile-aware shader keys. Do not duplicate these changes or disable rendering to manufacture performance gains. Upstream RTX 3070 benchmark is context only, not a target-device baseline.

## D02 measurement protocol

Use the existing scripts/virage runner and comparison tools, pinned tracks and upstream budgets unchanged. Record source SHA, executable identity, driver, hardware, OS, power mode, display, exact effective settings and cache state. Diagnostic starting profile: Series S, 1920x1080 output, DLSS Quality, 30 cap, FG off; verify effective settings and use the same profile for both builds. A separate Series X reference is visual only until hardware permits matched timing. Do not change global defaults.

Routes: jason-house (46 s), vice-city-downtown-1 (60 s), fast-drive (172 s), rain-day-night (45 s), plus matched day/night city and separate visual captures per upstream guidance. Run at least three valid repeats each, alternate baseline/candidate order, one owner of hardware. Separate cold preparation, warm boot and steady-state captures. Do not capture screenshots or videos during scored timing runs. Use separate A/A/B visual captures, matched keyframes and motion clips. Keep evidence outside Git.

Record base frame intervals: p50/p95/p99/p99.9, mean FPS, slowest-1%-mean-derived low FPS, maximum, >=50 ms and >=100 ms hitches per minute, shader misses, RAM/VRAM telemetry. Do not mix displayed and base frames. Report all repeats and excluded windows with reasons.

## Proposed local goals (not measured)

- 30 fps target: 33.33 ms nominal base interval; aim for p99 <= 36.7 ms and p99.9 <= 50 ms, no >=100 ms hitches in scored windows, <=1 >=50 ms hitch/minute. Report exact metrics even if targets fail.
- No shader misses during warm scored runs; retain normal caches and document invalidation.
- No unexplained visual regressions, missing geometry, lighting, reflections, HUD or textures; verify motion separately.
- No new crashes or device removal; record memory pressure and compare with control.
- Preserve upstream regression gates; local goals do not replace them. If target is missed, classify bottleneck and change one variable at a time.

## Roadmap and status

D01 initial map and release pin: documented; detailed code audit remains open.
D02 hardware baseline and repeatable comparison: pending.
D03 CPU; D04 GPU; D05 memory; D06 shaders; D07 streaming; D08 frame pacing; D09 visual parity; D10 startup; D11 launcher; D12 integrated validation and release: gated by baseline and evidence.

Use targeted checks from docs/development/testing.md. For performance run the existing scripts/virage/compare-virage-runs.py with artifact-bound review. Changes remain opt-in until credible timing and visual evidence. No hardware runs or builds were performed during this initial review.
