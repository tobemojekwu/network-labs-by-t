import base64
import json
import socket
from pathlib import Path

from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms
from cryptography.hazmat.decrepit.ciphers import modes

key = serialization.load_pem_private_key(
    Path('private_key.pem').read_bytes(), password=None
)
with socket.socket() as s:
    s.bind(('127.0.0.1', 65432))
    s.listen(1)
    s.settimeout(120)
    print('Waiting for sender...', flush=True)
    conn, _ = s.accept()
    with conn:
        conn.settimeout(10)
        data = conn.makefile('rb').read(65537)
        if len(data) > 65536:
            raise ValueError('Payload too large')
wrapped, iv, cipher = map(base64.b64decode, json.loads(data))
aes = key.decrypt(
    wrapped,
    padding.OAEP(
        mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None
    ),
)
d = Cipher(algorithms.AES(aes), modes.CFB(iv)).decryptor()
print('Decrypted message:', (d.update(cipher) + d.finalize()).decode())
