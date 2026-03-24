"""
SHA-1 Hash Generator
Reads passwords.txt, computes SHA-1 for each, writes to hashes.txt
Format: one hash per line (hashcat raw format)
"""

import hashlib

INPUT  = "passwords.txt"
OUTPUT = "hashes.txt"

with open(INPUT, "r") as f:
    passwords = [line.strip() for line in f if line.strip()]

with open(OUTPUT, "w") as f:
    for p in passwords:
        h = hashlib.sha1(p.encode()).hexdigest()
        f.write(h + "\n")

print(f"[+] Hashed {len(passwords)} passwords -> {OUTPUT}")
