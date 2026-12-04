import importlib.util
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

spec = importlib.util.spec_from_file_location(
    "alarm", Path(__file__).parents[1] / "agents/alarm/alarm.py",
)
alarm = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = alarm
spec.loader.exec_module(alarm)
RUN_ID = "74f6c9f4-6b67-4392-a57b-8e4257d5d791"


def test_accepted_notification(monkeypatch):
    run = Mock(return_value=SimpleNamespace(
        returncode=0, stdout='{"accepted": true}', stderr="",
    ))
    sleep = Mock()
    monkeypatch.setattr(alarm.subprocess, "run", run)
    monkeypatch.setattr(alarm.time, "sleep", sleep)
    alarm.deliver_alarm(alarm.AlarmRequest(RUN_ID, 10, "Review"))
    sleep.assert_called_once_with(10)
    assert run.call_args.args[0][:6] == [
        sys.executable, "-m", "skiller", "input", "receive", RUN_ID,
    ]

    assert run.call_args.args[0][6:] == [
        "--text", '[Notification][Alarm] {"message": "Review"}',
    ]


def test_rejected_delivery_is_bounded(monkeypatch):
    run = Mock(return_value=SimpleNamespace(
        returncode=1, stdout='{"accepted": false}', stderr="",
    ))
    sleep = Mock()
    monkeypatch.setattr(alarm.subprocess, "run", run)
    monkeypatch.setattr(alarm.time, "sleep", sleep)
    with pytest.raises(RuntimeError, match="3 attempts"):
        alarm.deliver_alarm(alarm.AlarmRequest(RUN_ID, 0, "Review"))
    assert run.call_count == 3
    assert [call.args[0] for call in sleep.call_args_list] == [0, 5, 5]


def test_recovery(monkeypatch):
    run = Mock(side_effect=[
        SimpleNamespace(returncode=1, stdout='{"accepted": false}', stderr=""),
        SimpleNamespace(returncode=0, stdout='{"accepted": true}', stderr=""),
    ])
    monkeypatch.setattr(alarm.subprocess, "run", run)
    monkeypatch.setattr(alarm.time, "sleep", Mock())
    alarm.deliver_alarm(alarm.AlarmRequest(RUN_ID, 0, "Review"))
    assert run.call_count == 2


@pytest.mark.parametrize("delay", ["-1", "nan", "inf"])
def test_invalid_delay(monkeypatch, delay):
    monkeypatch.setenv("ALARM_RUN_ID", RUN_ID)
    monkeypatch.setenv("ALARM_MESSAGE", "Review")
    monkeypatch.setenv("ALARM_DELAY_SECONDS", delay)
    with pytest.raises(ValueError, match="delay_seconds"):
        alarm.read_request()


def test_empty_message(monkeypatch):
    monkeypatch.setenv("ALARM_RUN_ID", RUN_ID)
    monkeypatch.setenv("ALARM_MESSAGE", "  ")
    monkeypatch.setenv("ALARM_DELAY_SECONDS", "1")
    with pytest.raises(ValueError, match="message"):
        alarm.read_request()
