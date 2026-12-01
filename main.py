"""Modulo principal"""
from flask import Flask, render_template, request, redirect, url_for, flash

from modelos.persistencia_c import ControladorPersistencia, RUTA_CLIENTES
from modelos.producto import Producto

def main():
    """Funcion principal"""
    app = Flask(__name__)
    app.secret_key = "clave_academica"

    persistencia = ControladorPersistencia()

    @app.route("/")
    def raiz():
        productos = persistencia.mostrar_productos()
        return render_template("index.html", stock=productos)

    @app.route("/comprar_productos", methods=["POST"])
    def comprar_productos():
        datos = request.form

        # Recuperar cliente
        id_cliente = datos.get("id_cliente")
        clientes = persistencia.mostrar_clientes()
        cliente = clientes.get(str(id_cliente))

        if cliente is None:
            flash("Cliente no encontrado")
            return redirect(url_for("raiz"))

        # Procesar productos seleccionados
        for id_producto, cantidad in datos.items():
            if id_producto == "id_cliente":
                continue

            try:
                cantidad = int(cantidad)
            except ValueError:
                continue

            if cantidad <= 0:
                continue

            productos = persistencia.mostrar_productos()
            producto = productos.get(str(id_producto))

            if producto is None:
                continue

            cliente.agregar_producto(producto, cantidad)

        persistencia.guardar(RUTA_CLIENTES, cliente)

        flash("Carrito actualizado correctamente")
        return redirect(url_for("raiz"))

    @app.route("/clientes")
    def mostrar_clientes():
        clientes = persistencia.mostrar_clientes()
        return render_template("clientes.html", clientes=clientes)

    @app.route("/vendedores")
    def mostrar_vendedores():
        vendedores = persistencia.mostrar_vendedores()
        return render_template("vendedores.html", vendedores=vendedores)

    @app.route("/productos")
    def mostrar_productos():
        productos = persistencia.mostrar_productos()
        return render_template("productos.html", productos=productos)

    @app.route("/registrar_producto", methods=["POST"])
    def registrar_producto():
        id_producto = request.form.get("id")
        nombre = request.form.get("nombre")
        precio = request.form.get("precio")

        try:
            producto = Producto(
                int(id_producto),
                nombre,
                float(precio)
            )
            persistencia.guardar_producto(producto)
        except (ValueError, TypeError):
            flash("Datos del producto inválidos")
            return redirect(url_for("raiz"))

        flash("Producto registrado correctamente")
        return redirect(url_for("raiz"))

    @app.route("/eliminar_cliente/<int:id_cliente>", methods=["POST"])
    def eliminar_cliente(id_cliente):
        clientes = persistencia.mostrar_clientes()
        cliente = clientes.get(str(id_cliente))

        if cliente is not None:
            persistencia.eliminar_cliente(cliente)

        return redirect(url_for("mostrar_clientes"))

    @app.route("/eliminar_vendedor/<int:id_vendedor>", methods=["POST"])
    def eliminar_vendedor(id_vendedor):
        vendedores = persistencia.mostrar_vendedores()
        vendedor = vendedores.get(str(id_vendedor))

        if vendedor is not None:
            persistencia.eliminar_vendedor(vendedor)

        return redirect(url_for("mostrar_vendedores"))

    app.run(debug=True)


if __name__ == "__main__":
    main()
