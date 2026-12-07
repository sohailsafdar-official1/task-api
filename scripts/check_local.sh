#!/usr/bin/env sh
set -eu
python -m pytest -q
python -m pip_audit
docker build -t task-api:local .
