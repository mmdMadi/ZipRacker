# ZipRacker

A simple ZIP file password cracker that attempts to unlock a password-protected ZIP archive by testing passwords from a wordlist.

## Requirements

- Python 3.7+
- pyzipper

## Installation

```bash
pip install -r requirements.txt
```

## Usage

1. Place your target ZIP file in the project root and update the `ZIP_FILE` variable in `main.py`.
2. Create a `passwords.txt` file with one password per line.
3. Run the script:

```bash
python main.py
```

## How It Works

- Reads passwords from `passwords.txt` line by line.
- Attempts to extract the ZIP file using each password.
- Reports the correct password if found, or notifies that no match was found.

## License

MIT


---

## ☕ Support This Project

If you find this project useful, you can support my work by sending a **BEP-20 (BNB Smart Chain)** donation to:

**BEP-20 Address:** `0xcf61aab37753ddc4651d275a737d023fbfdc9dda`

![Donate QR](donate.png)

Thanks for your support! ❤️
