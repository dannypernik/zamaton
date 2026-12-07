#!/bin/bash
# Runs update_question_bank.py with this repo's own python (it needs `requests`).
# Same arguments pass through, so `./update_question_bank.sh --dry-run` works.
cd "$(dirname "$0")" || exit 1
PY=python3
[ -x venv/bin/python ] && PY=venv/bin/python
exec "$PY" update_question_bank.py "$@"
