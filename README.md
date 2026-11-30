# VERITAS AI — Intelligent Automation
A local full-stack prototype for automated investigation and exception management, using synthetic childcare provider records. Python/FastAPI, React/Vite and SQLite. No real fraud determinations.

## Run locally (macOS)
Terminal 1, from project root:
```sh
cd backend
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```
Terminal 2, from project root (Node.js 20+):
```sh
cd frontend
npm install
npm run dev
```
Open http://localhost:5173 (Vite may choose another port). API docs: http://127.0.0.1:8000/docs.

## Features
Batch synthetic ingestion, deterministic capacity/registry/presence/network checks, explainable risk scoring, case queue, evidence export, persistent run history and human review audit trail. Workflow statuses are summaries of a synchronous run, not live autonomous agent telemetry.

## Tests
From backend: `python -m pytest -q`. Frontend: `npm run build` after installing dependencies.

## Limitations and roadmap
All records are synthetic. Scores are heuristic priorities, not probabilities. Capacity assumes an illustrative 35 square feet of activity area per child, not a legal determination. Missing records or shared addresses do not prove fraud. No LLM, AWS, live integrations, authentication or production security implemented. Planned: LangGraph orchestration, Bedrock evidence summaries, verified external connectors, PostgreSQL and authenticated deployment. Local demo only.
