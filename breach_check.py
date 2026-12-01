"""Safe breach check using the Have I Been Pwned range API (k-anonymity)."""
import hashlib
import sys
from getpass import getpass

import requests

API_URL = "https://api.pwnedpasswords.com/range/"
TIMEOUT = 5  # seconds


def sha1_hash(password: str) -> str:
    """Return the uppercase SHA-1 hex digest of a password."""
    return hashlib.sha1(password.encode()).hexdigest().upper()


def split_hash(hash_hex: str):
    """Split into (5-char prefix, remaining suffix)."""
    return hash_hex[:5], hash_hex[5:]


def fetch_range(prefix: str) -> str:
    """Send ONLY the prefix to the API and return the response text."""
    url = API_URL + prefix
    # print(url)  # dev check: URL must contain only the prefix
    response = requests.get(url, timeout=TIMEOUT)
    response.raise_for_status()
    return response.text


def find_count(body: str, suffix: str) -> int:
    """Look for our suffix in the 'SUFFIX:COUNT' lines; 0 if absent."""
    for line in body.splitlines():
        candidate, _, count = line.partition(":")
        if candidate.strip().upper() == suffix:
            return int(count.strip())
    return 0


def check_breach(password: str):
    """Return breach count, or None if the check could not be completed."""
    prefix, suffix = split_hash(sha1_hash(password))
    try:
        body = fetch_range(prefix)
    except requests.exceptions.RequestException:
        return None
    return find_count(body, suffix)


def report(password: str) -> str:
    count = check_breach(password)
    if count is None:
        return "Could not check breaches right now (offline or timeout). Try again later."
    if count > 0:
        return f"Breached! This password appeared {count:,} times in known breaches."
    return "Not found in known breaches."


if __name__ == "__main__":
    pw = sys.argv[1] if len(sys.argv) > 1 else getpass("Password: ")
    print(report(pw))