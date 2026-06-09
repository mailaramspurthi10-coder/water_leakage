# Implementation Plan: Leakage Reporting Improvements

## Technical Summary

Future improvements should build on the existing Flask, SQLAlchemy, template, and utility structure. The current compliance update only adds documentation, CI, and Spec-Kit artifacts and does not alter route or model behavior.

## Scope

In scope:

- Document the complaint reporting workflow.
- Define expected report data and status transitions.
- Establish validation commands for future changes.

Out of scope:

- Changing Flask route behavior.
- Changing database schema.
- Adding authentication or authorization logic.
- Modifying templates or static assets.

## Files and Components

- `models/report.py`: Existing report model with report ID, user ID, location, description, image, and status fields.
- `routes/report_routes.py`: Existing routes for submitting, listing, and updating reports.
- `utils/image_handler.py`: Existing image validation and save helper.
- `templates/`: Existing user and admin pages.
- `tests/`: Location for future behavior tests.

## Validation Plan

- Run `ruff check .` for linting.
- Run `ruff format --check .` for formatting verification.
- Run `mypy .` for type checking.
- Run `pytest` for tests.

## Risks

- Tracking by only `user_id` may be difficult for citizens unless the UI clearly explains how to retrieve reports.
- Uploaded images can grow storage usage; future implementation should include size limits.
- Admin status updates should eventually require authentication and role checks.
