"""
Password Dictionary Generator
Algorithm:
  1. Start with a base wordlist (common words, names, etc.)
  2. Apply mutations:
       a. Original, Capitalized, UPPER
       b. Append numbers 0-99
       c. Append common symbols (!, @, #, $)
       d. Leet-speak substitutions (a->4, e->3, i->1, o->0, s->5)
       e. Combinations of the above
  3. Deduplicate and write to passwords.txt
"""

import itertools

BASE_WORDS = [
    "password", "admin", "welcome", "letmein", "monkey", "dragon",
    "master", "hello", "shadow", "sunshine", "princess", "football",
    "iloveyou", "superman", "batman", "michael", "jessica", "charlie",
    "donald", "qwerty", "abc123", "pass", "login", "secure", "secret",
    "summer", "winter", "spring", "autumn", "guitar", "matrix",
    "hunter", "ranger", "falcon", "eagle", "tiger", "lion", "cobra",
]

SYMBOLS = ["!", "@", "#", "$", "*"]

LEET_MAP = str.maketrans("aeilos", "431105")

def leet(word):
    return word.translate(LEET_MAP)

def generate():
    seen = set()
    passwords = []

    def add(p):
        if p not in seen:
            seen.add(p)
            passwords.append(p)

    for word in BASE_WORDS:
        variants = [
            word,
            word.capitalize(),
            word.upper(),
            leet(word),
            leet(word).capitalize(),
        ]

        for v in variants:
            add(v)
            # + numbers
            for n in range(100):
                add(f"{v}{n}")
                add(f"{n}{v}")
            # + symbols
            for sym in SYMBOLS:
                add(f"{v}{sym}")
                add(f"{v}{sym}1")
                add(f"{v}1{sym}")
            # + number + symbol combos
            for n in range(10):
                for sym in SYMBOLS:
                    add(f"{v}{n}{sym}")
                    add(f"{v}{sym}{n}")

    return passwords

if __name__ == "__main__":
    passwords = generate()
    with open("passwords.txt", "w") as f:
        f.write("\n".join(passwords))
    print(f"[+] Generated {len(passwords)} passwords -> passwords.txt")
