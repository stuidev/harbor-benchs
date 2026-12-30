#!/bin/bash
set -eu
mkdir -p /logs/verifier
reward=0
if [[ -f /app/hello.txt ]] && [[ "$(cat /app/hello.txt)" == 'Hello, world!' ]]; then
    reward=1
fi
echo "$reward" > /logs/verifier/reward.txt
