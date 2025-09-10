# Ejercicio 8: Lectura de archivo con secretos sin protección
with open("secrets.txt", "r") as f:
    print(f.read())
