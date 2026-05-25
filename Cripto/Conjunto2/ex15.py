def unpad(data: bytes):
    # pega o último byte (quantidade de padding)
    pad_len = data[-1]

    # verifica se pad_len faz sentido
    if pad_len == 0 or pad_len > len(data):
        raise ValueError("Padding inválido")

    # pega os últimos bytes
    padding = data[-pad_len:]

    # verifica se todos são iguais ao pad_len
    if all(b == pad_len for b in padding):
        return data[:-pad_len]
    else:
        raise ValueError("Padding inválido")


# Teste

# válido
print(unpad(b"ICE ICE BABY\x04\x04\x04\x04"))

# inválidos
try:
    print(unpad(b"ICE ICE BABY\x05\x05\x05\x05"))
except Exception as e:
    print(e)

try:
    print(unpad(b"ICE ICE BABY\x01\x02\x03\x04"))
except Exception as e:
    print(e)