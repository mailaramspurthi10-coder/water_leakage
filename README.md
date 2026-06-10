# Water Leakage Reporting Portal

## Overview

The Water Leakage Reporting Portal is a Flask web application for reporting, tracking, and managing water leakage complaints. Citizens can submit leakage details, including location, description, and an optional image. Administrators can review reports and update their status.

## Features

- Submit water leakage complaints.
- Store reports in a SQLite database using SQLAlchemy.
- Upload optional leakage images.
- Track reports by user ID.
- Update complaint status as `Pending`, `In Progress`, or `Resolved`.

## Tech Stack

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- HTML and CSS templates

## Project Structure

```text
leakage_portal/
|-- app.py
|-- models/
|   `-- report.py
|-- routes/
|   `-- report_routes.py
|-- static/
|-- templates/
|-- tests/
|-- uploads/
`-- utils/
```

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
flask run
```

The app starts at `http://127.0.0.1:5000`.

## API Routes

- `GET /` - health message.
- `POST /report` - submit a leakage report.
- `GET /my_reports/<user_id>` - list reports for a user.
- `PUT /update_report/<report_id>` - update report status.

## Quality Checks

```bash
pip install -r requirements-dev.txt
ruff check .
ruff format --check .
mypy .
pytest
```

### Running Tests

Run the test suite with:

```bash
pytest
```

### Running Coverage

Generate terminal and XML coverage reports with the enforced threshold:

```bash
pytest --cov=. --cov-report=term-missing --cov-report=xml:coverage.xml --cov-fail-under=50
```

The XML report is written to `coverage.xml` for GitLab coverage reporting.

### Running Lint Checks

Run the configured lint tools with:

```bash
ruff check .
flake8 .
pylint app.py models routes utils
```

Check formatting with:

```bash
ruff format --check .
```

### Running Security Scans

Run dependency and static security scans with:

```bash
pip-audit -r requirements.txt
semgrep --config .semgrep.yml .
bandit -c pyproject.toml -r .
```

## Specification Driven Development

New features should follow the project Spec-Kit workflow before implementation:

1. Constitution: Review `.specify/memory/constitution.md` for coding, documentation, testing, security, Git, pull request, and review rules.
2. Specify: Create a feature folder under `specs/` and write `spec.md` from `.specify/templates/spec-template.md`.
3. Clarify: Resolve open questions in the specification before planning the implementation.
4. Plan: Create `plan.md` from `.specify/templates/plan-template.md` and document the technical approach, affected files, validation steps, and risks.
5. Tasks: Create `tasks.md` from `.specify/templates/tasks-template.md` and break the work into reviewable implementation and verification tasks.
6. Implement: Make the scoped code changes, update documentation, and run `ruff check .`, `ruff format --check .`, `mypy .`, and `pytest`.

Feature specifications should also include supporting files such as `data-model.md` and `research.md` when a change affects data storage, workflows, security, or user-facing behavior.

## License

This project is licensed under the GNU Affero General Public License v3.0 or later. See `LICENSE` for details.
