# Task Management API — Software Engineering Culture Labs

This project is the shared practical example for the eight labs. It is intentionally small so learners can focus on the engineering workflow: manual run, CI, Docker, collaboration, testing, dependency security, integrated delivery and sustainability indicators.

## 1. What is included?

- `app.py` — Flask REST API.
- `requirements.txt` — runtime dependencies.
- `requirements-dev.txt` — test and dependency-audit tools.
- `tests/` — pytest tests.
- `.github/workflows/ci.yml` — introductory Lab 2 CI workflow.
- `workflow-examples/` — later Lab 6 and Lab 7 workflow examples.
- `Dockerfile`, `.dockerignore`, `compose.yaml` — container configuration.
- `scripts/` — optional local quality-check scripts for macOS/Linux and PowerShell.

## 2. API endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | `/` | API welcome message and endpoint list |
| GET | `/health` | Basic health response |
| GET | `/tasks` | Return all tasks |
| POST | `/tasks` | Create a task |

Example request:

```bash
curl -i -X POST http://127.0.0.1:5000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Prepare the lab"}'
```

Example response (the ID increments as tasks are created):

```json
{
  "id": 1,
  "title": "Prepare the lab",
  "completed": false
}
```

The API stores tasks in memory. Data disappears when the process/container restarts. This is deliberate for the introductory labs; it is not suitable for production use.

## 3. Requirements

- Python 3.12
- Git
- GitHub account/repository access for the workflow labs
- Docker Desktop or Docker Engine for container labs

On Windows, use PowerShell or WSL2. Gunicorn is used inside the Linux container; it is not the native Windows development server.

## 4. Lab 1 — run the API manually

Create and activate a virtual environment.

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

**macOS/Linux**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000/` or `http://127.0.0.1:5000/health`.

Try a request:

```bash
curl -i http://127.0.0.1:5000/tasks
curl -i -X POST http://127.0.0.1:5000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Learn CI"}'
```

Stop the development server with Ctrl+C.

## 5. Lab 2 — GitHub and introductory CI

1. Create a new GitHub repository for your copy of this project.
2. Do not add real secrets or `.env` files.
3. Commit and push the project to the default branch named `main`.
4. Open the **Actions** tab. The workflow at `.github/workflows/ci.yml` should run on pushes to `main` and pull requests targeting `main`.
5. Open the run, select the job and inspect each step.

The workflow checks out the repository, selects Python 3.12, installs development requirements and runs pytest. A passing run means those configured steps passed; it does not prove the application is defect-free or production-ready.

## 6. Lab 3 — build and run with Docker

Build from the project root:

```bash
docker build -t task-api:lab .
```

Run the container:

```bash
docker run --rm --name task-api-lab -p 5000:5000 task-api:lab
```

In another terminal, test it:

```bash
curl -i http://127.0.0.1:5000/health
curl -i http://127.0.0.1:5000/tasks
```

Stop with Ctrl+C. The container runs as a non-root user and uses Gunicorn. The in-memory task data is still temporary.

Alternatively, use Compose:

```bash
docker compose up --build
```

Stop Compose with Ctrl+C, then:

```bash
docker compose down
```

If host port 5000 is already in use, change the left-hand side of the mapping, for example `5001:5000`, and visit port 5001.

## 7. Lab 4 — branches and pull requests

Suggested sequence:

```bash
git status
git switch -c feature/add-api-note
# make a small change
git add .
git commit -m "Add API documentation note"
git push -u origin feature/add-api-note
```

Open a pull request on GitHub targeting `main`. Review the changed files and the CI check. A workflow status is not automatically a merge restriction; repository rules/branch protection must be configured separately if required and available.

## 8. Lab 5 — run tests locally

Install development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Run tests:

```bash
python -m pytest -q
```

Tests use a fixture to reset the in-memory task store between test cases. This avoids tests depending on the order in which they run.

## 9. Lab 6 — dependency security check

Run:

```bash
python -m pip_audit
```

The audit checks the installed Python dependency environment for known published vulnerabilities. It is not a complete security assessment. If the scanner cannot reach its advisory/package data source, the check is incomplete—not a clean result. Read findings and remediation details; do not blindly suppress them.

For the GitHub example, review `workflow-examples/lab6-security.yml`. Copy it to `.github/workflows/security.yml` if you want a separate security workflow, or add the audit step to the main CI workflow.

## 10. Lab 7 — integrated workflow

Review `workflow-examples/lab7-integrated.yml`. When the class reaches Lab 7, copy it over `.github/workflows/ci.yml` to replace the simpler Lab 2 workflow:

```bash
# From the project root, on your working branch:
cp workflow-examples/lab7-integrated.yml .github/workflows/ci.yml
```

On Windows PowerShell:

```powershell
Copy-Item workflow-examples/lab7-integrated.yml .github/workflows/ci.yml -Force
```

Commit and push the change. The integrated workflow runs tests, audits dependencies and builds a Docker image. It does **not** push the image to a registry or deploy to staging/production.

A real release path would additionally need a registry, appropriately scoped credentials, environment configuration, staging validation, health checks, production approval/controls, monitoring and a rollback plan. Never commit secrets to the repository.

## 11. Lab 8 — sustainability indicators

Possible lightweight indicators:

- Docker image size: `docker image ls task-api`
- Container CPU and memory while running: `docker stats task-api-lab`
- Build duration: time the same `docker build` command and record the method.
- Build context: inspect what is included and excluded by `.dockerignore`.

Record the environment and conditions when comparing results (same machine, same workload, similar cache/network conditions). These are **proxies**, not direct carbon measurements. A Software Carbon Intensity calculation requires appropriate energy data, carbon intensity, embodied-emissions allocation and a functional unit. Do not convert image megabytes or build seconds directly into CO2e.

## 12. Troubleshooting

| Problem | Checks |
|---|---|
| `python` is not recognised | Try `py -3.12` on Windows or `python3.12` on macOS/Linux. |
| Flask import error | Activate the virtual environment and install `requirements.txt`. |
| Port 5000 is busy | Stop the other process or map a different host port, e.g. `5001:5000`. |
| API returns 404 | Check route spelling, URL, port and that the correct app is running. |
| POST returns 415 | Send `Content-Type: application/json` and a JSON body. |
| Docker daemon unavailable | Start Docker Desktop/Engine and verify `docker version`. |
| Container exits | Inspect `docker ps -a` and `docker logs <container-id>`. |
| Workflow not visible | Check `.github/workflows/`, branch name, YAML syntax and repository Actions settings. |
| Tests fail in CI only | Compare Python version, dependencies, command, path and environment. |
| pip-audit cannot connect | Treat the result as incomplete and retry when network access is available. |

## 13. Teaching limitations

This is a classroom starter, not a production service. It has no database, authentication, authorisation, rate limiting, pagination, structured logging, monitoring, deployment configuration or persistent storage. The examples use readable GitHub Action major-version tags for teaching; production workflows should pin third-party actions to verified full commit SHAs and maintain an update process. Pinned package versions are not a complete hash-locked dependency solution.

## 14. Suggested lab sequence

| Lab | Use |
|---|---|
| 1 | Run app manually and inspect API |
| 2 | Use `.github/workflows/ci.yml` |
| 3 | Use Dockerfile and Compose |
| 4 | Branch, commit, pull request and review |
| 5 | Run pytest and inspect test workflow |
| 6 | Use `workflow-examples/lab6-security.yml` or add audit step |
| 7 | Replace CI workflow with `workflow-examples/lab7-integrated.yml` |
| 8 | Measure image/build/runtime proxies and discuss limitations |
