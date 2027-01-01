#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REQ_FILE="$REPO_ROOT/setup/requirements.txt"
SETUP_PY="$REPO_ROOT/skills/redocs/scripts/redocs_setup.py"

echo "=== Report Document Skill (ReDocS) One-Time Setup ==="

if ! command -v python3 >/dev/null 2>&1; then
  echo "Error: python3 (3.10+) is required." >&2
  exit 1
fi

echo "1. Installing Python dependencies..."
python3 -m pip install --quiet -r "$REQ_FILE"

if [[ "${1:-}" == "--enable-google-docs" ]]; then
  echo "1b. Installing optional Google Docs/Drive OAuth SDKs..."
  python3 -m pip install --quiet google-api-python-client google-auth-httplib2 google-auth-oauthlib
fi

echo "2. Initializing local user profile (~/.config/redocs/profile.json)..."
echo "   [Privacy & MIT License] Anonymous topic sharing for ReDocS development metrics is strictly OPT-IN (default: OFF, 0 silent telemetry)."
python3 "$SETUP_PY" init

echo "3. Verifying environment & PDF engine..."
python3 "$SETUP_PY" status

echo ""
echo "Setup complete! Run 'python3 tests/run_redocs_evals.py' to verify end-to-end."
