import base64

hex_string = "49276d206b696c6c696e6720796f757220627261696e206c696b65206120706f69736f6e6f7573206d757368726f6f6d"

# hex para bytes
raw_bytes = bytes.fromhex(hex_string)

# bytes para base64
base64_string = base64.b64encode(raw_bytes)


print(base64_string.decode())