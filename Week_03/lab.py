"""Six local workshop demonstrations and an optional authenticator-app check."""

import argparse
import hashlib
import hmac
import math
import secrets
import string
import time

import bcrypt
import pyotp
import qrcode

COMMON_PASSWORDS = {"password", "123456", "qwerty", "password123"}
CHARACTER_SETS = (
    string.ascii_lowercase,
    string.ascii_uppercase,
    string.digits,
    string.punctuation,
)


def strength(password):
    """Return a classroom strength score and an ASCII search-space estimate."""
    used_sets = [group for group in CHARACTER_SETS if any(c in group for c in password)]
    score = int(len(password) >= 8) + int(len(password) >= 12) + len(used_sets)
    if password.lower() in COMMON_PASSWORDS:
        score = 0
    if any(
        c not in string.ascii_letters + string.digits + string.punctuation
        for c in password
    ):
        return score, None
    alphabet_size = sum(map(len, used_sets))
    estimate = len(password) * math.log2(alphabet_size) if alphabet_size else 0.0
    return score, estimate


def password_bytes(password):
    """Validate bcrypt's input boundary in UTF-8 bytes."""
    if not isinstance(password, str) or not password:
        return None
    try:
        encoded = password.encode("utf-8")
    except UnicodeEncodeError:
        return None
    return encoded if len(encoded) <= 72 else None


class Authentication:
    """In-memory workshop account store."""

    def __init__(self):
        self.users = {}

    def register_user(self, username, password):
        if not isinstance(username, str) or not username.strip():
            raise ValueError("Enter a non-blank username.")
        if username in self.users:
            raise ValueError("That username is already registered.")

        encoded = password_bytes(password)
        if encoded is None:
            raise ValueError("Use a non-empty password of at most 72 UTF-8 bytes.")
        if len(password) < 12 or strength(password)[0] < 5:
            raise ValueError(
                "Use at least 12 characters and meet the lab strength score."
            )

        secret = pyotp.random_base32()
        self.users[username] = (bcrypt.hashpw(encoded, bcrypt.gensalt()), secret)
        return secret

    def authenticate(self, username, password, code):
        if not isinstance(username, str) or username not in self.users:
            return False
        if (
            not isinstance(code, str)
            or len(code) != 6
            or not code.isascii()
            or not code.isdecimal()
        ):
            return False
        encoded = password_bytes(password)
        if encoded is None:
            return False

        stored_hash, secret = self.users[username]
        return bcrypt.checkpw(encoded, stored_hash) and pyotp.TOTP(secret).verify(code)


def make_totp_qr(totp, username):
    return qrcode.make(totp.provisioning_uri(name=username, issuer_name="NetworkLab"))


