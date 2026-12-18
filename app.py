from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

PRODUCTOS =[
    {"ID": 1, "nombre": "Camiseta", "precio":12.50, "categoria": "Ropa","emoji":"👕"},
    {"ID": 2, "nombre": "gorra", "precio":8.50, "categoria": "Ropa","emoji":"🧢"},
    {"ID": 3, "nombre": "taza", "precio":6.75, "categoria": "Ropa","emoji":"🍵"},
    {"ID": 4, "nombre": "mochila", "precio":29.90, "categoria": "Ropa","emoji":"🎒"}
]

@app.route("/")
def inicio():
    return render_template("Inicio.html", p=PRODUCTOS)

@app.route("/hora")
def hora():
    return f"<h1>Son las{datetime.now():%H:%M:%S}</h1>"

if __name__=="__main__":
    app.run(debug=True)