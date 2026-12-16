#!/home/karlissuvi/.venv/bin/python3
"""
Kontaktivormi backend: contact.py
Tegijad: Marten Leosk, Joosep Priske, Karlis Suvi

Mida see teeb:
Võtab vastu kontaktivormi sõnumi, kontrollib andmed üle
ja salvestab need andmebaasi.

Käivitamisjuhend:
1. Ava leht https://first.cs.ut.ee/~karlissuvi/
2. Täida kontaktivorm ja vajuta "Saada".
3. Kui kõik õnnestus, saad vastuseks 201 ja sõnumi numbri.
(Serverisse ülesseadmine on kirjeldatud failis README.md.)
"""

import json # JSON-teksti lugemine ja kirjutamine
import os # keskkonnamuutujad ja failiteed
import re # regulaaravaldised(e-posti kontroll)
import sqlite3 # andmebaasiga suhtlemine
import sys # saadetud andmete lugemine ja skripti lõpetamine

REQUIRED_FIELDS = ["name", "email", "message"]
FIELDS = REQUIRED_FIELDS + ["subject"]
EMAIL_REGEX = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,14}"
DB_PATH = os.path.join(os.sep, "var", "lib", "web_data", "karlissuvi", "data.db") # os.sep teeb kindlaks, et failitee algab juurkaustast


def bad_request(content):
    """Saadab vastuse 400 Bad Request koos antud JSON-tekstiga ja lõpetab skripti."""
    print("Status: 400 Bad Request")
    print("Content-Type: application/json; charset=utf-8")
    print()
    print(content)
    sys.exit(0)


def method_not_allowed():
    """Saadab vastuse 405 Method Not Allowed, kui päring ei ole POST."""
    print("Status: 405 Method Not Allowed")
    print("Allow: POST")
    print("Content-Type: application/json; charset=utf-8")
    print()
    print('{"errors": {"_form": "Method not allowed."}}')


def read_json_body():
    """Loeb päringu keha standardsisendist ja tagastab selle sõnastikuna.

    Vigase sisendi korral saadetakse vastus 400 ja skript lõpetatakse.
    """
    try:
        content_length = int(os.environ.get("CONTENT_LENGTH", 0)) # mitu baiti andmeid saadeti
    except ValueError:
        bad_request('{"errors": {"_form": "Päringu sisu pikkus ei ole korrektne number."}}')

    try:
        raw_data = sys.stdin.buffer.read(content_length).decode("utf-8")
        data = json.loads(raw_data) # json.loads muudab JSON teksti sõnastikuks
    except (json.JSONDecodeError, UnicodeDecodeError):
        bad_request('{"errors": {"_form": "Päringu keha peab olema JSON."}}')

    if not isinstance(data, dict): # päringu keha peab olema sõnastik
        bad_request('{"errors": {"_form": "Päringu keha peab olema JSON."}}')

    return data


def validate(data):
    """Kontrollib vormi andmed üle.

    Tagastab sõnastiku, kus võti on välja nimi ja väärtus veateade.
    Kui vigu pole, on sõnastik tühi.
    """
    errors = {}
    for field in FIELDS:
        if field in data and not isinstance(data[field], str) and not (field == "subject" and data[field] is None): # kontroll kas väljad on sõnetüüpi
            errors[field] = "See väli peab olema sõnetüüpi."

    for field in REQUIRED_FIELDS:
        if field not in errors and (field not in data or not data[field].strip()): # kontroll kas kohustuslikud väljad on mitte tühjad
            errors[field] = "See väli on nõutud."

    if "email" not in errors and "email" in data and not re.fullmatch(EMAIL_REGEX, str(data["email"])): # kontroll kas e-posti aadress on korrektne
        errors["email"] = "E-posti aadress peab olema kujul nimi@domeen.ee."

    return errors


def save_submission(data):
    """Salvestab sõnumi andmebaasi tabelisse submissions ja tagastab uue rea ID."""
    con = sqlite3.connect(DB_PATH) # avab ühenduse andmebaasiga
    cur = con.cursor()

    cur.execute("""
INSERT INTO submissions (name, email, message, subject)
VALUES (?, ?, ?, ?)
""", (data["name"], data["email"], data["message"], data.get("subject"))) # küsimärgid on kohatäited, andmed sisestatakse eraldi

    con.commit() # muudatused salvestatakse andmebaasi
    new_id = cur.lastrowid # uue rea number
    con.close()
    return new_id


def main():
    """Põhiprogramm: võtab vastu POST-päringu, kontrollib andmed ja salvestab sõnumi."""
    method = os.environ.get("REQUEST_METHOD", "") # REQUEST_METHOD ütleb, kas tegu GET või POST või muu päringuga

    if method != "POST": # vormi saatmine peab olema POST
        method_not_allowed()
        return

    data = read_json_body()

    errors = validate(data)
    if errors: # kui sõnastik errors on tühi siis siia ei minda
        bad_request(json.dumps({"errors": errors}))

    new_id = save_submission(data)

    print("Status: 201 Created") # 201 tähendab, et päring õnnestus ja uus asi loodi
    print("Content-Type: application/json; charset=utf-8")
    print()
    print(json.dumps({"id": new_id})) # annab vastuseks uue rea numbri


if __name__ == "__main__":
    main()
