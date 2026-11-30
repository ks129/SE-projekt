#!/home/karlissuvi/.venv/bin/python3

import json
import os
import re
import sqlite3
import sys

REQUIRED_FIELDS = ["name", "email", "message"]
FIELDS = REQUIRED_FIELDS + ["subject"]
EMAIL_REGEX = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,14}"

def bad_request(content):
    print("Status: 400 Bad Request")
    print("Content-Type: application/json; charset=utf-8")
    print()
    print(content)
    sys.exit(0)


method = os.environ.get("REQUEST_METHOD", "")

if method != "POST":
    print("Status: 405 Method Not Allowed")
    print("Allow: POST")
    print("Content-Type: application/json; charset=utf-8")
    print()
    print('{"errors": {"_form": "Method not allowed."}}')
else:
    try:
        content_length = int(os.environ.get("CONTENT_LENGTH", 0))
    except ValueError:
        bad_request('{"errors": {"_form": "Päringu sisu pikkus ei ole korrektne number."}}')

    try:
        raw_data = sys.stdin.buffer.read(content_length).decode("utf-8")
        data = json.loads(raw_data)
    except (json.JSONDecodeError, UnicodeDecodeError):
        bad_request('{"errors": {"_form": "Päringu keha peab olema JSON."}}')

    if not isinstance(data, dict):
        bad_request('{"errors": {"_form": "Päringu keha peab olema JSON."}}')

    errors = {}
    for field in FIELDS:
        if field in data and not isinstance(data[field], str) and not (field == "subject" and data[field] is None):
            errors[field] = "See väli peab olema sõnetüüpi."

    for field in REQUIRED_FIELDS:
        if field not in errors and (field not in data or not data[field].strip()):
            errors[field] = "See väli on nõutud."

    if "email" not in errors and "email" in data and not re.fullmatch(EMAIL_REGEX, str(data["email"])):
        errors["email"] = "E-posti aadress peab olema kujul nimi@domeen.ee."
    
    if errors:
        bad_request(json.dumps({"errors": errors}))

    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "data.db")
    con = sqlite3.connect(db_path)
    cur = con.cursor()

    cur.execute("""
INSERT INTO submissions (name, email, message, subject)
VALUES (?, ?, ?, ?)
""", (data["name"], data["email"], data["message"], data.get("subject")))

    con.commit()
    print("Status: 201 Created")
    print("Content-Type: application/json; charset=utf-8")
    print()
    print(json.dumps({"id": cur.lastrowid}))
    con.close()
