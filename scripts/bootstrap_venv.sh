#!/usr/bin/env bash
set -euo pipefail

VENV_DIR=".venv"
PYTHON_BIN="${PYTHON_BIN:-python3}"

if ! command -v "${PYTHON_BIN}" >/dev/null 2>&1; then
  echo "Error: ${PYTHON_BIN} not found. Install Python 3.11+ and retry."
  exit 1
fi

if [ ! -d "${VENV_DIR}" ]; then
  echo "Creating virtual environment at ${VENV_DIR}"
  "${PYTHON_BIN}" -m venv "${VENV_DIR}"
else
  echo "Virtual environment already exists at ${VENV_DIR}"
fi

echo "Upgrading pip/setuptools/wheel in ${VENV_DIR}"
"${VENV_DIR}/bin/python" -m pip install --upgrade pip setuptools wheel

echo "Installing project and dev dependencies"
"${VENV_DIR}/bin/pip" install -e ".[dev]"

if [ ! -f ".env" ]; then
  echo "Creating .env from .env.example"
  cp ".env.example" ".env"
else
  echo ".env already exists; leaving as-is"
fi

cat <<'EOF'
Bootstrap complete.
Activate the environment with:
  source .venv/bin/activate

Or run commands directly:
  .venv/bin/python -m pytest
  .venv/bin/python -m agi_bottleneck_analyst.cli --help
EOF

