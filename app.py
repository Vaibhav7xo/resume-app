import os, psycopg2
from flask import Flask
app = Flask(__name__)

@app.get("/health")
def health():
    return "ok"

@app.get("/")
def home():
    conn = psycopg2.connect(host=os.environ["DB_HOST"], dbname="resume",
        user="appuser", password=os.environ["DB_PASSWORD"], connect_timeout=3)
    with conn, conn.cursor() as cur:
        cur.execute("CREATE TABLE IF NOT EXISTS visits(at timestamptz DEFAULT now())")
        cur.execute("INSERT INTO visits DEFAULT VALUES")
        cur.execute("SELECT count(*) FROM visits")
        n = cur.fetchone()[0]
    conn.close()
    return f"<h1>Vaibhav Sonawane</h1><p>AWS certified Cloud Operations. Visits: {n}</p>"
