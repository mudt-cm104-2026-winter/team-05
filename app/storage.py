import os
import psycopg
from psycopg.rows import dict_row


def _get_conninfo() -> str:
    database_url = os.getenv("DATABASE_URL")
    if database_url:
        return database_url

    host = os.getenv("DB_HOST", "db")
    port = os.getenv("DB_PORT", "5432")
    dbname = os.getenv("POSTGRES_DB", "app")
    user = os.getenv("POSTGRES_USER", "postgres")
    password = os.getenv("POSTGRES_PASSWORD", "")
    return f"host={host} port={port} dbname={dbname} user={user} password={password}"


def init_db() -> None:
    with psycopg.connect(_get_conninfo()) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS entries (
                    id SERIAL PRIMARY KEY,
                    num1 DOUBLE PRECISION NOT NULL,
                    op TEXT NOT NULL,
                    num2 DOUBLE PRECISION NOT NULL,
                    result DOUBLE PRECISION NOT NULL,
                    expression TEXT NOT NULL
                )
                """
            )
        conn.commit()


def all_entries():
    init_db()
    with psycopg.connect(_get_conninfo(), row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id, num1, op, num2, result, expression FROM entries ORDER BY id ASC"
            )
            return [dict(row) for row in cur.fetchall()]


def add_entry(num1, op, num2, result):
    init_db()
    expression = f"{num1} {op} {num2} = {result}"
    with psycopg.connect(_get_conninfo(), row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO entries (num1, op, num2, result, expression)
                VALUES (%s, %s, %s, %s, %s)
                RETURNING id, num1, op, num2, result, expression
                """,
                (num1, op, num2, result, expression),
            )
            row = cur.fetchone()
        conn.commit()
        return dict(row)


def clear_entries():
    init_db()
    with psycopg.connect(_get_conninfo()) as conn:
        with conn.cursor() as cur:
            cur.execute("TRUNCATE TABLE entries RESTART IDENTITY")
        conn.commit()


def delete_entry(entry_id: int) -> None:
    init_db()
    with psycopg.connect(_get_conninfo()) as conn:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM entries WHERE id = %s", (entry_id,))
        conn.commit()   