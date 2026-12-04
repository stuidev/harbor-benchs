#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
: "${SKILLER_DEEPSEEK_API_KEY:?Export SKILLER_DEEPSEEK_API_KEY before running}"
: "${SKILLER_WHEEL:?Set SKILLER_WHEEL to the downloaded wheel in dist/}"
if [[ ! -f "$SKILLER_WHEEL" || "$SKILLER_WHEEL" != *.whl ]]; then
  echo "SKILLER_WHEEL must reference an existing .whl file" >&2
  exit 1
fi
exec .venv/bin/harbor run \
  -p datasets/hard12 \
  -i batched-eval-parity \
  -a adapter.skiller_agent:SkillerAgent \
  -m deepseek-flash \
  --ak "wheel=$SKILLER_WHEEL" \
  --ak profile=harness/sk-harbor/profile.json \
  --ak providers=harness/sk-harbor/providers.json \
  --ae 'SKILLER_DEEPSEEK_API_KEY=${SKILLER_DEEPSEEK_API_KEY}' \
  --allow-agent-host api.deepseek.com \
  --agent-timeout-multiplier 0.25 \
  --cpus limit --memory limit \
  -k 1 -n 1 \
  --job-name "hard12-skiller-deepseek-$(date +%Y%m%d-%H%M%S)" \
  "$@"
