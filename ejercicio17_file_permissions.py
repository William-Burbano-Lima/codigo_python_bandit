# Ejercicio 17: Escritura de archivo sin permisos seguros
with open("datos.txt", "w") as f:
    f.write("información confidencial")
