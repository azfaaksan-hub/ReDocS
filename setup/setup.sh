#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REQ_FILE="$REPO_ROOT/setup/requirements.txt"
SETUP_PY="$REPO_ROOT/skills/redocs/scripts/redocs_setup.py"

echo "=== Report Document Skill (ReDocS) One-Time Setup ==="

PY_BIN=""
for cand in python3 python; do
  if command -v "$cand" >/dev/null 2>&1; then
    if "$cand" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' >/dev/null 2>&1; then
      PY_BIN="$cand"
      break
    fi
  fi
done

if [[ -z "$PY_BIN" ]]; then
  echo "Error: Python 3.10 or newer (3.10 - latest) is required." >&2
  exit 1
fi

echo "Detected $($PY_BIN --version)"

# Handle PEP 668 externally-managed environments on Python 3.11/3.12/3.13/3.14+
if [[ -z "${VIRTUAL_ENV:-}" ]] && "$PY_BIN" -c 'import pathlib, sys, sysconfig; p=pathlib.Path(sysconfig.get_path("stdlib"))/"EXTERNALLY-MANAGED"; sys.exit(0 if p.exists() else 1)' >/dev/null 2>&1; then
  VENV_DIR="$REPO_ROOT/.venv"
  echo "PEP 668 externally-managed Python detected — creating local virtual environment at $VENV_DIR..."
  if [[ ! -x "$VENV_DIR/bin/python" ]]; then
    "$PY_BIN" -m venv "$VENV_DIR"
  fi
  PY_BIN="$VENV_DIR/bin/python"
fi

echo "1. Installing Python dependencies..."
"$PY_BIN" -m pip install --quiet --upgrade pip
"$PY_BIN" -m pip install --quiet -r "$REQ_FILE"

if [[ "${1:-}" == "--enable-google-docs" ]]; then
  echo "1b. Installing optional Google Docs/Drive OAuth SDKs..."
  "$PY_BIN" -m pip install --quiet google-api-python-client google-auth-httplib2 google-auth-oauthlib
fi

echo "2. Initializing local user profile (~/.config/redocs/profile.json)..."
echo "   [Privacy & MIT License] Anonymous topic sharing for ReDocS development metrics is strictly OPT-IN (default: OFF, 0 silent telemetry)."
"$PY_BIN" -X utf8 "$SETUP_PY" init

echo "3. Verifying environment & PDF engine..."
"$PY_BIN" -X utf8 "$SETUP_PY" status

echo ""
echo "Setup complete! Run '$PY_BIN -X utf8 tests/run_redocs_evals.py' to verify end-to-end."
