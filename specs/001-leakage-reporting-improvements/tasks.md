# Tasks: Leakage Reporting Improvements

## Preparation

- [x] Create Spec-Kit constitution.
- [x] Create reusable Spec-Kit templates.
- [x] Create example feature specification package.
- [x] Update CI stages for lint, format, type_check, and test.

## Future Implementation Tasks

- [ ] Confirm tracking identifier strategy for citizens.
- [ ] Add tests for report creation.
- [ ] Add tests for report listing by user ID.
- [ ] Add tests for status updates.
- [ ] Add validation for allowed status values.
- [ ] Add documentation for report submission examples.

## Verification Tasks

- [ ] Run `ruff check .`.
- [ ] Run `ruff format --check .`.
- [ ] Run `mypy .`.
- [ ] Run `pytest`.
- [ ] Confirm the GitLab compliance checker detects `.specify/`, templates, and feature specs.
