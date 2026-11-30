#!/home/karlissuvi/.venv/bin/python3

import base64
import json
import os
import sqlite3
import sys
from argon2 import PasswordHasher
from argon2.exceptions import VerificationError, InvalidHashError

method = os.environ.get("REQUEST_METHOD", "")

if method != "GET":
    print("Status: 405 Method Not Allowed")
    print("Allow: GET")
    print("Content-Type: application/json; charset=utf-8")
    print()
    print('{"error": "Method not allowed"}')
else:
    authorization = os.environ.get("HTTP_AUTHORIZATION", "")
    if not authorization or not authorization.startswith("Basic "):
        print("Status: 401 Unauthorized")
        print("Content-Type: application/json; charset=utf-8")
        print()
        print('{"error": "Autentimine ebaõnnestus"}')
        sys.exit(0)

    try:
        raw_credentials = base64.b64decode(authorization.removeprefix("Basic ")).decode('utf-8')
    except (ValueError, UnicodeDecodeError):
        print("Status: 401 Unauthorized")
        print("Content-Type: application/json; charset=utf-8")
        print()
        print('{"error": "Autentimine ebaõnnestus"}')
        sys.exit(0)

    parts = raw_credentials.split(":", 1)
    if len(parts) != 2:
        print("Status: 401 Unauthorized")
        print("Content-Type: application/json; charset=utf-8")
        print()
        print('{"error": "Autentimine ebaõnnestus"}')
        sys.exit(0)

    ph = PasswordHasher()
    username, password = parts
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "data.db")
    con = sqlite3.connect(db_path)
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("SELECT id, username, password_hash FROM users WHERE username = ?", (username,))
    user = cur.fetchone()

    if user is None:
        # Käivita ikkagi Argon2, et päringu pikkus ei jääks liiga lühikeseks
        ph.hash(password)
        print("Status: 401 Unauthorized")
        print("Content-Type: application/json; charset=utf-8")
        print()
        print('{"error": "Autentimine ebaõnnestus"}')
        sys.exit(0)

    try:
        ph.verify(user["password_hash"], password)
    except (VerificationError, InvalidHashError):
        print("Status: 401 Unauthorized")
        print("Content-Type: application/json; charset=utf-8")
        print()
        print('{"error": "Autentimine ebaõnnestus"}')
        sys.exit(0)

    # Sellest hetkest alates on garanteeritud kasutaja sisselogitus
    cur.execute("SELECT id, name, email, subject, message, created_at FROM submissions ORDER BY created_at DESC, id DESC")
    raw_data = cur.fetchall()

    data = []
    for entry in raw_data:
        data.append({
            "id": int(entry["id"]),
            "name": entry["name"],
            "email": entry["email"],
            "subject": entry["subject"],
            "message": entry["message"],
            "created_at": entry["created_at"]
        })

    print("Status: 200 OK")
    print("Content-Type: application/json; charset=utf-8")
    print()
    print(json.dumps({"count": len(data), "submissions": data}))
    con.close()
