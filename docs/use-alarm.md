# Schedule an alarm

As an agent, you can delegate notification delivery to the `agents/alarm/alarm.yaml` flow. It waits for the specified delay, then sends input to your run to resume it. It does not use a model.

## Requirements

- Run the alarm with the same Runtime and database as the receiving agent.
- As the  superviser agent you must provide your own `run_id` as the notification recipient.

## Scheduling

From the repository root, schedule a check in 30 seconds:

```bash
skiller run ./agents/alarm/alarm.yaml --detach \
  --arg run_id=AGENT_UUID \
  --arg delay_seconds=30 \
  --arg message="Check the Harbor batch progress"
```

The response returns the alarm run ID. Finish your turn and wait for input before the alarm fires.

To verify delivery, inspect the alarm run with `skiller status ALARM_UUID` and `skiller logs ALARM_UUID`. Replace `ALARM_UUID` with the returned alarm run ID. Successful delivery requires a zero return code and `accepted: true` in the logged delivery response; scheduling alone does not confirm delivery.

## Notification

When the delay expires, the Runtime sends you a task in the following format:

```text
[Notification][Alarm] {"message": "Check the Harbor batch progress", "alarm_run_id": "ALARM_UUID"}
```

**Limitations:** delivery is not guaranteed if the receiver remains busy, and the alarm does not survive a process or server restart. The alarm requests a check: it does not stop or relaunch Harbor tasks.

## Clean up delivered alarms

The notification's `alarm_run_id` comes from `{{flow.run_id}}`:

Whenever possible, delete delivered alarms to avoid accumulating unused runs.

```bash
skiller delete ALARM_UUID
```
Use the same Runtime and database as the alarm.
