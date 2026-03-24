# Cracksmith

A password dictionary attack toolkit built to demonstrate how weak passwords are cracked. The project generates a wordlist from common base passwords, hashes them with SHA-1, feeds them into Hashcat, and measures how many hashes get cracked — simulating a real-world dictionary attack.

---

## How It Works

The workflow runs in three stages:

### Stage 1 — Dictionary Generation (`gen_dict.py`)

Starts from a set of 33 commonly used base words (`password`, `admin`, `welcome`, `letmein`, `dragon`, etc.) and systematically mutates each one to build a large, realistic wordlist:

- **Case variants** — lowercase, Capitalized, UPPERCASE
- **Leet-speak substitutions** — `a→4`, `e→3`, `i→1`, `o→0`, `s→5`, `l→1`
- **Numeric suffixes** — appends `0` through `99`
- **Symbol suffixes** — appends `!`, `@`, `#`, `$`, `*`
- **Combined mutations** — number + symbol pairs

Duplicates are removed with a set. The result is ~53,549 unique candidate passwords written to `passwords.txt`.

### Stage 2 — Hash Generation (`gen_hashes.py`)

Reads every password from `passwords.txt` and computes its SHA-1 hash using Python's `hashlib`. The hashes (no plaintexts) are written to `hashes.txt`. This simulates a leaked hash database — the kind an attacker would actually work against.

### Stage 3 — Crack Rate Evaluation (`calc_success.py`)

After running Hashcat against `hashes.txt`, this script compares the original hash list against Hashcat's output file (format: `hash:plaintext`) and reports:

- Total hashes attempted
- Number of hashes cracked
- Success rate (%)

---

## Running the Scripts

> Requires Python 3 only — no external dependencies.

```bash
# Step 1: Build the wordlist
python gen_dict.py

# Step 2: Generate SHA-1 hashes from the wordlist
python gen_hashes.py

# Step 3: Run Hashcat against hashes.txt (external step)
# Example:
# hashcat -m 100 hashes.txt passwords.txt

# Step 4: Evaluate the crack rate
python calc_success.py hashes.txt hashcat_output.txt
```

---

## Results

Out of ~53,549 generated hashes, Hashcat was able to crack the vast majority using the same wordlist — demonstrating that predictable password patterns (common words + numbers/symbols) offer very little real-world security even when hashed.

---

## Key Takeaway

Even with SHA-1 hashing, passwords built from dictionary words with simple mutations are highly vulnerable. This project shows why password policies that rely on "add a number and a symbol" are insufficient against a prepared attacker with a targeted wordlist.
