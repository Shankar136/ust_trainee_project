# Library REST API Design

## Resource Endpoints

| Method | URL | Purpose | Status Code |
|---|---|---|---|
| GET | /api/v1/books | List books | 200 |
| GET | /api/v1/books/4 | Get one book | 200 |
| POST | /api/v1/books | Create a book | 201 |
| PATCH | /api/v1/books/4 | Update a book | 200 |
| DELETE | /api/v1/books/4 | Delete a book | 204 |
| GET | /api/v1/members | List members | 200 |
| GET | /api/v1/members/3 | Get one member | 200 |
| POST | /api/v1/members | Create a member | 201 |
| PATCH | /api/v1/members/3 | Update a member | 200 |
| DELETE | /api/v1/members/3 | Delete a member | 204 |
| GET | /api/v1/members/3/loans | List member loans | 200 |
| POST | /api/v1/members/3/loans | Create a loan | 201 |
| GET | /api/v1/books/4/loans | List book loans | 200 |
| GET | /api/v1/loans/1 | Get one loan | 200 |

## Design Justification

- GET retrieves existing resources.
- POST creates resources and returns 201.
- PATCH updates selected fields without replacing the entire resource.
- DELETE returns 204 when deletion succeeds without a response body.
- All URLs use resource nouns and the /api/v1/ version prefix.

## Correcting Invalid URLs

| Incorrect | Correct |
|---|---|
| GET /getBooks | GET /api/v1/books |
| POST /addNewBook | POST /api/v1/books |
| POST /removeBook?id=4 | DELETE /api/v1/books/4 |
| GET /book/4/getLoans | GET /api/v1/books/4/loans |

1. getBooks unnecessarily includes an action verb.
2. addNewBook is redundant because POST already represents creation.
3. Removing a resource should use DELETE, not POST.
4. Nested resources should use nouns instead of action verbs.

## Reflection

A nested loans endpoint is useful for retrieving loans belonging to a particular member. A top-level loans endpoint is useful when the client already knows the loan ID and wants to access it directly.