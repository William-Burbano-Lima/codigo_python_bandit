# Ejercicio 14: Hilos sin control de concurrencia
from threading import Thread
def tarea():
    print("Ejecutando tarea")
Thread(target=tarea).start()
