#!/home/karlissuvi/.venv/bin/python3
"""
Kontaktivormi backend: status.py
Tegijad: Marten Leosk, Joosep Priske, Karlis Suvi

Mida see teeb:
Ütleb, kas backend töötab.

Käivitamisjuhend:
1. Ava brauseris https://first.cs.ut.ee/~karlissuvi/cgi-bin/status.py
2. Kui näed teksti "Backend is running!", on kõik korras.
"""

import os


def main():
    """Põhiprogramm: vastab GET-päringule tekstiga, et backend töötab."""
    method = os.environ.get("REQUEST_METHOD", "") # REQUEST_METHOD ütleb, kas tegu GET või POST või muu päringuga

    if method != "GET":
        print("Status: 405 Method Not Allowed")
        print("Allow: GET")
        print("Content-Type: text/html; charset=utf-8")
        print()
        print("<h1>405 Method Not Allowed</h1>")
    else:
        print("Status: 200 OK")
        print("Content-Type: text/html; charset=utf-8")
        print()
        print("<h1>Backend is running!</h1>")


if __name__ == "__main__":
    main()
