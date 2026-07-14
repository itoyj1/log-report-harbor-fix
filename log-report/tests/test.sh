#!/bin/bash
set -uo pipefail

mkdir -p /logs/verifier
pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

if pytest /tests/test_outputs.py --ctrf=/logs/verifier/ctrf.json -rA; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
  exit 1
fi
