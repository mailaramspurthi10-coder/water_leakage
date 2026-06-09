# Feature Specification: Leakage Reporting Improvements

## Summary

Improve the Water Leakage Reporting Portal specification process for future changes to complaint submission, tracking, and administrative status updates. This specification documents the expected user behavior without changing the current application implementation.

## User Stories

- As a citizen, I want to submit a water leakage complaint with location and description details so that municipal staff can review the issue.
- As a citizen, I want to include an optional image so that staff can better understand the leakage severity.
- As a citizen, I want to track complaint status so that I know whether the issue is pending, in progress, or resolved.
- As an administrator, I want to update complaint status so that citizens can see current progress.

## Functional Requirements

- FR-001: The system must accept leakage report details from citizens.
- FR-002: The system must store a unique report identifier for each complaint.
- FR-003: The system must store user ID, location, description, optional image path, and status for each report.
- FR-004: The system must default new reports to `Pending`.
- FR-005: The system must allow reports to be listed by user ID.
- FR-006: The system must allow administrators to update report status.
- FR-007: The system must preserve existing route behavior while compliance artifacts are added.

## Acceptance Criteria

- [ ] Given valid report details, when a citizen submits a complaint, then the report can be stored with a unique ID.
- [ ] Given a stored report, when a citizen checks their reports, then the report status is visible.
- [ ] Given an existing report, when an administrator updates its status, then the updated status is stored.
- [ ] Given an optional image upload, when the upload is valid, then the image path can be associated with the report.
- [ ] Given this compliance update, when the app is run, then existing application behavior remains unchanged.

## Non-Functional Requirements

- Security: Uploaded files must be handled through safe filenames and file type checks.
- Reliability: Database writes must be committed only after a valid report object is prepared.
- Maintainability: New behavior should be specified before implementation.
- Testability: Route and model behavior should be covered by focused pytest tests when application behavior changes.

## Open Questions

- Should future tracking use phone number, report ID, user ID, or authenticated user sessions?
- Which admin roles should be allowed to update complaint status?
- Should image uploads have size limits and virus scanning in production?
