# Water Leakage Reporting Portal Constitution

## Coding Standards

- Use Python 3.11 or newer for application and tooling compatibility.
- Keep Flask routes, models, utilities, templates, and static assets in their existing project boundaries.
- Prefer clear, small functions and explicit names for routes, form fields, database columns, and helper methods.
- Use Ruff for linting and formatting checks before merging changes.
- Use Mypy for type checking where practical, with project configuration stored in `pyproject.toml`.
- Do not change existing application behavior while adding compliance, documentation, or tooling artifacts.

## Documentation Standards

- Keep `README.md` accurate for the current Flask application stack.
- Document new feature behavior through `specs/<number>-<feature-name>/`.
- Each feature specification must include `spec.md`, `plan.md`, `tasks.md`, `data-model.md`, and `research.md`.
- Keep user-facing manuals and contributor guidance aligned with implemented behavior.
- Avoid documenting secrets, private credentials, or real production data.

## Testing Requirements

- Add focused tests for changed application behavior.
- CI must fail when tests fail.
- Use `pytest` as the project test runner.
- Coverage reporting should remain configured in `pyproject.toml`.
- Compliance-only changes may include documentation verification without changing application tests.

## Security Requirements

- Never commit `.env` files, database files, runtime uploads, or generated caches.
- Keep secrets configurable through environment variables and document safe placeholders in `.env.example`.
- Validate uploaded files and avoid storing untrusted filenames directly.
- Run security checks before release when dependencies or upload handling change.
- Follow responsible disclosure guidance in `SECURITY.md`.

## Git Workflow Rules

- Work from feature branches instead of committing directly to `main`.
- Use clear commit messages that describe the change.
- Prefer conventional commit style for changelog automation.
- Keep unrelated application changes separate from compliance or documentation changes.
- Create release tags for meaningful milestones, for example `v0.1.0`.

## Pull Request Requirements

- Link the related specification under `specs/` when a feature is changed.
- Include a short summary of the user-visible behavior.
- Include test results or explain why tests were not run.
- Confirm linting, formatting, type checking, and tests pass.
- Keep pull requests focused enough for reviewers to understand the change.

## Code Review Checklist

- Does the change match the approved feature specification?
- Does it preserve existing behavior unless a behavior change is explicitly requested?
- Are route, model, template, and utility changes scoped correctly?
- Are errors, uploads, and user-provided data handled safely?
- Are documentation and tests updated for the change?
- Does CI pass for lint, format, type_check, and test stages?
