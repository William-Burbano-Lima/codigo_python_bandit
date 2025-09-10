# Ejercicio 12: Uso de módulo inseguro
from Crypto.Cipher import AES
cipher = AES.new(b'0123456789abcdef', AES.MODE_ECB)
print(cipher.encrypt(b'datos1234567890'))
