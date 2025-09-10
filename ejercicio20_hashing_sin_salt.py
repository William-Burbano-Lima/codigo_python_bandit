# Ejercicio 20: Hashing sin uso de salt
import hashlib
clave = input("Contraseña: ")
print(hashlib.sha256(clave.encode()).hexdigest())
