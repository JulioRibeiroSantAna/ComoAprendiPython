import os
import random
from Crypto.Cipher import AES

def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

# Aqui dividi os blocos
def split_blocks(data, size=16):
    return [data[i:i+size] for i in range(0, len(data), size)]

# PKCS7 padding
def pkcs7_pad(data, block_size=16):
    pad_len = block_size - (len(data) % block_size)
    return data + bytes([pad_len] * pad_len)

# encrypt CBC
def cbc_encrypt(plaintext, key, iv):
    cipher = AES.new(key, AES.MODE_ECB)

    plaintext = pkcs7_pad(plaintext)
    blocks = split_blocks(plaintext)

    prev = iv
    ciphertext = b""

    for block in blocks:
        xored = xor_bytes(block, prev)
        encrypted = cipher.encrypt(xored)

        ciphertext += encrypted
        prev = encrypted

    return ciphertext

# ECB encrypt
def ecb_encrypt(plaintext, key):
    cipher = AES.new(key, AES.MODE_ECB)
    plaintext = pkcs7_pad(plaintext)
    return cipher.encrypt(plaintext)

# Oracle
def encryption_oracle(data):
    key = os.urandom(16)

    # random bytes antes/depois
    prefix = os.urandom(random.randint(5, 10))
    suffix = os.urandom(random.randint(5, 10))

    data = prefix + data + suffix

    if random.randint(0, 1) == 0:
        mode = "ECB"
        ciphertext = ecb_encrypt(data, key)
    else:
        mode = "CBC"
        iv = os.urandom(16)
        ciphertext = cbc_encrypt(data, key, iv)

    return ciphertext, mode  # teste de modo

# Detecta modo ECB ou CBC
def detect_mode(ciphertext):
    blocks = split_blocks(ciphertext)

    if len(blocks) != len(set(blocks)):
        return "ECB"
    return "CBC"

# Testando
data = b"A" * 64

for _ in range(10):
    ciphertext, real_mode = encryption_oracle(data)
    detected = detect_mode(ciphertext)

    print(f"Real: {real_mode} | Detectado: {detected}")