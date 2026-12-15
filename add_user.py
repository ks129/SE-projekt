"""
Kontaktivormi backend: add_user.py
Tegijad: Marten Leosk, Joosep Priske, Karlis Suvi

Mida see teeb:
Lisab uue administraatori, kes saab sõnumeid vaadata.

Käivitamisjuhend:
1. Ühendu serveriga: ssh karlissuvi@first.cs.ut.ee
2. Mine projekti kausta: cd SE-projekt
3. Käivita skript: /home/karlissuvi/.venv/bin/python3 add_user.py
4. Sisesta kasutajanimi ja parool.
5. Peaksid nägema "Kasutaja lisatud".
"""

import os
import sqlite3
import sys
from argon2 import PasswordHasher # parooli räsimine
from getpass import getpass # parooli sisestamine ilma, et see ekraanile ilmuks

username = input("Sisesta kasutajanimi: ").strip()
if not username:
    print("Kasutajanimi ei tohi olla tühi.")
    sys.exit(1) # lõpetab skripti, "lõppes veaga"

password = getpass("Sisesta parool: ")
if not password.strip():
    print("Parool ei tohi olla tühi.")
    sys.exit(1)

password_confirm = getpass("Sisesta parool uuesti: ")

if password != password_confirm:
    print("Paroolid ei kattu. Käivita skript uuesti.")
    sys.exit(1)

db_path = os.path.join(os.sep, "var", "lib", "web_data", "karlissuvi", "data.db")
con = sqlite3.connect(db_path)
cur = con.cursor()
ph = PasswordHasher()

try:
    cur.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)", # küsimärgid on kohatäited
        (username, ph.hash(password)) # ph.hash(password) räsib parooli
    )
except sqlite3.IntegrityError:
    print("Selle kasutajanimega kasutaja juba eksisteerib.")
    sys.exit(1)

con.commit()

print(f"Kasutaja (ID: {cur.lastrowid}) lisatud.") # lastrowid on viimase lisatud rea ID
con.close()
