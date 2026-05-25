import string

cipher_hex = "1b37373331363f78151b7f2b783431333d78397828372d363c78373e783a393b3736"
cipher_bytes = bytes.fromhex(cipher_hex)

english_freq = "ETAOIN SHRDLU etaoinshrdlu" # Frequência aproximada das letras

def score_text(text):
    score = 0
    for c in text:
        if c in english_freq:
            score += 1
    return score

best_score = 0
best_key = None
best_text = ""

for key in range(256):
    decoded = bytes([b ^ key for b in cipher_bytes])

    try:
        decoded_text = decoded.decode()
    except:
        continue

    score = score_text(decoded_text)

    if score > best_score:
        best_score = score
        best_key = key
        best_text = decoded_text

print("Key:", best_key)
print("Message:", best_text)