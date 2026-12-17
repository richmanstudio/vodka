# D01 — Master audit ledger (increment 2)

Baseline: `6a4f304a73eb96a7ba3504a956ec93f4d6527614`. Upstream v0.7.7. No runtime source, defaults, cache or protection changes. Main remains outside this audit branch.

## Status definitions

- IN_PROGRESS: some source evidence exists but acceptance gaps remain.
- PENDING: no dedicated audit yet.
- CLOSED: all agreed acceptance evidence recorded, or explicit owner-approved reduction of scope. No stages claim CLOSED in this first increment.

| Stage | Scope | Status | Evidence / next gate |
|---|---|---|---|
| D01.01 | Project inventory | IN_PROGRESS | [Inventory](01-PROJECT-INVENTORY.md); full path inventory, lock graph and retained history metadata verified; LOC, reachability and dependency licenses pending |
| D01.02 | Architecture | IN_PROGRESS | [Architecture](02-ARCHITECTURE.md); full call graph, frontend and lifecycle paths pending |
| D01.03 | Build system | IN_PROGRESS | [Build](03-BUILD-SYSTEM.md); actual builds, PGO provenance and advisories pending |
| D01.04 | Runtime | PENDING | Dedicated evidence report required |
| D01.05 | Loader/HLE | PENDING | Dedicated evidence report required |
| D01.06 | CPU | PENDING | Dedicated evidence report required |
| D01.07 | Threading | PENDING | Dedicated evidence report required |
| D01.08 | GPU | PENDING | Dedicated evidence report required |
| D01.09 | VRAM | PENDING | Dedicated evidence report required |
| D01.10 | RAM | PENDING | Dedicated evidence report required |
| D01.11 | Shaders/PSO | PENDING | Dedicated evidence report required |
| D01.12 | World streaming | PENDING | Dedicated evidence report required |
| D01.13 | Frame pacing | PENDING | Dedicated evidence report required |
| D01.14 | Ray tracing | PENDING | Dedicated evidence report required |
| D01.15 | Visual parity | PENDING | Dedicated evidence report required |
| D01.16 | Upscaling | PENDING | Dedicated evidence report required |
| D01.17 | Audio | PENDING | Dedicated evidence report required |
| D01.18 | Input | PENDING | Dedicated evidence report required |
| D01.19 | Startup | PENDING | Dedicated evidence report required |
| D01.20 | Launcher | PENDING | Dedicated evidence report required |
| D01.21 | Security | PENDING | Dedicated evidence report required |
| D01.22 | Code quality | PENDING | Dedicated evidence report required |
| D01.23 | Testing | PENDING | Dedicated evidence report required |
| D01.24 | Profiling | PENDING | Dedicated evidence report required |
| D01.25 | Final audit | PENDING | Dedicated evidence report required |

## Evidence

- Complete recursive baseline tree; all 13 crate manifests; root and launcher locks; selected runtime and launcher entrypoints; release and verification scripts; development documentation and project investigation/upstream skills.
- Three recorded observations/measurement risks in [25-FINDINGS.json](25-FINDINGS.json), each with source anchors, falsifier and acceptance criteria. No confirmed P0–P3 defect or quantified FPS gain from these observations.
- Strict gate: D01.01 only is active. D01.02 and D01.03 retain prior partial evidence but are paused. Do not progress to any subsequent substage until D01.01 is closed. See the [inventory verification and blockers](01-PROJECT-INVENTORY.md).

## Gates

Keep source facts separate from hypotheses. Use the existing upstream benchmark and visual checks. On a dedicated Windows host perform locked builds and synthetic checks; record negative cases, repeatability, exact binaries, driver and effective settings. Real timing and image parity require controlled hardware tests. Independent focused review remains pending. Do not publish raw logs, caches, personal data or proprietary title files. Follow GPL and upstream attribution.

No Windows build/test, dependency advisory scan, CI execution, gameplay, or hardware profiling performed in this increment. A source tree census does not mean every file has been read. No release or merge requested or performed.

## Increment 2 verification

Re-read 1,308 CSV records and reconciled bytes and category totals. Parsed 354 history records with parent closure; checked Rust and npm dependency graph counts and zero unresolved references. Added provenance notes and tested a line-count tool on a synthetic repository. Direct clone failed due to DNS; actual baseline LOC not measured. No stage is CLOSED. Prior partial D01.02–03 work remains preserved without new work on those stages.
