#!/usr/bin/env python3
"""Creates auth.js containing a SALTED HASH of the page password (never the password itself).
Run:  python3 set-password.py      (it asks for the password; nothing is echoed)
Then commit + push auth.js.  Use the same ITER value as the page expects (auth.js carries it).
"""
import getpass, hashlib, json, os, sys

ITER = 200_000
pw = os.environ.get("HH_PASSWORD") or getpass.getpass("New page password: ")
if len(pw) < 4:
    sys.exit("Password too short")
salt = os.urandom(16)
h = hashlib.pbkdf2_hmac("sha256", pw.encode(), salt, ITER, 32)
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "auth.js"), "w") as f:
    f.write("// Salted PBKDF2-SHA256 hash of the page password. The password itself is NOT stored here.\n")
    f.write("window.HH_AUTH = " + json.dumps({"salt": salt.hex(), "iter": ITER, "hash": h.hex()}, indent=2) + ";\n")
print("auth.js written")
