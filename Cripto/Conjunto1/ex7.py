import base64
import requests
from Crypto.Cipher import AES

url = "https://cryptopals.com/static/challenge-data/7.txt"
data = requests.get(url).text

# decodifica base64
cipher_bytes = base64.b64decode(data)

# chave AES
key = b"YELLOW SUBMARINE"

# criar cifra AES ECB
cipher = AES.new(key, AES.MODE_ECB)

# descriptografa
plaintext = cipher.decrypt(cipher_bytes)

print(plaintext.decode())