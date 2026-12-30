#!/bin/bash
set -eu
mkdir -p /logs/verifier
reward=0
if [[ -f /app/done.txt ]] && [[ "$(cat /app/done.txt)" == 'Listo' ]]; then
    reward=1
fi
echo "$reward" > /logs/verifier/reward.txt
