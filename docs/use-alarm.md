# Schedule an alarm

The `agents/alarm/alarm.yaml` flow waits for the specified delay and sends input to the agent's run to resume it. It does not use a model.

## Requirements

- Skiller installed and this repository available.
- Run the alarm with the same Runtime and database as the receiving agent.
- Know the receiving agent's `run_id`.

## Scheduling

From the repository root, schedule a check in 30 seconds:

```bash
skiller run ./agents/alarm/alarm.yaml --detach \
  --arg run_id=AGENT_UUID \
  --arg delay_seconds=30 \
  --arg message="Check the Harbor batch progress"
```

The response returns the alarm run ID. The receiving agent must finish its turn and wait for input before the alarm fires.

## Notification

The alarm uses `skiller input receive` to deliver this text:

```text
[Notification][Alarma] {"message": "Check the Harbor batch progress"}
```

Skiller resumes the receiver to process it. Delivery requires `accepted: true`; if rejected, up to three attempts are made, five seconds apart. To check the alarm result:

```bash
skiller status ALARM_UUID
skiller logs ALARM_UUID
```

**Limitations:** delivery is not guaranteed if the receiver remains busy, and the alarm does not survive a process or server restart. The alarm requests a check: it does not stop or relaunch Harbor tasks.
