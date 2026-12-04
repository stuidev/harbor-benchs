# Preflight checks

Use the template below to record verified readiness in the execution's `inprogress.md`. Run checks from the repository root using the Harbor environment, not merely the Python environment running Bench. These checks do not install or change anything.

For each row, record `Ready`, `Blocked`, or `N/A`, with brief evidence. Use `N/A` only when the component does not apply. Never record credential values.

| Component | Verification | Status and evidence |
|---|---|---|
| Docker | Installed, daemon running, accessible to the current user. | |
| Resources | Available CPU and RAM cover planned concurrency and overlapping verifiers. | |
| Disk | Enough free space for images and environments; recheck before each batch. | |
| Python and Harbor | Compatible Python; repository `.venv/` has Harbor **0.27.0** and a working CLI. | |
| Agent or adapter | Requested version, installation requirements, and configuration available. | |
| Skiller wheel (only when benchmarking the Skiller harness) | PyPI wheel present in `dist/`; exact version and path selected. Set `SKILLER_WHEEL` when using `scripts/run-deepseek.sh`. | |
| Hard12 | `datasets/hard12/` contains all 12 tasks from `ibragim-badertdinov/hard12@v1.0.3`, including instructions, environments, and verifiers. | |
| Provider | Model resolves to the intended provider; credential available for forwarding into the agent container. | |
| Alarms | Check your identity otherwise ask to the user your run_id, verified as described in [Schedule an alarm]. | |

Launch only after all applicable checks pass. The Skiller wheel check applies only when benchmarking the Skiller harness; the Hard12 check applies when running Hard12. Credential availability alone does not confirm authentication; use a separate warm-up if uncertain.
