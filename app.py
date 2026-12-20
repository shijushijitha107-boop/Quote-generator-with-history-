r"""Quote Generator with History (starter). Complete every TODO, then delete the TODO comments.

Run it:
    Windows:        python -m venv .venv
                    .venv\Scripts\python -m pip install -r requirements.txt
                    .venv\Scripts\python app.py
    macOS / Linux:  python3 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt
                    .venv/bin/python app.py
Use the practice API instead of the real one (see api_notes.md):
    PowerShell:     $env:QUOTES_API = "http://127.0.0.1:5055/quotes/random"; .venv\Scripts\python app.py
    macOS / Linux:  QUOTES_API=http://127.0.0.1:5055/quotes/random .venv/bin/python app.py
"""
import os
import sqlite3
from contextlib import closing
from pathlib import Path

import requests
from flask import Flask, jsonify

QUOTES_API = os.environ.get("QUOTES_API", "https://dummyjson.com/quotes/random")
TIMEOUT_SECONDS = 5
DB_PATH = Path(__file__).with_name("quotes.db")

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with closing(get_db()) as conn, conn:
        # TODO: create a history table with id, text, author, fetched_at (default CURRENT_TIMESTAMP)
        #       and UNIQUE (text, author), so the database itself refuses a second copy (no_duplicates.md)
        pass


def fetch_quote():
    """Returns {"text": ..., "author": ...}. Raises an exception if the API fails in any way."""
    # TODO: requests.get(QUOTES_API, timeout=TIMEOUT_SECONDS); call raise_for_status();
    #       read .json() and return the "quote" and "author" fields as text and author
    raise NotImplementedError("fetch_quote is not written yet")


def save_quote(quote):
    # TODO: INSERT OR IGNORE INTO history (text, author) VALUES (?, ?)
    pass


def last_quotes(limit=10):
    # TODO: return the last `limit` quotes (newest first) as a list of dicts
    return []


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.get("/api/quote")
def new_quote():
    try:
        quote = fetch_quote()
    except Exception as err:   # TODO: catch only requests.RequestException and ValueError (timeouts_and_errors.md)
        app.logger.warning("quotes API failed: %s", err)
        return jsonify({"error": "We could not get a new quote right now. Please try again.", "history": last_quotes()}), 502
    save_quote(quote)
    return jsonify({"quote": quote, "history": last_quotes()})


@app.get("/api/history")
def history():
    return jsonify(last_quotes())


init_db()

if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", "5000")))
