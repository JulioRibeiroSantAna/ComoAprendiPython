import requests

url = "https://cryptopals.com/static/challenge-data/4.txt"
data = requests.get(url).text.splitlines()


def score_text(text):
    freq = "ETAOIN SHRDLU etaoinshrdlu"
    return sum(c in freq for c in text)


def break_single_xor(cipher_bytes):
    best_score = 0
    best_text = ""
    best_key = 0

    for key in range(256):
        decoded = bytes([b ^ key for b in cipher_bytes])

        try:
            decoded_text = decoded.decode()
        except:
            continue

        score = score_text(decoded_text)

        if score > best_score:
            best_score = score
            best_text = decoded_text
            best_key = key

    return best_score, best_text, best_key


best_score = 0
best_result = ""

for line in data:
    cipher = bytes.fromhex(line)
    score, text, key = break_single_xor(cipher)

    if score > best_score:
        best_score = score
        best_result = text

print(best_result)