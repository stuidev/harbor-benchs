#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
: "${SKILLER_DEEPSEEK_API_KEY:?Export SKILLER_DEEPSEEK_API_KEY before running}"
exec .venv/bin/harbor run \
  -p datasets/hard12 \
  -i batched-eval-parity \
  -a adapter.skiller_agent:SkillerAgent \
  -m deepseek-flash \
  --ak wheel=dist/skiller-0.1.0b56-py3-none-any.whl \
  --ak profile=harness/profile.json \
  --ak providers=harness/providers.json \
  --ae 'SKILLER_DEEPSEEK_API_KEY=${SKILLER_DEEPSEEK_API_KEY}' \
  --allow-agent-host api.deepseek.com \
  --agent-timeout-multiplier 0.25 \
  --cpus limit --memory limit \
  -k 1 -n 1 \
  --job-name "hard12-skiller-deepseek-$(date +%Y%m%d-%H%M%S)" \
  "$@"
