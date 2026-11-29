import os
import sqlite3
import sys
from argon2 import PasswordHasher
from getpass import getpass

username = input("Sisesta kasutajanimi: ").strip()
if not username:
    print("Kasutajanimi ei tohi olla tühi.")
    sys.exit(1)

password = getpass("Sisesta parool: ")
if not password.strip():
    print("Parool ei tohi olla tühi.")
    sys.exit(1)

password_confirm = getpass("Sisesta parool uuesti: ")

if password != password_confirm:
    print("Paroolid ei kattu. Käivita skript uuesti.")
    sys.exit(1)

db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "data.db")
con = sqlite3.connect(db_path)
cur = con.cursor()
ph = PasswordHasher()

try:
    cur.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        (username, ph.hash(password))
    )
except sqlite3.IntegrityError:
    print("Selle kasutajanimega kasutaja juba eksisteerib.")
    sys.exit(1)

con.commit()

print(f"Kasutaja (ID: {cur.lastrowid}) lisatud.")
con.close()
