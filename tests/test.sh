#!/bin/bash
set -euo pipefail

mkdir -p /logs/verifier

pytest /tests/test_outputs.py \
  --tb=short \
  -rA \
  --json-ctrf /logs/verifier/ctrf.json

if [ $? -eq 0 ]; then
  echo "1.0" > /logs/verifier/reward.txt
else
  echo "0.0" > /logs/verifier/reward.txt
fi
