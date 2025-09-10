# Ejercicio 10: Comando con posible inyección
import os
usuario = input("Ingrese usuario: ")
os.system(f"grep {usuario} /etc/passwd")
