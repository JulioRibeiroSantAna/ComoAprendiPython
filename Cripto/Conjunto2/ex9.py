def pkcs7_pad(data: bytes, block_size: int) -> bytes:
    padding_size = block_size - (len(data) % block_size)
    padding = bytes([padding_size]) * padding_size
    return data + padding

data = b"YELLOW SUBMARINE"
padded = pkcs7_pad(data, 20)

print(padded)