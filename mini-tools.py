import base64
import hashlib
import secrets
import string


def generate_password(length=16):
    chars = string.ascii_letters + string.digits + "!@#$%^&*_-"
    return "".join(secrets.choice(chars) for _ in range(length))


def show_hashes(text):
    data = text.encode()
    print("md5   :", hashlib.md5(data).hexdigest())
    print("sha256:", hashlib.sha256(data).hexdigest())


def menu():
    print("=== mini-tools ===")
    print("1. Buat password")
    print("2. Hash teks (MD5/SHA256)")
    print("3. Base64 encode")
    print("4. Base64 decode")
    print("0. Keluar")


def main():
    while True:
        menu()
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            n = input("Panjang password (default 16): ").strip()
            length = int(n) if n else 16
            print("Password:", generate_password(length))
        elif pilih == "2":
            text = input("Teks: ")
            show_hashes(text)
        elif pilih == "3":
            text = input("Teks: ")
            print(base64.b64encode(text.encode()).decode())
        elif pilih == "4":
            text = input("Base64: ")
            try:
                print(base64.b64decode(text.encode()).decode())
            except Exception:
                print("Input base64 tidak valid.")
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak dikenal.")
        print()


if __name__ == "__main__":
    main()
