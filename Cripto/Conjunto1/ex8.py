import requests

url = "https://cryptopals.com/static/challenge-data/8.txt"
data = requests.get(url).text.splitlines()


def detect_ecb(cipher_hex):
    cipher_bytes = bytes.fromhex(cipher_hex)

    block_size = 16

    blocks = [
        cipher_bytes[i:i+block_size]
        for i in range(0, len(cipher_bytes), block_size)
    ]

    unique_blocks = set(blocks)

    return len(blocks) - len(unique_blocks)


best_line = None
best_score = 0

for line in data:
    score = detect_ecb(line)

    if score > best_score:
        best_score = score
        best_line = line


print("ECB ciphertext:")
print(best_line)