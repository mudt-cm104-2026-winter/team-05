# Operations
 
## Which services, and what each is for
 
Our stack has two services. `app` is our calculator: a FastAPI app built from our `Dockerfile`, reachable at http://localhost:8080. `db` is a Postgres 17 database that stores the history of calculations. `db` starts first (`depends_on`), and if `app` crashes because Postgres is not ready yet, Docker starts it again (`restart: on-failure`).
 
## Where the data lives, and why it survives down and up
 
The history is in Postgres, and Postgres keeps its files in `/var/lib/postgresql/data` inside the `db` container. That folder is the named volume `db-data`. `docker compose down` removes the containers but not the volume, so after `docker compose up -d` the new `db` container finds the same data. Only `docker compose down -v` deletes the volume, and with it all history.
 
## Where the passwords come from
 
The password is in no file in Git. `compose.yaml` only says `${POSTGRES_PASSWORD}`. Compose reads the value from `.env` next to it, which is in `.gitignore`. `.env.example` is committed and shows which values to set: after a fresh clone, `cp .env.example .env` and put in your own password. Compose passes it to `db` (as `POSTGRES_PASSWORD`) and to `app` (inside `DATABASE_URL`). With `:?`, Compose stops with a clear message if the value is missing.