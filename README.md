
# Resume Matcher AI

An AI-powered resume matching system that evaluates candidate resumes against job requirements and helps recruiters identify suitable candidates.

## Project Goals

- Generate synthetic candidate, job, and application datasets.
- Normalize skills and job requirements.
- Match candidates with relevant job opportunities.
- Rank candidates based on skills and experience.
- Provide a FastAPI backend for resume matching.

## Technology Stack

- Python 3.12
- FastAPI
- Pydantic
- Scikit-learn
- Pytest

## Project Structure

```text
resume-matcher-ai/
├── src/
│   └── matcher/
│       ├── taxonomy/
│       ├── ranking/
│       ├── safety/
│       ├── api/
│       └── data_gen.py
├── tests/
│   └── test_data_gen.py
├── data/
│   └── synthetic/
├── requirements.txt
├── .env.example
└── README.md
```

## Setup Instructions

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate the environment (Windows PowerShell)

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Generate Synthetic Data

Run:

```bash
python src/matcher/data_gen.py
```

The generator creates three JSONL files:

- `candidates.jsonl` — 300 candidate records.
- `jobs.jsonl` — 60 job records.
- `applications.jsonl` — 1,200 application records.

Files are saved inside `data/synthetic/`.

## Run Tests

```bash
python -m pytest -v
```

## Current Progress

- [x] Project structure created.
- [x] Python environment configured.
- [x] Dependencies installed.
- [x] Synthetic datasets generated.
- [x] Automated tests implemented and passed.
