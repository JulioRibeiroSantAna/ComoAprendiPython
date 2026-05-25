import os
import base64
from Crypto.Cipher import AES

key = os.urandom(16)

unknown_b64 = b"""
Um9sbGluJyBpbiBteSA1LjAKV2l0aCBteSByYWctdG9wIGRvd24gc28gbXkg
aGFpciBjYW4gYmxvdwpUaGUgZ2lybGllcyBvbiBzdGFuZGJ5IHdhdmluZyBq
dXN0IHRvIHNheSBoaQpEaWQgeW91IHN0b3A/IE5vLCBJIGp1c3QgZHJvdmUg
YnkK
"""

unknown = base64.b64decode(unknown_b64)

def pkcs7_pad(data, block_size=16):
    pad_len = block_size - (len(data) % block_size)
    return data + bytes([pad_len] * pad_len)

def oracle(data):
    cipher = AES.new(key, AES.MODE_ECB)
    plaintext = pkcs7_pad(data + unknown)
    return cipher.encrypt(plaintext)

def detect_block_size():
    size = len(oracle(b""))

    i = 1
    while True:
        new_size = len(oracle(b"A" * i))
        if new_size > size:
            return new_size - size
        i += 1

print("Block size:", detect_block_size())

def is_ecb():
    data = b"A" * 64
    ct = oracle(data)

    blocks = [ct[i:i+16] for i in range(0, len(ct), 16)]

    return len(blocks) != len(set(blocks))

print("ECB:", is_ecb())

def byte_at_a_time():
    block_size = 16
    known = b""

    total_len = len(oracle(b""))

    for i in range(total_len):
        prefix = b"A" * (block_size - (len(known) % block_size) - 1)

        block_index = len(known) // block_size

        target = oracle(prefix)
        target_block = target[block_index*block_size:(block_index+1)*block_size]

        # dicionário
        lookup = {}

        for b in range(256):
            guess = prefix + known + bytes([b])
            result = oracle(guess)
            block = result[0:block_size]
            lookup[block] = b

        byte = lookup.get(target_block)

        if byte is None:
            break

        known += bytes([byte])

    return known

secret = byte_at_a_time()
print(secret.decode(errors="ignore"))