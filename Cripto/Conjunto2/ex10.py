import base64
import requests
from Crypto.Cipher import AES

def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

def split_blocks(data, size=16):
    return [data[i:i+size] for i in range(0, len(data), size)]

def cbc_decrypt(ciphertext, key, iv):
    cipher = AES.new(key, AES.MODE_ECB)

    blocks = split_blocks(ciphertext)
    plaintext = b""
    prev_block = iv

    for block in blocks:
        decrypted = cipher.decrypt(block)
        plaintext += xor_bytes(decrypted, prev_block)
        prev_block = block

    return plaintext

url = "https://cryptopals.com/static/challenge-data/10.txt"
response = requests.get(url)

b64 = response.text.replace("\n", "")
data = base64.b64decode(b64)

print("Tamanho:", len(data))

key = b"YELLOW SUBMARINE"
iv = b"\x00" * 16

result = cbc_decrypt(data, key, iv)

print(result[:200])
print(result.decode(errors="ignore"))