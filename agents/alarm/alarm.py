"""Deliver a delayed input using the same interpreter and Runtime configuration."""

import json
import math
import os
import subprocess
import sys
import time
from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class AlarmRequest:
    run_id: str
    delay_seconds: float
    message: str
    alarm_run_id: str


def read_request() -> AlarmRequest:
    run_id = str(UUID(os.environ["ALARM_RUN_ID"].strip()))
    delay_seconds = float(os.environ["ALARM_DELAY_SECONDS"])
    message = os.environ["ALARM_MESSAGE"].strip()
    if not math.isfinite(delay_seconds) or delay_seconds < 0:
        raise ValueError("delay_seconds must be finite and non-negative")
    if not message:
        raise ValueError("message must not be empty")
    alarm_run_id = str(UUID(os.environ["ALARM_SELF_RUN_ID"].strip()))
    return AlarmRequest(run_id, delay_seconds, message, alarm_run_id)


def deliver_alarm(request: AlarmRequest) -> None:
    notification = json.dumps({
        "message": request.message, "alarm_run_id": request.alarm_run_id,
    }, ensure_ascii=False)
    text = f"[Notification][Alarm] {notification}"
    command = [
        sys.executable, "-m", "skiller", "input", "receive",
        request.run_id, "--text", text,
    ]
    time.sleep(request.delay_seconds)
    for attempt in range(1, 4):
        result = subprocess.run(
            command, capture_output=True, text=True, timeout=60, check=False,
        )
        print(json.dumps({
            "attempt": attempt,
            "return_code": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
        }), flush=True)
        delivery = json.loads(result.stdout)
        if result.returncode == 0 and delivery.get("accepted") is True:
            return
        if attempt < 3:
            time.sleep(5)
    raise RuntimeError("Alarm delivery was not accepted after 3 attempts")


def main() -> None:
    request = read_request()
    deliver_alarm(request)


if __name__ == "__main__":
    main()
