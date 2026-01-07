from cryptography.fernet import Fernet
import uuid
import json
import os

DB_FILE = "token_store.json"

# Load encryption key
with open("secret.key", "rb") as f:
    key = f.read()

cipher = Fernet(key)

# Load token DB from file
if os.path.exists(DB_FILE):
    with open(DB_FILE, "r") as f:
        token_db = json.load(f)
else:
    token_db = {}

def save_db():
    with open(DB_FILE, "w") as f:
        json.dump(token_db, f)

def mask_pan(pan):
    return "**** **** **** " + pan[-4:]

def encrypt_pan(pan):
    return cipher.encrypt(pan.encode()).decode()

def decrypt_pan(enc):
    return cipher.decrypt(enc.encode()).decode()

def tokenize_pan(pan):
    token = str(uuid.uuid4())
    encrypted_pan = encrypt_pan(pan)
    token_db[token] = encrypted_pan
    save_db()
    return token

def retrieve_pan(token):
    encrypted_pan = token_db.get(token)
    if not encrypted_pan:
        return "❌ Invalid token"
    pan = decrypt_pan(encrypted_pan)
    return mask_pan(pan)

if __name__ == "__main__":
    print("1. Encrypt & Tokenize PAN")
    print("2. Decrypt using Token")

    choice = input("Choose option: ").strip()

    if choice == "1":
        pan = input("Enter credit card number: ").strip()
        token = tokenize_pan(pan)
        print("\n✅ Token generated:", token)

    elif choice == "2":
        token = input("Enter token: ").strip()
        print("\n🔓 Decrypted PAN:", retrieve_pan(token))

    else:
        print("Invalid option")

