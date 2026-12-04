# Use this repository

## Repository layout

```text
adapter/             Harbor adapter for Skiller and model/provider resolution.
agents/
  alarm/             Delayed notifications to a supervisor run.
  bench/             Agent that launches and monitors requested benchmarks.
harness/             Skiller evaluation flow, instructions, profile, and providers.
docs/                Setup and execution guides.
scripts/             Evaluation launcher scripts.
tests/               Adapter and agent configuration tests.
.gitignore           Excludes local environments, credentials, and experiment data.

Local files and directories (not supplied by cloning):
.venv/               Python environment for Harbor.
datasets/hard12/      Downloaded Hard12 tasks for this setup.
dist/                Downloaded Skiller wheels.
jobs/                Harbor results and trial artifacts.
logs/                Launcher and supervision logs.
```

Use `datasets/hard12/` as the local task directory. It must contain the downloaded tasks, not just an empty directory. Keep downloaded data and experiment artifacts out of Git.

## Preflight checks

Check the execution machine from the repository root, with the Harbor environment activated. Mark each item only after verifying it; these checks do not install or change anything.

| Component | Ready when |
|---|---|
| Docker | ☐ Installed, daemon running, and accessible to the current user. |
| Resources | ☐ Available CPU and RAM cover the selected concurrency and overlapping verifiers. |
| Disk | ☐ Enough free space for task images and environments. Check before each batch. |
| Python | ☐ The Harbor environment uses a compatible Python version. |
| Harbor environment | ☐ `.venv/` contains Harbor **0.27.0** and its CLI works. |
| Adapter and configuration | ☐ Required files in `adapter/` and `harness/` exist, and `adapter.skiller_agent:SkillerAgent` is importable. |
| Skiller wheel | ☐ A wheel downloaded from PyPI exists in `dist/`; its version and exact path are selected. When using `scripts/run-deepseek.sh`, set `SKILLER_WHEEL` to that path. |
| Hard12 | ☐ `datasets/hard12/` contains the 12 tasks from **`ibragim-badertdinov/hard12@v1.0.3`**, with their instructions, environment definitions, and verifiers. |
| Benchmark provider | ☐ The selected model resolves to its provider, and the required credential is available for forwarding to the agent container. Never print its value. |

**Launch jobs only after all applicable checks pass.** Adapter, harness, and Skiller wheel checks apply when evaluating Skiller. Credential availability alone does not confirm successful provider authentication.
