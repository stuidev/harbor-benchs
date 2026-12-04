# Use an agent adapter with Harbor

Harbor can run built-in agents, such as OpenCode, or connect other agents through adapters. An adapter installs and configures the agent, delivers the task, and returns control to Harbor to evaluate the solution.

This repository includes an adapter for Skiller.

## Skiller adapter anatomy

| File | Purpose |
|---|---|
| `adapter/skiller_agent.py` | Integrates Skiller with Harbor. |
| `adapter/model_provider.py` | Resolves the selected model's provider. |
| `harness/sk-harbor/sk-harbor.yaml` | Defines the Skiller flow. |
| `harness/sk-harbor/system.md` | General agent instructions. |
| `harness/sk-harbor/profile.json` | Agent permissions and limits. |
| `harness/sk-harbor/providers.json` | Provider configuration and authentication variable. |

Harbor calls three operations:
- **`install()`**: installs the Skiller wheel in the sandbox.
- **`configure()`**: prepares the profile and starts the flow until it waits for input.
- **`run()`**: delivers the task, waits for the turn, and checks that Skiller is waiting for input again before evaluation starts.

Each trial has its own environment, history, and database. Profile permissions apply inside the sandbox; they do not grant access to the host or remove network restrictions.

Reference: [Harbor agent adapters](https://docs.harborframework.com/agents/custom-agents#installed-agent).

## Basic example: one task, one trial with Skiller

### Initial setup

- Docker installed and running.
- Harbor 0.27.0 installed.
- This repository available on the execution machine.
- Disk space available for images and the task environment.
- Model: DeepSeek V4.1 Flash 1017 (`deepseek-flash`).
- API key in `SKILLER_DEEPSEEK_API_KEY`, as declared in `harness/sk-harbor/providers.json`.

Run the following commands from the repository root, with the Harbor environment activated.

### Download Skiller

Download the published wheel from [PyPI](https://pypi.org/project/skiller/), without its dependencies:

```bash
python -m pip download --pre --only-binary=:all: --no-deps --dest dist skiller
```

Record the downloaded wheel's filename and version. The adapter will install it with its dependencies inside each sandbox.

### Download tasks

```bash
harbor download ibragim-badertdinov/hard12@v1.0.3
```

### Run with the Skiller adapter

Run Termenv once (around 8 minutes based on previous measurements). Replace `VERSION` with the downloaded wheel's version.

```bash
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"

harbor run \
  -d ibragim-badertdinov/hard12@v1.0.3 \
  -i datacurve/termenv-preserve-ansi-resets \
  -a adapter.skiller_agent:SkillerAgent \
  -m deepseek-flash \
  --ak wheel=dist/skiller-VERSION-py3-none-any.whl \
  --ak profile=harness/sk-harbor/profile.json \
  --ak providers=harness/sk-harbor/providers.json \
  --ae 'SKILLER_DEEPSEEK_API_KEY=${SKILLER_DEEPSEEK_API_KEY}' \
  --allow-agent-host api.deepseek.com \
  --agent-timeout-multiplier 0.25 \
  --cpus limit --memory limit \
  -k 1 -n 1 \
  --job-name termenv-skiller-deepseek-01
```

The adapter resolves the provider for the model selected with `-m` and prepares the trial's profile without modifying the original.

The 0.25 multiplier sets Termenv's solution time limit to 22 min 30 s; evaluation retains its 30-minute limit. See the limit definitions in the [Guide to running Hard12 with Harbor].

### View in the web viewer (optional)

Open the viewer in another terminal:

```bash
harbor view jobs --host 127.0.0.1 --port 8090
```

Open http://localhost:8090 and select `termenv-skiller-deepseek-01`.

### Results

- **Console:** Harbor summary upon completion.
- **Web viewer:** reward, errors, and trial files.
- **Files:** summary in `jobs/termenv-skiller-deepseek-01/result.json`; each trial has its own result and verifier logs.
- **Skiller logs:** startup, turn, and final status query outputs in the trial's `agent/` directory.

**Reward 1 = passed; reward 0 = not passed.** Exceptions are reported separately. The adapter collects persisted tokens using `skiller agent usage <run_id> --after <sequence_after> --until <sequence_until>` (Skiller 0.1.0b58). Boundaries come directly from `input receive --wait` via `wait_results`, so repeated `run()` calls query only their own turn. Responses are saved in `agent/usage-<after>-<until>.json` with corresponding stderr files. The pure helper `adapter/skiller_usage.py` maps prompt tokens to input (cache already included), cache-read tokens to cache, and output tokens to output. Missing counters remain unavailable; USD cost is not estimated.

Collection is best effort, limited to 30 seconds; failures are recorded in `agent/usage.error.txt` without masking task errors. If delivery fails or is cancelled before returning wait boundaries, usage remains unavailable: no fallback to cumulative usage. This covers the first agent in the single-agent flow, not delegated runs or arbitrary subagents. Historical results are not backfilled.

As a reference, Termenv with Skiller and DeepSeek V4.1 Flash 1017 passed in two of three trials: successful trials passed 35/35 functional tests and 87/87 regression tests. Average time per trial: 0:47 setup, 6:30 solution, and 0:35 evaluation (min:sec). Results and timings may vary.
