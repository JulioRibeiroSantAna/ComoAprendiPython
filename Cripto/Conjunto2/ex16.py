from Crypto.Cipher import AES
import os

key = os.urandom(16)
iv = os.urandom(16)


def pad(data):
    pad_len = 16 - (len(data) % 16)
    return data + bytes([pad_len]) * pad_len


def unpad(data):
    return data[:-data[-1]]


# encrypt
def encrypt(userdata: str):
    userdata = userdata.replace(";", "").replace("=", "")

    prefix = "comment1=cooking%20MCs;userdata="
    suffix = ";comment2=%20like%20a%20pound%20of%20bacon"

    plaintext = (prefix + userdata + suffix).encode()

    cipher = AES.new(key, AES.MODE_CBC, iv)
    return cipher.encrypt(pad(plaintext))


# Confere admin
def is_admin(ciphertext):
    cipher = AES.new(key, AES.MODE_CBC, iv)
    plaintext = unpad(cipher.decrypt(ciphertext))

    return b";admin=true;" in plaintext


# tentativa de ataque
target = b";admin=true;"

# entrada controlada
userdata = "A" * 32
ciphertext = encrypt(userdata)

# transforma em bytearray pra poder modificar
ct = bytearray(ciphertext)

# posição onde nosso input começa (16 bytes de prefixo)
start = 16  


for i in range(len(target)):
    ct[start + i] ^= ord("A") ^ target[i]

print(is_admin(bytes(ct)))