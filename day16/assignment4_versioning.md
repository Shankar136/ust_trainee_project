# API Versioning and Breaking Changes

## Change Classification

| Change | Classification | Reason |
|---|---|---|
| Add optional publisher field | Non-breaking | Existing fields remain unchanged. |
| Rename title to book_title | Breaking | Existing clients depend on title. |
| Add GET /api/v1/books/4/reviews | Non-breaking | Existing endpoints are unaffected. |
| Change available from boolean to string | Breaking | Existing clients expect a boolean value. |

## Version Migration

### Renaming title

New endpoint: `/api/v2/books/{id}`

Keep v1 running with the original title field for six months. Inform clients through documentation and migration notices before retiring v1.

### Changing available data type

New endpoint: `/api/v2/books/{id}`

Keep the boolean field in v1 for six months. Communicate the new string values and migration deadline through release notes.

## Design Note

The Flask REST API should start with /api/v1/ to support future changes. Versioning allows existing clients to continue working when new versions are introduced. It also makes migrations easier and prevents unexpected compatibility issues.

## Reflection

Renaming a field is equivalent to deleting it from the client's perspective. Existing applications searching for the original field will fail because that field is no longer available.