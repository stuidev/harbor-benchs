"""Process-tree termination executed only inside the trial sandbox."""
import json
import os
from pathlib import Path
import signal
import time


def cleanup(prefix="/installed-agent/skiller/", grace=3):
    def processes():
        found = {}
        for path in Path("/proc").glob("[0-9]*"):
            try:
                stat = (path / "stat").read_text().rsplit(")", 1)[1].split()
                found[int(path.name)] = (int(stat[1]), stat[19],
                    (path / "cmdline").read_bytes().replace(b"\0", b" ").decode(errors="replace"))
            except (OSError, ValueError, IndexError):
                pass
        return found

    table = processes()
    excluded = {os.getpid()}
    parent = os.getppid()
    while parent in table and parent not in excluded:
        excluded.add(parent)
        parent = table[parent][0]
    selected = {pid for pid, row in table.items() if prefix in row[2] and pid not in excluded}
    identities = {}

    def send(pid, sig):
        current = processes().get(pid)
        if current and current[1] == identities.get(pid):
            try:
                os.kill(pid, sig)
            except ProcessLookupError:
                pass

    for _ in range(10):
        table = processes()
        selected |= {pid for pid, row in table.items() if row[0] in selected and pid not in excluded}
        new = selected - identities.keys()
        for pid in new:
            if pid in table:
                identities[pid] = table[pid][1]
                send(pid, signal.SIGSTOP)
        if not new:
            break
    evidence = [{"pid": pid, "ppid": table.get(pid, (None,))[0]} for pid in identities]
    for pid in identities:
        send(pid, signal.SIGTERM)
        send(pid, signal.SIGCONT)
    time.sleep(grace)
    for pid in identities:
        send(pid, signal.SIGKILL)
    time.sleep(.2)
    remaining = []
    for pid in identities:
        try:
            stat = Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()
            if stat[19] == identities[pid] and stat[0] != "Z":
                remaining.append(pid)
        except OSError:
            pass
    return {"targets": evidence, "remaining": remaining}


if __name__ == "__main__":
    result = cleanup()
    print(json.dumps(result))
    raise SystemExit(bool(result["remaining"]))
