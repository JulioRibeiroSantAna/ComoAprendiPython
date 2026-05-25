from Crypto.Cipher import AES
import os

# chave aleatória (fica fixa enquanto o programa roda)
key = os.urandom(16)


# padding pra completar bloco de 16 bytes
def pad(data):
    tamanho = 16 - (len(data) % 16)
    return data + bytes([tamanho]) * tamanho


def unpad(data):
    tamanho = data[-1]
    return data[:-tamanho]


# transforma "a=b&c=d" em dicionário
def parse_kv(texto):
    resultado = {}
    pares = texto.split("&")

    for p in pares:
        if "=" in p:  # evita erro
            k, v = p.split("=", 1)
            resultado[k] = v

    return resultado


# cria perfil do usuário
def profile_for(email):
    # tira caracteres errados do email
    email = email.replace("&", "").replace("=", "")

    return f"email={email}&uid=10&role=user"


# criptografa (usando ECB)
def encrypt(email):
    cipher = AES.new(key, AES.MODE_ECB)
    texto = profile_for(email)
    return cipher.encrypt(pad(texto.encode()))


# descriptografa
def decrypt(ciphertext):
    cipher = AES.new(key, AES.MODE_ECB)
    texto = cipher.decrypt(ciphertext)
    texto = unpad(texto)
    return parse_kv(texto.decode())


# cria um bloco só com "admin" + padding
email1 = "A" * 10 + "admin" + "\x0b" * 11
c1 = encrypt(email1)

bloco_admin = c1[16:32]


# "role=" fica no começo de um bloco
email2 = "A" * 13
c2 = encrypt(email2)

# substitui o último bloco
ataque = c2[:-16] + bloco_admin


resultado = decrypt(ataque)
print(resultado)