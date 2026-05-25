import base64
import requests

url = "https://cryptopals.com/static/challenge-data/6.txt"
data = requests.get(url).text

cipher_bytes = base64.b64decode(data)


# O Hamming distance é o número de bits diferentes entre duas strings
def hamming_distance(b1, b2):
    distance = 0
    for x, y in zip(b1, b2):
        diff = x ^ y
        distance += bin(diff).count("1")
    return distance


# teste do Hamming distance
print("Hamming test:", hamming_distance(
    b"this is a test", b"wokka wokka!!!"))


# a pontuação serve para avaliar o quão "inglês" um texto é, com base na frequência das letras
def score_text(text):
    score = 0

    for c in text:
        if c in b"ETAOIN SHRDLUetaoinshrdlu":
            score += 2
        elif 32 <= c <= 126:
            score += 1
        else:
            score -= 5

    return score


# Serve para adivinhar o tamanho da chave, usando a distância de Hamming normalizada
def guess_keysize(cipher):
    scores = []

    for keysize in range(2, 41):

        blocks = [cipher[i:i+keysize] for i in range(0, keysize*8, keysize)]

        distances = []

        for i in range(len(blocks)-1):
            d = hamming_distance(blocks[i], blocks[i+1])
            distances.append(d / keysize)

        score = sum(distances) / len(distances)

        scores.append((keysize, score))

    scores.sort(key=lambda x: x[1])

    return scores[:3]


# Serve para dividir o texto em blocos do tamanho da chave
def chunk_blocks(data, size):
    return [data[i:i+size] for i in range(0, len(data), size)]


# Vai pegar o primeiro byte de cada bloco, depois o segundo byte, e assim por diante, para criar blocos transpostos
def transpose_blocks(blocks, keysize):
    transposed = []

    for i in range(keysize):
        block = []

        for b in blocks:
            if i < len(b):
                block.append(b[i])

        transposed.append(bytes(block))

    return transposed


# Serve para quebrar o XOR de chave única, usando a pontuação para encontrar a melhor chave
def break_single_xor(block):
    best_score = -1
    best_key = 0

    for key in range(256):

        decoded = bytes([b ^ key for b in block])

        score = score_text(decoded)

        if score > best_score:
            best_score = score
            best_key = key

    return best_key

# Serve para encontrar a chave, quebrando o XOR de chave única
def find_key(cipher, keysize):

    blocks = chunk_blocks(cipher, keysize)

    transposed = transpose_blocks(blocks, keysize)

    key = bytes([break_single_xor(block) for block in transposed])

    return key


def repeating_xor_decrypt(cipher, key):

    return bytes([
        cipher[i] ^ key[i % len(key)]
        for i in range(len(cipher))
    ])


keysizes = guess_keysize(cipher_bytes)

best_plain = b""
best_key = b""
best_score = -1

for keysize, _ in keysizes:

    key = find_key(cipher_bytes, keysize)

    plaintext = repeating_xor_decrypt(cipher_bytes, key)

    score = score_text(plaintext)

    if score > best_score:
        best_score = score
        best_plain = plaintext
        best_key = key


print("\nKey:", best_key.decode())
print("\nDecrypted text:\n")
print(best_plain.decode())