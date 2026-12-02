"""Modulo principal"""
from flask import Flask, render_template

from controladores.producto_controlador import ProductoControlador
from controladores.cliente_controlador import ClienteControlador
from controladores.vendedor_controlador import VendedorControlador

# los html estan en vista/ y el css en diseno/
app = Flask(__name__, template_folder="vista", static_folder="diseno")

# Cada controlador registra sus propias rutas en la app
ProductoControlador(app)
ClienteControlador(app)
VendedorControlador(app)


@app.route("/")
def inicio():
    """Pagina de inicio."""
    return render_template("inicio.html")


if __name__ == "__main__":
    app.run(debug=True)
