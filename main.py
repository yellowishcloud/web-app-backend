import os
import psycopg2
from fastapi import FastAPI

DB_HOST = os.getenv("DB_HOST", "postgres")
DB_NAME = os.getenv("POSTGRES_DB", "appdb")
DB_USER = os.getenv("POSTGRES_USER", "appuser")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "apppass123")

app = FastAPI()

def get_conn():
    return psycopg2.connect(host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASS)

@app.get("/healthz")
def healthz():
    return {"ok": True}

# Serve at "/" so your existing nginx config (/api -> proxy_pass http://backend/) works
@app.get("/")
def root():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("""
              CREATE TABLE IF NOT EXISTS hits (
                id SERIAL PRIMARY KEY,
                ts TIMESTAMPTZ DEFAULT now()
              );
            """)
            cur.execute("INSERT INTO hits DEFAULT VALUES;")
            cur.execute("SELECT COUNT(*) FROM hits;")
            n = cur.fetchone()[0]
    return {"msg": "Hello from backend v2", "hits": n}