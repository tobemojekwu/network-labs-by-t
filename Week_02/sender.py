import base64
import json
import os
import socket
from pathlib import Path

from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms
from cryptography.hazmat.decrepit.ciphers import modes

key = serialization.load_pem_public_key(Path('public_key.pem').read_bytes())
aes, iv = os.urandom(32), os.urandom(16)
e = Cipher(algorithms.AES(aes), modes.CFB(iv)).encryptor()
cipher = e.update(b'Hello from the secure sender! This is confidential.') + e.finalize()
wrapped = key.encrypt(
    aes,
    padding.OAEP(
        mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None
    ),
)
with socket.create_connection(('127.0.0.1', 65432), timeout=10) as s:
    s.sendall(
        json.dumps(
            [base64.b64encode(x).decode() for x in (wrapped, iv, cipher)]
        ).encode()
    )
print('Encrypted message sent')
