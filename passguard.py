import math
import re
import string
from pathlib import Path
from breach_check import report


COMMON_FILE = Path(__file__).with_name("common.txt")
KEYBOARD_SEQS = ["qwerty", "asdf", "zxcv", "qazwsx", "1qaz", "1234", "4321", "abcd"]
LEVELS = ["Weak", "Medium", "Strong"]


def load_common(path=COMMON_FILE):
    with open(path, encoding="utf-8") as f:
        return {line.strip().lower() for line in f if line.strip()}


def pool_size(password):
    pool = 0
    if any(c in string.ascii_lowercase for c in password):
        pool += 26
    if any(c in string.ascii_uppercase for c in password):
        pool += 26
    if any(c in string.digits for c in password):
        pool += 10
    if any(c in string.punctuation for c in password):
        pool += len(string.punctuation)
    return pool


def estimate_entropy(password):
    pool = pool_size(password)
    if not password or pool == 0:
        return 0.0
    return round(len(password) * math.log2(pool), 2)


def detect_patterns(password, common=None):
    common = load_common() if common is None else common
    low = password.lower()
    found = []
    for word in common:
        if word in low:
            found.append(f"common word '{word}'")
            break
    for seq in KEYBOARD_SEQS:
        if seq in low:
            found.append(f"keyboard/sequence '{seq}'")
            break
    if re.search(r"(.)\1{2,}", password):
        found.append("repeated characters")
    if re.search(r"(?:19|20)\d{2}", password):
        found.append("year pattern")
    return found


def rate(password, common=None):
    bits = estimate_entropy(password)
    patterns = detect_patterns(password, common)
    if bits < 28:
        level = 0
    elif bits < 60:
        level = 1
    else:
        level = 2
    level = max(0, level - len(patterns))
    return {"entropy_bits": bits, "patterns": patterns, "rating": LEVELS[level]}


def crack_time(bits, guesses_per_sec=1e9):
    seconds = (2 ** bits) / 2 / guesses_per_sec
    units = [("years", 31536000), ("days", 86400), ("hours", 3600),
             ("minutes", 60), ("seconds", 1)]
    if seconds < 1:
        return "less than a second"
    for name, size in units:
        if seconds >= size:
            return f"about {seconds / size:,.0f} {name}"


if __name__ == "__main__":
    pw = input("Password: ")
    r = rate(pw)
    print(f"Entropy: {r['entropy_bits']} bits")
    print(f"Patterns: {', '.join(r['patterns']) or 'none'}")
    print(f"Rating: {r['rating']}")
    print(f"Time to crack: {crack_time(r['entropy_bits'])}")
    print(f"Breaches check: {report(pw)}")
    