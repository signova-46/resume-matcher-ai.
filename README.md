
# Resume Matcher AI

A Python-based resume matching project built as part of an AI Engineering internship.

## Features

- Reproducible synthetic recruitment datasets.
- 300 synthetic candidate profiles.
- 60 synthetic job postings.
- 1,200 application outcomes.
- Deterministic dataset generation using a fixed random seed.
- Automated testing with pytest.

## Requirements

- Python 3.10+
- Git

## Setup

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd resume-matcher-ai
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Generate synthetic datasets

```bash
python src/matcher/data_gen.py
```

## Run tests

```bash
python -m pytest -v
```

## Dataset Output

Generated files are stored in `data/synthetic/`.

- candidates.jsonl
- jobs.jsonl
- applications.jsonl

## Reproducibility

The default random seed is 42.

You can generate datasets using another seed:

```bash
python src/matcher/data_gen.py --seed 123
```
