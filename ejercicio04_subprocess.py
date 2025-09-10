# Ejercicio 4: Uso inseguro de subprocess con shell=True
import subprocess
host = input("Ingrese host: ")
subprocess.call("ping " + host, shell=True)
