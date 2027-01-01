## External API

Ratings come from OMDb's `imdbRating`, searched by title and release year.

A found rating marks the movie `completed`.
An unknown movie, or one without a rating, is marked `not_found`.
Connection problems, error statuses and unusable replies mark it `failed`.

A failed lookup doesn't affect the request: the movie is still saved.


## Authentication & Authorization

A user logs in at POST `/sessions` with a username and password
and receives a JWT as a bearer token.
The token is sent in the `Authorization` header of later requests.
In Swagger, the **Authorize** button does this.

There are two roles:

- `USER` has read-only access.
- `ADMIN` can also create, update and delete.

A missing, invalid or expired token returns `401 Unauthorized`.
An action the role doesn't allow returns `403 Forbidden`.


## Asynchronous enrichment

When a movie is created, it is saved as `pending`
and the response is returned immediately, without a rating.
FastAPI's `BackgroundTasks` then runs the rating lookup.

When an update sends a title or release year, the rating is cleared,
the status returns to `pending` and a new lookup is queued.

A lookup result is saved only if the movie's ID, title and release year
still match, so a late result can't overwrite a renamed or deleted movie.


## Trade-offs

### BackgroundTasks for enrichment

It needs no extra server or worker.
Queued lookups are lost on restart, and failed ones aren't retried.


### Database user:

For simplicity, the app connects to MariaDB as `root`.
Root has full rights over the whole database server,
so a bug or a leaked password could affect far more than the movie data.

A safer setup would use a separate account that can only
read, add, change and delete rows in the movie database.


### Check before insert

A `SELECT` runs before inserting into tables with unique constraints.
This reduces unused auto-increment IDs, at the cost of an extra query.


### Role fixed until the token expires

The role is read from the token, not looked up on each request.
A demoted or deleted user keeps access for up to 30 minutes.


### Errors tied to HTTP

Each error class carries its own HTTP status code.
One handler covers them all, so a new error needs no new handler.
The cost is that the services depend on HTTP concepts.


### Directors managed separately

Movies refer to directors by ID.
This avoids duplicate directors caused by typos while adding a movie,
at the cost of extra endpoints and requests.


## Error handling and logging

Errors are returned to the client in one consistent format,
without SQL or internal details.

Unexpected database errors and failed rating lookups are logged.
