"""Modulo principal"""
from flask import Flask, render_template

def main():
    """Funcion principal"""
    app = Flask(__name__)

    @app.route("/")
    def raiz():
        stock = {"Cafe":3, "Leche":20, "Cocaina":2, "Azucar":8, "Esclavos":100}
        return render_template("index.html", stock=stock)

    app.run(debug=True)

if __name__ == "__main__":
    main()
