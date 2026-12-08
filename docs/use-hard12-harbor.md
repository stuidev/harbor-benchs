# Guide to running Hard12 with Harbor

Use this skill to prepare and review a Hard12 evaluation through Harbor. Follow the requested configuration; treat example commands and observed timings as examples, not mandatory settings.

**Harbor** is an agent evaluation framework: it prepares isolated environments, runs the selected agent, launches verifiers, and collects results and logs. This setup uses Docker, with a separate environment for each trial. See the [official Harbor documentation](https://docs.harborframework.com/core-concepts).

**Hard12** contains 12 programming tasks from different projects and languages, selected and reviewed by Ibragim Badertdinov. Each task includes instructions, an environment, and hidden automated tests. A trial counts as solved when it receives reward 1. The leaderboard protocol uses three independent trials per task, 36 runs in total. References: [Hard12 dataset](https://hub.harborframework.com/orgs/ibragim-badertdinov/datasets/hard12/latest/readme) and [published results](https://ibragim.dev/leaderboard-v2/).

## Harbor setup

The setup can run locally or on a remote server accessed through SSH. Docker and Harbor must be installed on the machine running the evaluation. The model can be served through an external API; in that case, no local GPU is needed.

Preparation:
1. Check Docker, the Python version required by Harbor, and available resources, especially disk space for images.
2. Create a virtual environment and install a pinned Harbor version. Use Harbor 0.27.0 to follow this guide.
3. Prepare the provider, model, and authentication. The key variable must be available to the process launching Harbor and passed explicitly to the agent inside the container, without embedding it in images or shared files.
4. Select a fixed Hard12 version and preserve the downloaded task metadata. Select `ibragim-badertdinov/hard12@v1.0.3` rather than `latest` to keep the task set stable.

Basic terminology:
- **Task:** instructions, an environment, and a verifier.
- **Trial:** an independent agent attempt at a task.
- **Job:** a Harbor execution grouping one or more trials and their results.

For installation, options, and other environment providers, see the [quick start](https://docs.harborframework.com/getting-started/quick-start) and [installed agents documentation](https://docs.harborframework.com/agents/custom-agents#installed-agent).

## Hard12 tasks

The tasks cover software repairs and feature changes in Python, TypeScript, JavaScript, Go, OCaml, and Elixir. Exact instructions and revisions are available in the [Hard12 task list](https://hub.harborframework.com/orgs/ibragim-badertdinov/datasets/hard12/latest/tasks).

| Task | Main work | Task limit | Hard12 limit | Verifier limit |
|---|---|---:|---:|---:|
| `batched-eval-parity` | Batched LLM evaluation, Python | 8 h | 2 h | 15 min |
| `react-lead-form` | Web form, TypeScript | 8 h | 2 h | 15 min |
| `claude-code-by-agents-recursive-delegation` | Agent delegation, TypeScript | 90 min | 22:30 | 30 min |
| `csstree-shorthand-expansion-compression` | CSS processing, JavaScript | 90 min | 22:30 | 30 min |
| `happy-dom-deterministic-intersectionobserver` | DOM behavior, TypeScript | 90 min | 22:30 | 30 min |
| `helm-array-merge-strategies` | Merge strategies, Go | 90 min | 22:30 | 30 min |
| `sqlfmt-create-table-ddl-formatting` | SQL formatting, Python | 90 min | 22:30 | 30 min |
| `termenv-preserve-ansi-resets` | Terminal output, Go | 90 min | 22:30 | 30 min |
| `marimo-team__marimo-9754-noleak` | Notebooks and SQL, Python | 50 min | 12:30 | 50 min |
| `jeong-sik__masc-13209` | Agent runtime, OCaml | 90 min | 22:30 | 60 min |
| `agentjido__req_llm-908` | LLM client, Elixir | 90 min | 22:30 | 60 min |
| Navidrome | Music server, Go | 50 min | 12:30 | 50 min |

All limits are per trial. Colon-separated values use min:sec.
- **Task limit:** maximum time to solve the task, defined by its author or maintainer in `task.toml`, under `[agent].timeout_sec`.
- **Verifier limit:** maximum duration of evaluation and/or test execution, specified by each task in `task.toml`, under `[verifier].timeout_sec`.
- **Hard12 limit:** the [official Hard12 dataset README on Harbor Hub](https://hub.harborframework.com/orgs/ibragim-badertdinov/datasets/hard12/latest/readme) states that the author used ×0.25 to reduce Batched and React from 8 to 2 hours. Here we also apply ×0.25 to the other tasks because the exact limits used in the reference are unavailable: 90 minutes becomes 22 min 30 s, and 50 minutes becomes 12 min 30 s. These latter limits are adopted for this guide, not confirmed by the author.

### Observed timings with the Skiller harness

The following measurements use DeepSeek V4.1 Flash 1017, selected through the `deepseek-flash` identifier. Setup includes environment preparation and Skiller installation/configuration. The three timing columns before the batch column are **averages per trial**, not sums of three trials. The last column approximates a batch of three parallel trials using the slowest observed trial. Times use min:sec.

| Task | Observed setup | Observed Skiller | Observed verifier | Three-trial parallel batch |
|---|---:|---:|---:|---:|
| Batched eval parity | 0:51 | 16:17 | 1:16 | 24:06 |
| React lead form | 1:00 | 10:51 | 1:05 | 14:29 |
| Recursive delegation | 0:40 | 5:41 | 0:24 | 7:31 |
| CSS tree | 0:43 | 9:16 | 0:23 | 11:28 |
| Happy DOM | 0:42 | 17:20 | 0:32 | 21:31 |
| Helm | 1:04 | 15:18 | 2:52 | 20:51 |
| SQLfmt | 0:42 | 19:49 | 1:37 | 24:52 |
| Termenv | 0:47 | 6:30 | 0:35 | 8:41 |
| Marimo | 0:58 | 12:30 | Not specified | 14:07 |
| MASC | 0:44 | 19:05 | 0:44 | 23:25 |
| req_llm | 0:48 | 22:30 | Not specified | 23:50 |
| Navidrome | 4:51 | 8:11 | 0:37 | 17:17 |

With one task at a time and three parallel trials, the observed baseline for all 12 batches is **3 h 32 min**. Allow **4–4.5 hours**, with images available and the same limits. This excludes prior image downloads and some coordination and cleanup overhead. Timings include trials that reached their time limit; increasing it may extend execution.

## Basic example: one task, one trial

### Initial setup

- Docker installed and running.
- Harbor 0.27.0 installed.
- Disk space available for the task image.
- Agent: OpenCode, installed automatically by Harbor.
- Model: DeepSeek V4.1 Flash 1017 (`deepseek/deepseek-flash`).
- API key in `DEEPSEEK_API_KEY`, available to Harbor and the agent container.

### Download tasks

```bash
harbor download ibragim-badertdinov/hard12@v1.0.3
```

### Run with a Harbor built-in agent

Run Helm once:

```bash
harbor run \
  -d ibragim-badertdinov/hard12@v1.0.3 \
  -i ibragim-badertdinov/helm-array-merge-strategies \
  -a opencode \
  -m deepseek/deepseek-flash \
  --ae 'DEEPSEEK_API_KEY=${DEEPSEEK_API_KEY}' \
  --allow-agent-host api.deepseek.com \
  --agent-timeout-multiplier 0.25 \
  --cpus limit --memory limit \
  -k 1 -n 1 \
  --job-name helm-opencode-deepseek-01
```

Reference: [running evaluations with Harbor](https://docs.harborframework.com/getting-started/quick-start). Available options: `harbor run --help`.

### View in the web viewer (optional)

Open the viewer in another terminal:

```bash
harbor view jobs --host 127.0.0.1 --port 8090
```

Open http://localhost:8090 and select `helm-opencode-deepseek-01`.

For direct access from an authorized network, start the viewer with `--host 0.0.0.0` and open `http://<server-IP>:8090`.

Options reference: `harbor view --help`.

### Results

Results from a real run with OpenCode and DeepSeek V4.1 Flash 1017; results may vary when repeated:

| Metric | Value |
|---|---:|
| Task | `helm-array-merge-strategies` |
| Trials | 1 |
| Reward | **1 — passed** |
| Functional tests | **47/47** |
| Regression tests | **12/12** |
| Exceptions | None |
| Solution time | 13 min 27 s |
| Total time | 20 min 13 s |
| Cost recorded by Harbor | ≈0.080 USD |

- **Console:** Harbor displays the summary upon completion.
- **Web viewer:** select the job to view each trial, reward, and errors.
- **Files:** `jobs/helm-opencode-deepseek-01/result.json` contains the summary; each trial has its own `result.json` and verifier logs.

**Reward 1 = passed; reward 0 = not passed.** Exceptions are reported separately.
