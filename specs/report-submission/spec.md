# Feature Specification: Report Submission

## User Story

As a citizen, I want to submit a water leakage complaint with location details, a description, and an optional image so that municipal staff can review and resolve the issue.

## Acceptance Criteria

- [x] The system accepts report submissions through the `/report` route.
- [x] The report stores `user_id`, `location`, `description`, optional `image`, and `status`.
- [x] New reports default to `Pending`.
- [x] The system returns the created report data after submission.

## Data Impact

Reports are stored in the SQLite database through the SQLAlchemy `Report` model.
