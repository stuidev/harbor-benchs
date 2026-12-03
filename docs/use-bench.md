# Run benchmarks with Bench

`agents/bench/bench.yaml` runs and monitors the benchmark requested by the user, using a built-in agent or an adapter. It is not limited to Skiller.

## Setup

- Skiller installed to run the supervisor. Its model is selected in `agents/bench/profile.json` (`codex / gpt-6.1-sol`); configure the corresponding authentication in Skiller.
- Harbor, Docker, and the requirements for the requested evaluation prepared.
- This repository available on the execution host.

The supervisor profile limits tool access to the repository and Runtime environment. Its model is separate from the model being evaluated.

## Start

From the repository root:

```bash
skiller run ./agents/bench/bench.yaml
```

Send a request to the returned run ID:

```bash
skiller input receive SUPERVISOR_UUID --text "Your run ID is SUPERVISOR_UUID. Run Hard12 in pairs with three trials per task, using OpenCode and deepseek/deepseek-flash."
```

Replace both UUID placeholders. Bench must ask for its run ID if it has not been supplied: it needs that ID to schedule notifications to itself.

The flow loads the execution guides through YAML `instructions`; `system.md` contains its identity. Provide the benchmark, agent or adapter, model, and execution settings in the request.

## Monitoring

Bench follows the requested procedure and uses [alarms](use-alarm.md) for scheduled checks. It must return to input wait to receive a notification. Alarms do not survive a process or host restart.

See the [Hard12 procedure](use-run-hard12.md) for batch groupings and T/3 reviews. Tool path checks are guardrails, not a security sandbox; Bench runs with the host user's permissions.
