$ErrorActionPreference = "Stop"
python -m pytest -q
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
python -m pip_audit
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
docker build -t task-api:local .
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
