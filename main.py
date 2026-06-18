import pyzipper
from pathlib import Path

ZIP_FILE = "username&password_final.zip"
PASSWORD_LIST = "passwords.txt"

def test_password(zip_path, password):
    try:
        with pyzipper.AESZipFile(zip_path) as zf:
            zf.extractall(
                path="temp_extract",
                pwd=password.encode("utf-8")
            )
        return True
    except Exception:
        return False


def main():
    zip_path = Path(ZIP_FILE)

    if not zip_path.exists():
        print("ZIP file not found.")
        return

    with open(PASSWORD_LIST, "r", encoding="utf-8", errors="ignore") as f:
        passwords = [line.strip() for line in f if line.strip()]

    total = len(passwords)

    for i, password in enumerate(passwords, start=1):
        print(f"[{i}/{total}] Testing: {password}")

        if test_password(zip_path, password):
            print("\n=================================")
            print(f"Password found: {password}")
            print("=================================")
            return

    print("\nPassword was not found in the list.")


if __name__ == "__main__":
    main()