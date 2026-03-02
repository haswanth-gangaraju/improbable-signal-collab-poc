# Improbable Signal Collaboration POC

A compact full-stack demo for an Improbable-style engineering discussion. It shows:
- Flask API endpoints for operational collaboration channels
- Frontend dashboard rendering channel health and updates
- Simple POST workflow to append coordination items
- Pytest coverage for core API behavior

## Run locally

```bash
python -m venv .venv
. .venv/Scripts/activate
pip install -r requirements.txt
python run.py
```

Open: http://127.0.0.1:8000

## Test

```bash
pytest -q
```

## Why this POC for the role

The role emphasizes senior full-stack execution under operational constraints. This POC demonstrates:
- backend API design
- frontend state rendering
- reliability-minded health signaling
- test-backed iteration
