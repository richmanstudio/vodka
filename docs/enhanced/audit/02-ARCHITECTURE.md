# D01.02 — Architecture and cross-layer contracts

Status: initial entrypoint and module contract review complete; detailed call graph, synchronization and runtime trace pending.
Baseline: `6a4f304a73eb96a7ba3504a956ec93f4d6527614`. Evidence below is source observation, not a measured runtime trace.

## Execution phases

| Phase | Observed responsibility and evidence | Open verification |
|---|---|---|
| Launcher operation | [process/runner.rs:107–148](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/launcher/src-tauri/src/process/runner.rs#L107-L148) reserves one operation, validates config, locks installation, detects hardware, plans child, persists Play changes, initializes log, spawns worker. | Trace worker to actual spawn and cancellation; verify errors release reservation. |
| Child plan | [process/plan.rs:5–29,42–92](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/launcher/src-tauri/src/process/plan.rs#L5-L92) maps action to CLI, selects preparation arguments and vendor-specific in-memory adjustments. | Trace process/environment and platform builders for every settings input, including removals and inherited values. |
| CLI | [main.rs:275–306](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/apps/larp/src/main.rs#L275-L306) tunes allocator, initializes logging and emits version/build; [343–389](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/apps/larp/src/main.rs#L343-L389) shows translation, manifest, prepare and Run as separate commands. | Time each preparation phase and check effective options. |
| Runtime start | [run.rs:25–124](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/apps/larp/src/run.rs#L25-L124) waits for prior lifecycle, prepares image, checks title identity, selects shader and storage caches, loads image and title DLLs, mounts data and temporary files, chooses console. | Separate cold/warm timing, supported images, failures and cleanup. |
| Host/HLE | [larp-loader/lib.rs:1–23](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/crates/larp-loader/src/lib.rs#L1-L23) documents native x86-64 execution and platform API resolution. [larp-hle/runtime.rs:11–80](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/crates/larp-hle/src/runtime.rs#L11-L80) exposes process-wide image and DLL state. | Follow resolution and lifetime invariants; no changes to protection or access policy. |
| Settings and device | [run.rs:272–328](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/apps/larp/src/run.rs#L272-L328) initializes controls, placement, settings, crash reporting and requires gameplay device before entry. | Trace configuration to consumers and fallback, device error propagation. |
| Main thread and teardown | [run.rs:348–369](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/apps/larp/src/run.rs#L348-L369) installs late DLL loader, starts title main thread, joins and drains saves on direct return. | Check alternate exits, cancellation and save durability with synthetic tests. |
| Graphics execution | [larp-gpu/lib.rs:1–16](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/crates/larp-gpu/src/lib.rs#L1-L16) documents D3D12.X command arrival through methods and host D3D12 objects. | Follow real command producer, record, submit, fence, retire and present; capture CPU/GPU queue gaps. |
| Translation | [larp-shader/lib.rs:1–19](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/crates/larp-shader/src/lib.rs#L1-L19) identifies container/GFX10 translation and IR/emit; [larp-pipeline/lib.rs:1–24](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/crates/larp-pipeline/src/lib.rs#L1-L24) defines deterministic conversion cache. | Follow live/offline keys, adapter-specific behavior and driver PSO reuse. |

## Cross-layer contracts to preserve

- Settings: launcher profile -> config validation -> launch plan/environment/CLI -> core configuration -> HLE/game settings -> GPU/audio/input consumers -> F10 persistence. Verify live vs restart semantics separately, rather than assuming UI values are effective.
- Resources: title resource requests -> HLE/GPU -> host allocation and residency -> queue use -> fence retirement. Do not remove waits, barriers or lifetime checks based on counts alone.
- Storage: filesystem/DirectStorage -> decode and read queues -> upload/mips -> residency -> visible scene. Diagnose scheduling vs I/O vs memory pressure independently.
- Caches: CPU shader translation, driver PSO blobs and startup manifest have separate invalidation identities; see [shader cache guide](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/docs/development/shader-cache.md#L1-L11).
- Lifecycle: one reserved launcher operation, previous title exit, device readiness, execution, save drain and shutdown. Tests must cover negative paths and data integrity.
- Observability: build ID, child-specific logs, diagnostics/Tracy and capture-free scored timing; no personal paths or raw reports in Git.

## Existing safeguards

The launcher operation guard releases reservation on drop ([runner.rs:34–68](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/launcher/src-tauri/src/process/runner.rs#L34-L68)); device readiness is explicit before title main; config defines distinct cache and persistent data roots ([core/config.rs:12–22](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/crates/larp-core/src/config.rs#L12-L22)). These are observed design protections, not proof all error paths satisfy them.

## Finding candidate AUD-ARCH-001

The playtest-plan preview deliberately forces Full preparation for the Shaders action ([plan.rs:94–112](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/launcher/src-tauri/src/process/plan.rs#L94-L112)) whereas normal preparation arguments follow configured mode ([plan.rs:5–24](https://github.com/richmanstudio/vodka/blob/6a4f304a73eb96a7ba3504a956ec93f4d6527614/launcher/src-tauri/src/process/plan.rs#L5-L24)). This is a confirmed intentional code difference, not a defect. Comparing preview-based warm runs to normal Balanced/Fast runs without labeling effective mode can invalidate startup/preparation measurements. D02 must record actual action, effective preparation mode, build and cache state. Verify consumer use before proposing changes.

## Acceptance gaps

Frontend event-to-command trace, complete runtime call graph, F10 round-trip, queue synchronization and shutdown branches have not been exhaustively audited. No builds, hardware traces or gameplay tests ran. Extend these findings in D01.04–D01.20; keep this map updated as evidence arrives.
