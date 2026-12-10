# Leaderboard report template

Use this format for `benchs/<model>/leaderboard.md`. Keep reports in English and concise. Follow [Use this repository] for evidence handling and [Run the full Hard12 benchmark] for execution rules.

## Report layout

Replace placeholders with verified values. Add all 12 task rows and one row per evaluated harness. Omit the pending note when coverage is complete. Repeat differing configuration values in the relevant execution reports rather than implying they are shared.

```markdown
# Hard12 — <model display name>

> **Pending update:** <missing data, affected harness, and coverage; only if applicable>.

- **Dataset:** Hard12 **<version>**
- **Harbor:** **<version>**
- **Selected model:** `<model identifier>` / `<provider/model identifier>`
- **Provider:** <provider>
- **Agent timeout multiplier:** <multiplier> for all executions
- **Configuration:** effective identifiers and configurations are documented in each execution report.

## Per-harness results

Each harness was evaluated on the same 12 Hard12 tasks, with three independent attempts per task, for a total of 36 counted results per execution. The table below summarizes performance, cost, and time, sorted by pass@1 in descending order. Warm-ups, partial experiments, and diagnostics are excluded.

| Harness | Version | pass@1 | pass@3 | pass-all-3 | $/task | Time/task | Execution |
|---|---|---:|---:|---:|---:|---:|---|
| <harness> | <version> | <percentage> | <percentage> | <percentage> | <estimate> | <min:sec> | [<execution-id>](<agent>/<execution-id>/bench.md) |

### Definitions

- **pass@1:** mean per-task pass rate (equivalent to passed trials/36 with three trials per task).
- **pass@3:** fraction of the 12 tasks with at least one passing trial out of three.
- **pass-all-3:** fraction of the 12 tasks with all three trials passing.
- **$/task:** see [Token usage by harness](#token-usage-by-harness).
- **Time/task:** mean total duration per attempt (`finished_at − started_at`), in min:sec; includes setup, agent execution, and verification.
- **Execution:** link to the execution report and supporting evidence.

Pass metrics use the 36 counted results, including accepted replacements; attempts without a valid reward are excluded.

## Token usage by harness

Token counts come from Harbor trial results (`agent_result`). Total cost is estimated using [<tariff name>](<pricing-source-url>). The formula used is shown below the table.

| Harness | Input | Cache | Cache hit % | Output | $/task |
|---|---:|---:|---:|---:|---:|
| <harness> (<version>) | <input total> | <cache total> | <percentage> | <output total> | <estimate> |

### Definitions

- **Input:** total input tokens, including Cache; do not add them together.
- **Cache:** input tokens served from cache.
- **Cache hit %:** cached input tokens as a percentage of Input; higher means greater cache reuse.
- **Output:** total generated tokens.
- **$/task:** estimated total cost divided by attempts with usage data, using the formula below.

<formula block>

## Per-task results

| Hard12 task id | <Harness A> | <Harness B> |
|---|---:|---:|
| <task-id> | <passed>/3 | <passed>/3 |
```

Use integer counts such as `1/3`, never `1.0/3`. Do not add a Definitions section below the per-task table.

## Calculations

For each harness, use its 36 counted results (12 tasks × 3 attempts):

- **pass@1:** sum of passing attempts / 36 × 100.
- **pass@3:** number of tasks with at least one passing attempt / 12 × 100.
- **pass-all-3:** number of tasks with three passing attempts / 12 × 100.
- **Time/task:** mean of `finished_at − started_at` across the counted results. Do not substitute `agent_execution` duration.
- **Input, Cache, Output:** sums of `agent_result.n_input_tokens`, `agent_result.n_cache_tokens`, and `agent_result.n_output_tokens` over counted attempts with all three counters available. Verify that Input includes Cache for the integration used; normalize documented differences before comparing.
- **Cache hit %:** total Cache / total Input × 100; use N/A if Input is zero.
- **$/task:** estimated total cost / number of attempts with usage data, using the same value in both tables.

Replace `<formula block>` with a fenced `text` block containing the following formulas, substituting numeric USD-per-million rates for the three rate placeholders:

```text
Cache hit % = Cache / Input × 100
Cost = ((Input − Cache) × <input rate> + Cache × <cache rate> + Output × <output rate>) / 1,000,000
$/task = Cost / attempts with usage data
```

Count reward 1 as passing and valid reward 0 as not passing. Retain any authorized recorded zeros from blocked verifiers and state this briefly when applicable. Missing rewards are not zero. Round percentages consistently (one decimal for pass metrics, two for cache hit), estimated $/task to four decimals, and mean time to the nearest second.
