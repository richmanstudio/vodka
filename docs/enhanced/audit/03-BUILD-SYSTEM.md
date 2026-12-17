# D01.03 — Build and compilation audit

Status: static review of principal manifests, release script and CI entrypoints; actual build/reproduction pending.
Baseline: `6a4f304a73eb96a7ba3504a956ec93f4d6527614`.

## Verified configuration

| Area | Source evidence | Implication |
|---|---|---|
| Rust | [rust-toolchain.toml:1–5](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/rust-toolchain.toml#L1-L5) pins 1.98.1, x86_64-pc-windows-msvc, rustfmt and clippy. Workspace declares rust-version 1.88. | Use pinned compiler; MSRV declaration does not prove dependencies compile with 1.88. |
| Runtime | [apps/larp/Cargo.toml:1–12,33–53](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/apps/larp/Cargo.toml#L1-L53): package 0.7.7, binary vodka, feature-gated replay/diagnostics/Tracy/Aftermath/PGO flush. | Package workspace default 0.1.0 is not the executable release version. |
| Release | [Cargo.toml](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/Cargo.toml), [build-release.ps1:276–285](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/scripts/build-release.ps1#L276-L285): x86-64-v3, fat LTO, codegen-units=1, locked. | Generic ISA baseline, not Zen 3-specific tuning. Keep cross-machine compatibility. |
| Launcher | [launcher/package.json](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/launcher/package.json), [launcher Rust manifest](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/launcher/src-tauri/Cargo.toml), [build-release.ps1:272–293](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/scripts/build-release.ps1#L272-L293): separate workspace, frozen pnpm install, TypeScript/Vite, locked Cargo, distinct output directory. | Frontend build and runtime/launcher identity must match. |
| Packaging | [build-release.ps1:228–249,296–300](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/scripts/build-release.ps1#L228-L300): skip-build checks staged ID, DXC preflight, shared build ID assertions, shader output under checkout. | Isolate entire checkout, not just CARGO_TARGET_DIR; verify package ID and hashes. |
| Windows CI | [check.yml:3–39](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/.github/workflows/check.yml#L3-L39): Windows 2025 runner, read-only contents, checkout without persisted credentials, Node 24, pnpm 11.21.0, packaging tests and check.ps1. | Static workflow reading does not establish a passing check. Markdown-only PRs are excluded from this workflow. |
| Linux CI | [linux.yml:34–92](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/.github/workflows/linux.yml#L34-L92): shell tests, portable archive tests, selected Rust crates, native launcher compile and smoke test. | Not equivalent to Windows GPU validation. |
| Runtime tests | [check.ps1:43–71](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/scripts/check.ps1#L43-L71): explicit library/CLI tests and shader cache compatibility tests; strict staged-tree checks if present. | Record skips, actual test counts and evidence. |
| Tracy | [.cargo/config.toml:1–5](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/.cargo/config.toml#L1-L5) sets TRACY_NO_CALLSTACK; [CLI features](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/apps/larp/Cargo.toml#L33-L53) gates instrumentation. | Diagnostic/tracy measurements are not retail-release performance evidence. |

## AUD-BUILD-001 — PGO equivalence not established (measurement risk)

Confirmed observation: [CHANGELOG.md: CPU and verification sections](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/CHANGELOG.md) explicitly describes the official RTX 3070 benchmark as PGO. The standard runtime build invocation in build-release.ps1:276–285 sets RUSTFLAGS to -C target-cpu=x86-64-v3, clears CARGO_ENCODED_RUSTFLAGS, and has no explicit profile-use flag. Its public parameter block (35–45) contains no PGO option. The baseline tree contains no path with pgo/profdata/profraw in its name. The app does have a training-only feature and a periodic counter flush ([run.rs:10–36](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/apps/larp/src/run.rs#L10-L36)).

Interpretation: the inspected default invocation is not evidence that the official PGO training/use process was reproduced. The release may use a separate external workflow or staged binary. No runtime regression or FPS penalty has been established. Do not compare an unprofiled local build against a profiled upstream binary and attribute the difference to our source changes.

D02: obtain provenance of the published binary and training profile; use matching build flags, compiler, profile training workload and same packaging path for A/B; if PGO recipe is unavailable use two independently built non-PGO controls and explicitly label the official binary separately. Never silently insert CPU-native flags into the reference build.

## AUD-BUILD-002 — checkout-local replacement output (measurement/build isolation risk)

Confirmed observation: build-release.ps1:299–301 notes that replacement shader output is under the checkout regardless of CARGO_TARGET_DIR. Separate target directories alone may not isolate shader replacement output. Do not run competing A/B builds in the same checkout. Use independent worktrees and verify produced replacement hashes. This is a known documented build contract, not an alleged new upstream bug.

## Reproduction on an authorized Windows build host

From a clean checkout pinned to baseline: record git status, git rev-parse HEAD, rustc -Vv, cargo -V, node -v, pnpm -v, MSVC and DXC version; inspect any local overrides privately. Run the existing check.ps1 and packaging tests, then build-release.ps1 from an isolated checkout with dedicated output. Record stdout/stderr, exit codes, test counts, build ID, tool versions, package SHA-256 and shader replacement hashes. Follow AGENTS.md and release-check instructions before using a package. Keep builds and runtime tests separate. Do not install or launch unknown binaries, or modify a running installation.

## Open

PGO provenance, Cargo dependency advisories, vendored C compiler flags, MSRV and actual clean/repeat build remain unverified. Build IDs incorporate time by default ([script 244–245](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/scripts/build-release.ps1#L244-L245)); do not claim byte-identical reproducibility without controlling inputs and measuring. No build, clippy, rustfmt, test or CI execution was performed by this audit.
