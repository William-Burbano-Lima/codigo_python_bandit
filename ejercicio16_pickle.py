# Ejercicio 16: Deserialización insegura con pickle
import pickle
data = input("Ingrese datos serializados: ")
obj = pickle.loads(data)
