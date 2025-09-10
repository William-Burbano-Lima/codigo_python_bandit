# Ejercicio 18: Uso de Flask con eval
from flask import Flask, request
app = Flask(__name__)
@app.route("/buscar")
def buscar():
    return eval(request.args.get("q"))
