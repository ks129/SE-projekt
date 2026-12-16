#!/home/karlissuvi/.venv/bin/python3
"""
Kontaktivormi backend: submissions.py
Tegijad: Marten Leosk, Joosep Priske, Karlis Suvi

Mida see teeb:
Näitab administraatorile kõiki saadetud sõnumeid.

Käivitamisjuhend:
1. Loo endale kasutaja (vt faili add_user.py).
2. Ava terminal ja kirjuta (Windowsis curl.exe):
    curl -u kasutajanimi https://first.cs.ut.ee/~karlissuvi/cgi-bin/submissions.py
3. Sisesta parool. Kui kõik õnnestub, näed kõiki sõnumeid.
(Serverisse ülesseadmine on kirjeldatud failis README.md.)
"""

import base64 # sisselogimisandmete dekodeerimine
import json # vastuste muutmine JSON-iks
import os # keskonnamuutujad ja failiteed
import sqlite3 # andmebaasiga suhtlemine
import sys # skripti lõpetamine
from argon2 import PasswordHasher # parooli räsimine
from argon2.exceptions import VerificationError, InvalidHashError # parooli kontrollimisel tekkivad vead

DB_PATH = os.path.join(os.sep, "var", "lib", "web_data", "karlissuvi", "data.db") # os.sep teeb kindlaks, et failitee algab juurkaustast


def unauthorized():
    """Saadab vastuse 401 Unauthorized ja lõpetab skripti."""
    print("Status: 401 Unauthorized")
    print("Content-Type: application/json; charset=utf-8")
    print()
    print('{"error": "Autentimine ebaõnnestus"}')
    sys.exit(0) # lõpetab skripti


def method_not_allowed():
    """Saadab vastuse 405 Method Not Allowed, kui päring ei ole GET."""
    print("Status: 405 Method Not Allowed")
    print("Allow: GET")
    print("Content-Type: application/json; charset=utf-8")
    print()
    print('{"error": "Method not allowed"}')


def read_credentials():
    """Loeb päisest Authorization kasutajanime ja parooli ning tagastab need ennikuna.

    Kui päis puudub või on vigane, saadetakse vastus 401 ja skript lõpetatakse.
    """
    # Brauser saadab päise kujul: Authorization: Basic YWRtaW46cGFyb29sMTIz
    # kus pärast sõna "Basic" on "kasutajanimi:parool" base64-kujul.
    # Apache annab selle skriptile muutujana HTTP_AUTHORIZATION, aga ainult siis,
    # kui kaustas cgi-bin on .htaccess fail reaga "CGIPassAuth On". Muidu Apache
    # peidab päise ja siia jõuab tühi tekst.
    authorization = os.environ.get("HTTP_AUTHORIZATION", "")
    if not authorization or not authorization.startswith("Basic "):
        unauthorized()

    try:
        raw_credentials = base64.b64decode(authorization.removeprefix("Basic ")).decode('utf-8')
    except (ValueError, UnicodeDecodeError):
        unauthorized()

    parts = raw_credentials.split(":", 1) # tekst esimese kooloni kohast pooleks
    if len(parts) != 2: # peab olema täpselt kaks osa: kasutajanimi ja parool
        unauthorized()

    username, password = parts
    return username, password


def check_login(cur, username, password):
    """Kontrollib, kas selline kasutaja on olemas ja parool on õige.

    Kui kasutajat pole või parool on vale, saadetakse vastus 401 ja skript lõpetatakse.
    """
    ph = PasswordHasher() # räsija
    cur.execute("SELECT id, username, password_hash FROM users WHERE username = ?", (username,))
    user = cur.fetchone()

    if user is None:
        # Käivita ikkagi Argon2, et päringu pikkus ei jääks liiga lühikeseks
        ph.hash(password)
        unauthorized()

    try:
        ph.verify(user["password_hash"], password) # võtab varem räsitud parooli ja kontrollib, kas see vastab sisestatud paroolile
    except (VerificationError, InvalidHashError):
        unauthorized()


def get_submissions(cur):
    """Tagastab kõik saadetud sõnumid sõnastike järjendina, uuemad eespool."""
    cur.execute("SELECT id, name, email, subject, message, created_at FROM submissions ORDER BY created_at DESC, id DESC") # uuemad sõnumid eespool, kui ajahetk sama siis id järgi
    raw_data = cur.fetchall()

    data = [] # andmebaasi rida järjendisse
    for entry in raw_data:
        data.append({
            "id": int(entry["id"]),
            "name": entry["name"],
            "email": entry["email"],
            "subject": entry["subject"],
            "message": entry["message"],
            "created_at": entry["created_at"]
        })
    return data


def main():
    """Põhiprogramm: kontrollib sisselogimist ja väljastab kõik sõnumid JSON-ina."""
    method = os.environ.get("REQUEST_METHOD", "") # REQUEST_METHOD ütleb, kas tegu GET või POST või muu päringuga

    if method != "GET":
        method_not_allowed()
        return

    username, password = read_credentials()

    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row # lubab küsida veergu nime järgi
    cur = con.cursor()

    check_login(cur, username, password)

    # Sellest hetkest alates on garanteeritud kasutaja sisselogitus
    data = get_submissions(cur)

    print("Status: 200 OK") # päring õnnestus
    print("Content-Type: application/json; charset=utf-8")
    print()
    print(json.dumps({"count": len(data), "submissions": data}))
    con.close() # sulgeb andmebaasiühenduse


if __name__ == "__main__":
    main()
