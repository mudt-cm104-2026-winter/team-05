# Architecture
 
## Tiers
 
Our stack has two tiers:
 
1. **Application tier:** `app`, our FastAPI calculator, built from our `Dockerfile`. It shows the page, does the calculation and reads and writes the history.

2. **Data tier:** `db`, Postgres 17. It stores the history in the named volume `db-data`.
 
The browser is the client. It is not part of the stack. A third tier, an nginx proxy in front of `app`, would be the optional bonus. We do not have it.
 
## Who talks to whom
 
- **Browser → `app`:** the browser opens http://localhost:8080. Docker forwards port 8080 on the laptop to port 8000 in the `app` container (`ports: "8080:8000"`). Only `app` publishes a port.

- **`app` → `db`:** the app connects to `db:5432`, using the URL in `DATABASE_URL`. Inside the Compose network, `db` is the service name. `localhost` would mean the app container itself. `db` publishes no port, so it cannot be reached from the laptop directly, only from `app`.

- **`db` → volume `db-data`:** Postgres writes its files to `/var/lib/postgresql/data`, which is the volume. The volume outlives the container.
 
The browser never talks to the database. Only `app` does.
 
## Sketch

![sketch of our stack](image.png)

 