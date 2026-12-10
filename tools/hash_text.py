import hashlib
import sys


def show_hashes(text: str) -> None:
    data = text.encode()
    print("md5   :", hashlib.md5(data).hexdigest())
    print("sha256:", hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python tools/hash_text.py \"text\"")
        sys.exit(1)
    show_hashes(sys.argv[1])
