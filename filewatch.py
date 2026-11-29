import hashlib
import os

def hash_file(path):
    sha256 = hashlib.sha256()
    try:
        with open(path, "rb") as f:
            while chunk := f.read(4096):
                sha256.update(chunk)
        return sha256.hexdigest()
    except FileNotFoundError:
        print(f"Missing file: {path}")
    except PermissionError:
        print(f"Cannot read file: {path}")
    return None

folder = "test_folder"
for name in sorted(os.listdir(folder)):
    path = os.path.join(folder, name)
    if os.path.isfile(path):
        h = hash_file(path)
        if h:
            print(f"{name}: {h}")