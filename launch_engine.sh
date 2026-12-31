#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 engine/run_engine.py "$@"
