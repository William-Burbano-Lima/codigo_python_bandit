# Ejercicio 9: Inyección SQL sin sanitizar
import sqlite3
conn = sqlite3.connect("usuarios.db")
user = input("Usuario: ")
query = f"SELECT * FROM users WHERE username = '{user}'"
conn.execute(query)
