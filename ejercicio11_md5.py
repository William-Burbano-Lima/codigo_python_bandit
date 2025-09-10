# Ejercicio 11: Uso de md5 inseguro
import hashlib
print(hashlib.md5(b"password").hexdigest())
