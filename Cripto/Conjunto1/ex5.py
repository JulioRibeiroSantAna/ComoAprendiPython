def repeating_key_xor(plaintext, key): # Isso é um XOR de chave repetida, onde a chave é repetida para se igualar ao comprimento do texto.
    plaintext_bytes = plaintext.encode()
    key_bytes = key.encode()

    result = bytes([
        plaintext_bytes[i] ^ key_bytes[i % len(key_bytes)] # XOR byte a byte, usando o operador módulo para repetir a chave
        for i in range(len(plaintext_bytes))
    ])

    return result.hex()


text = """Burning 'em, if you ain't quick and nimble
I go crazy when I hear a cymbal"""

key = "ICE"

print(repeating_key_xor(text, key))