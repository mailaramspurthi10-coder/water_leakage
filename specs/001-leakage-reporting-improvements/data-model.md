# Data Model: Leakage Reporting Improvements

## Report

The existing `Report` model represents a citizen-submitted water leakage complaint.

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `report_id` | string | Yes | Unique complaint identifier generated with UUID. |
| `user_id` | string | Yes | Identifier used to associate reports with a citizen. |
| `location` | string | Yes | Leakage location details. |
| `description` | text | Yes | Citizen-provided description of the issue. |
| `image` | string | No | Stored image path for optional uploaded evidence. |
| `status` | string | Yes | Current complaint status, defaulting to `Pending`. |

## Status Values

- `Pending`
- `In Progress`
- `Resolved`

## Relationships

- A user can have many reports.
- Each report has one current status.
- Each report can have zero or one uploaded image path.

## Data Considerations

- Future changes should validate status values before update.
- Future changes should define whether `user_id` maps to an authenticated account or a public tracking identifier.
- Uploaded image paths should not expose private filesystem details.
