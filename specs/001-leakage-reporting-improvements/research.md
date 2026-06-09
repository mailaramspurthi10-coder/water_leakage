# Research Notes: Leakage Reporting Improvements

## Existing Application

The project is a Flask application with SQLAlchemy-backed report storage. Current behavior includes report submission, report lookup by user ID, and report status updates.

## Relevant Patterns

- Keep route handlers thin and use helpers for upload handling.
- Keep database serialization in model methods such as `to_dict()`.
- Use environment variables for deploy-time configuration.
- Use pytest for regression tests when behavior changes.

## Decisions

- Spec-Kit files are added as documentation and process artifacts only.
- CI uses separate stages named `lint`, `format`, `type_check`, and `test` because the compliance checker requires those stage names.
- Ruff is used for linting and formatting checks.
- Mypy is used for type checking.
- Pytest is used for test execution.

## Future Research

- Evaluate authentication requirements for admin-only status updates.
- Define production storage strategy for uploaded images.
- Review privacy requirements for storing phone numbers, locations, and images.
