def fixed_xor(hex1, hex2):
    
    bytes1 = bytes.fromhex(hex1) # hex para bytes
    bytes2 = bytes.fromhex(hex2)


    result = bytes([b1 ^ b2 for b1, b2 in zip(bytes1, bytes2)])  # XOR byte a byte


    return result.hex()


a = "1c0111001f010100061a024b53535009181c"
b = "686974207468652062756c6c277320657965"

print(fixed_xor(a, b))

# Xor é uma operação bit a bit que retorna 1 se os bits forem diferentes e 0 se forem iguais.