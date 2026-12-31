import os, psycopg2
from flask import Flask, request

app = Flask(__name__)

# Optional: Map 2-letter CloudFront country codes if you ever put CloudFront in front
COUNTRY_MAP = {
    "IN": "India",
    "US": "United States",
    "GB": "United Kingdom",
    "DE": "Europe",
    "FR": "Europe",
    "NL": "Europe",
    "SG": "Singapore",
    "AU": "Australia",
}

def get_visitor_location():
    # 1. Check custom header injected by AWS WAF (e.g., "Europe", "India", "North America")
    waf_region = request.headers.get("x-amzn-waf-region")
    if waf_region:
        return waf_region.replace("-", " ").title()

    # 2. Fallback: Check CloudFront header if you use CloudFront later
    cf_country = request.headers.get("CloudFront-Viewer-Country")
    if cf_country:
        return COUNTRY_MAP.get(cf_country.upper(), cf_country.upper())

    return None

@app.get("/health")
def health():
    return "ok"

@app.get("/")
def home():
    conn = psycopg2.connect(
        host=os.environ["DB_HOST"],
        dbname="resume",
        user="appuser",
        password=os.environ["DB_PASSWORD"],
        connect_timeout=3
    )
    with conn, conn.cursor() as cur:
        cur.execute("CREATE TABLE IF NOT EXISTS visits(at timestamptz DEFAULT now())")
        cur.execute("INSERT INTO visits DEFAULT VALUES")
        cur.execute("SELECT count(*) FROM visits")
        n = cur.fetchone()[0]
    conn.close()

    location = get_visitor_location()
    footer = f"<footer><hr><p>Visiting from {location}</p></footer>" if location else ""

    return (
        f"<h1>Vaibhav Sonawane</h1>"
        f"<p>AWS certified Cloud Operations. Visits: {n}</p>"
        f"{footer}"
    )
