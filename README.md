# FileWatch: File Integrity Monitor

A Python tool that calculates SHA-256 hashes for files, so any change to a file can be detected.

## Legal and Ethical Note

Scanning or attacking systems you do not own or have written permission to test is illegal. This tool only monitors my own test folder.

## How It Works

A cryptographic hash turns a file's contents into a fixed-length fingerprint. The same content always gives the same hash. Changing even one character gives a completely different hash. This is the foundation of file integrity checking.

## Setup

1. Install Python 3.
2. Create a folder called `test_folder` next to `filewatch.py` and add a few small text files.

## Usage

    python filewatch.py

The script prints the SHA-256 hash of every file in `test_folder`. Files are read in 4096-byte chunks, so it also works for large files. Missing or unreadable files are reported without crashing the script.

## Demo

Changing one character in `a.txt` changes its hash completely, while the other files stay the same. See the screenshots in this repo.
![alt text](<Screenshot 2026-11-29 141821.png>)**before ![alt text](<Screenshot 2026-11-29 142321.png>)**after ![alt text](<Screenshot 2026-11-29 142449.png>)**certutil
## Week 2: PassGuard
Estimates password entropy (length * log2(pool_size)) and detects
common words, keyboard sequences, repeated characters and years.
Run: python passguard.py
Test: pytest -v
## Week 3: Safe Breach Check (k-anonymity)

PassGuard now checks whether a password appeared in known data breaches using the Have I Been Pwned range API, **without ever sending the password**.

### How it works
1. Hash the password with SHA-1.
2. Send only the first 5 characters of the hash (the prefix) to the API.
3. The API returns all leaked hash suffixes starting with that prefix.
4. The suffix is matched locally, so the full hash never leaves the computer.

### Run
pip install requests
python passguard.py

### Tests (work offline, network is mocked)
python -m unittest -v

### Error handling
If offline or the request times out (5 seconds), the tool shows a friendly message instead of crashing.

## Week 4: Passphrase Generator and Web UI

### Features
- Generates passphrases (3 to 10 words) with a custom separator, optional capital letters and an optional number
- Web UI (Streamlit) to check a password: rating, entropy, time to crack and breach status
- Every generated passphrase is run through the strength and breach checks

### How it works
- Words are picked with Python's `secrets.choice`, not `random`. `secrets` is designed for security, while `random` is predictable.
- The word list has 256 words, so each word adds 8 bits of entropy. 5 words gives 40 bits, and 8 words gives 64 bits.
- Breach check: only the first 5 characters of the password's SHA-1 hash are sent (k-anonymity), so the password never leaves your computer.

### Privacy notes
- The password box is hidden (`type="password"`).
- Passwords are never logged or written to files. A test checks that the app has no logging or file writes.
- Use sample passwords only when demoing.

### Setup
pip install -r requirements.txt
python -m streamlit run app.py

### Tests
python -m unittest -v

### Screenshots
![Tests passing](week4-tests.png)
![Breached password](week4-breached.png)
![Generated passphrase](week4-generator.png)