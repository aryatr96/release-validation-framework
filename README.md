# Cloud-Ready Platform Release Validation

## Overview
A Python-based platform validation project that simulates software health and release readiness checks.

## Technologies
- Python
- Flask
- pytest
- Git
- GitHub Actions

## Features
- Platform health endpoint
- Software version endpoint
- Release readiness endpoint
- Automated API validation using pytest
- Negative testing for invalid endpoints
- Continuous integration workflow using GitHub Actions

## Test Results
Five automated tests pass locally.

## Run the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python app.py
```

Run automated tests:

```bash
python -m pytest -v
```

## Project Purpose
This project demonstrates practical skills in Python test automation, API validation, release readiness checks, Git, and CI workflow configuration.