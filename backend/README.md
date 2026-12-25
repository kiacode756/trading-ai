# Trading AI Backend

The backend is a Python API service built with FastAPI. The first milestone is intentionally small: expose a health endpoint and establish a tested project layout.

## Requirements

- Python 3.11 or newer
- pip

## Setup

Run these commands from the `backend/` directory.

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

### Windows PowerShell

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

## Run the API

```bash
uvicorn app.main:app --reload
```

Then open:

- Health check: http://127.0.0.1:8000/api/v1/health
- Interactive API documentation: http://127.0.0.1:8000/docs

## Run tests

```bash
pytest
```

## Current scope

Only process-level API health is implemented. This endpoint does **not** yet verify database connectivity, market-data availability, or analysis-engine readiness.
