# Ejercicio 3: Uso de os.system con entrada no sanitizada
import os
ruta = input("Ruta a listar: ")
os.system("ls " + ruta)