def run_workshop():
    print("1. Password strength and entropy estimate")
    generated = "Aa1!" + secrets.token_hex(8)
    for label, example in (
        ("short", "Ab1"),
        ("common", "password"),
        ("generated", generated),
    ):
        score, estimate = strength(example)
        print(f"{label}: score {score}/6, estimate {estimate:.2f} bits")

    print("\n2. Password hashing timings")
    sample = secrets.token_bytes(24)
    for algorithm in ("md5", "sha256"):
        start = time.perf_counter()
        digest = hashlib.new(algorithm, sample).digest()
        print(
            f"{algorithm}: {len(digest)} digest bytes, {time.perf_counter() - start:.6g} s"
        )
    salt = bcrypt.gensalt()
    start = time.perf_counter()
    stored = bcrypt.hashpw(sample, salt)
    elapsed = time.perf_counter() - start
    print(f"bcrypt: {elapsed:.6g} s, verified: {bcrypt.checkpw(sample, stored)}")

    print("\n3. Salt and pepper")
    salts = [secrets.token_bytes(16) for _ in range(2)]
    pepper = secrets.token_bytes(32)
    salted = [hashlib.sha256(salt + sample).digest() for salt in salts]
    peppered = [hmac.digest(pepper, salt + sample, "sha256") for salt in salts]
    print(
        "Unsalted equal:",
        hashlib.sha256(sample).digest() == hashlib.sha256(sample).digest(),
    )
    print("Different salts produce different hashes:", salted[0] != salted[1])
    print(
        "Peppered hashes differ from salted hashes:",
        all(a != b for a, b in zip(salted, peppered)),
    )

    print("\n4. TOTP self-check")
    totp = pyotp.TOTP(pyotp.random_base32())
    qr = make_totp_qr(totp, "self-check")
    print(
        "TOTP verified:",
        totp.verify(totp.now()),
        "| QR created in memory:",
        qr is not None,
    )

    print("\n5. Synthetic three-candidate comparison")
    candidates = [secrets.token_bytes(16) for _ in range(3)]
    for algorithm in ("md5", "sha256"):
        target = hashlib.new(algorithm, candidates[-1]).digest()
        start = time.perf_counter()
        for number, guess in enumerate(candidates, 1):
            if hashlib.new(algorithm, guess).digest() == target:
                print(
                    f"{algorithm}: matched at attempt {number}, {time.perf_counter() - start:.6g} s"
                )
                break

    print("\n6. Mock registration and login")
    auth = Authentication()
    totp = pyotp.TOTP(auth.register_user("demo", generated))
    print("Correct login:", auth.authenticate("demo", generated, totp.now()))
    print(
        "Wrong password:", auth.authenticate("demo", secrets.token_hex(12), totp.now())
    )
    wrong_code = f"{(int(totp.now()) + 1) % 1_000_000:06d}"
    print("Wrong OTP:", auth.authenticate("demo", generated, wrong_code))
    print("Malformed OTP:", auth.authenticate("demo", generated, "abc"))
    print("Unknown user:", auth.authenticate("unknown", generated, totp.now()))
    for username, password, label in (
        ("demo", generated, "Duplicate registration"),
        ("new", "short", "Weak registration"),
    ):
        try:
            auth.register_user(username, password)
        except ValueError:
            print(f"{label} rejected: True")
        else:
            print(f"{label} rejected: False")


def verify_with_app():
    """Display the disposable QR in memory and check a code typed by the user."""
    import tkinter as tk
    from tkinter import ttk

    from PIL import ImageTk

    window = tk.Tk()
    window.title("Week 03 — Local TOTP verification")
    panel = ttk.Frame(window, padding=16)
    panel.pack()

    username = "Week 03 disposable"
    password = "Aa1!" + secrets.token_hex(8)
    auth = Authentication()
    totp = pyotp.TOTP(auth.register_user(username, password))
    qr_image = ImageTk.PhotoImage(
        make_totp_qr(totp, username).get_image().convert("RGB")
    )
    ttk.Label(panel, text="Scan this QR in your authenticator app.").pack()
    qr_label = ttk.Label(panel, image=qr_image)
    qr_label.pack()
    ttk.Label(panel, text="Enter the current six-digit code.").pack()
    entry = ttk.Entry(panel, width=12, show="*")
    entry.pack()
    status = ttk.Label(panel, text="", wraplength=350)

    def verify(_event=None):
        code = entry.get().strip()
        entry.delete(0, tk.END)
        if not auth.authenticate(username, password, code):
            status.configure(
                text="Rejected. Check the six digits and try a fresh code."
            )
            return
        auth.users.clear()
        qr_label.configure(image="")
        entry.configure(state="disabled")
        button.configure(state="disabled")
        status.configure(
            text="Verified. Close this window and delete the disposable account from your app."
        )

    button = ttk.Button(panel, text="Verify", command=verify)
    button.pack(pady=8)
    status.pack()
    entry.bind("<Return>", verify)
    entry.focus_set()
    window.mainloop()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--verify-totp", action="store_true", help="open the local authenticator check"
    )
    args = parser.parse_args()
    if args.verify_totp:
        verify_with_app()
    else:
        run_workshop()
