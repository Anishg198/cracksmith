"""
Success Rate Calculator
After running hashcat, it outputs cracked results.
This script computes what % of hashes were cracked.

Usage:
  python calc_success.py hashes.txt hashcat_output.txt
"""

import sys

if len(sys.argv) != 3:
    print("Usage: python calc_success.py <hashes_file> <hashcat_output>")
    sys.exit(1)

with open(sys.argv[1]) as f:
    total = sum(1 for line in f if line.strip())

with open(sys.argv[2]) as f:
    # hashcat potfile / outfile format: hash:password
    cracked = sum(1 for line in f if ":" in line.strip())

rate = (cracked / total * 100) if total else 0
print(f"[+] Total hashes : {total}")
print(f"[+] Cracked      : {cracked}")
print(f"[+] Success rate : {rate:.2f}%")
