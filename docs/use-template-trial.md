# Trial report template

Use this template only when an individual Harbor trial report is requested. The full benchmark procedure reports trials inside each task report, following [Task report example], without separate trial report files. Read values from `jobs/<job>/<trial>/result.json`. Use readable labels below; keep identifiers and reported values unchanged.

Use `pending` for results not yet available and `not reported` for missing optional fields. Do not treat either as zero. Status labels describe the observed execution state; they are not a field in `result.json`.

## Template

### Trial <trial_name> — <In progress / Completed / Error>

| Field | Value |
|---|---|
| Task | <task_name> |
| Agent | <agent_info.name> — <agent_info.version> |
| Model | <agent_info.model_info.name> |
| Provider | <agent_info.model_info.provider> |
| Reward | <verifier_result.rewards.reward> |
| Reward valid | <reward_valid> |
| Verifier results | <fields reported by this task's verifier> |
| Input tokens | <agent_result.n_input_tokens> |
| Cache tokens | <agent_result.n_cache_tokens> |
| Output tokens | <agent_result.n_output_tokens> |
| Recorded cost (USD) | <agent_result.cost_usd> |
| Started at (UTC) | <started_at> |
| Finished at (UTC) | <finished_at> |
| Exception | <exception_info; none if null> |

Evidence: <link to the original trial result.json>.

For an in-progress trial, report only verified information from the available artifacts; the final `result.json` may not exist yet. For an error, add a short description and a link to the relevant logs. Do not assign reward 0 unless the verifier reports it.

## Example

### Trial termenv-preserve-ansi-resets__7YFct3j — Completed

| Field | Value |
|---|---|
| Task | `datacurve/termenv-preserve-ansi-resets` |
| Agent | Claude Code — `2.1.336` |
| Model | `deepseek-flash` |
| Provider | `deepseek` |
| Reward | **0 — not passed** |
| Reward valid | `true` |
| Functional tests | **32 / 35** (`f2p_passed` / `f2p_total`) |
| Regression tests | **87 / 87** (`p2p_passed` / `p2p_total`) |
| Input tokens | 2,050,211 |
| Cache tokens | 2,015,104 |
| Output tokens | 54,300 |
| Recorded cost (USD) | 2.5405869999999995 |
| Started at (UTC) | 2026-12-04 00:06:21.822259 |
| Finished at (UTC) | 2026-12-04 00:13:48.062249 |
| Exception | None (`exception_info: null`) |

Evidence: [original result.json](../jobs/hard12-claude-code-20261204-000551-batch01/termenv-preserve-ansi-resets__7YFct3j/result.json).

The trial completed without a recorded exception, but did not pass the verifier. Functional and regression test counts are provided by this task's verifier; other tasks may report different fields. The recorded cost is Harbor's value, not verified provider billing.

## Error example

### Trial instance_navidrome__navidrome-69__y9dYKtB — Error

| Field | Value |
|---|---|
| Task | `ibragim-badertdinov/instance_navidrome__navidrome-69e0a266f48bae24a11312e9efbe495a337e4c84` |
| Agent | Claude Code — `2.1.336` |
| Model | `deepseek-flash` |
| Provider | `deepseek` |
| Reward | Not available (`verifier_result: null`) |
| Reward valid | `false` |
| Verifier results | Not available; the trial failed during agent installation |
| Input tokens | Not reported (`agent_result: null`) |
| Cache tokens | Not reported |
| Output tokens | Not reported |
| Recorded cost (USD) | Not reported |
| Started at (UTC) | 2026-12-04 00:33:05.572168 |
| Finished at (UTC) | 2026-12-04 00:35:52.453419 |
| Exception | `NetworkConnectionError` |

Claude Code installation failed because `curl` could not connect to `downloads.claude.ai:443` (exit code 7). The task and verifier did not run. This is a setup error, not a failed solution with reward 0. The underlying connection failure was not conclusively diagnosed.

Evidence:
- [Original result.json](../jobs/hard12-claude-code-20261204-000551-batch03/instance_navidrome__navidrome-69__y9dYKtB/result.json)
- [Trial log](../jobs/hard12-claude-code-20261204-000551-batch03/instance_navidrome__navidrome-69__y9dYKtB/trial.log)
- [Exception traceback](../jobs/hard12-claude-code-20261204-000551-batch03/instance_navidrome__navidrome-69__y9dYKtB/exception.txt)
