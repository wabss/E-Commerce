"""Controlador de Productos"""
from flask import render_template, request, redirect

from modelos.producto import Producto
from modelos.cliente import Cliente
from modelos.vendedor import Vendedor
from modelos.persistencia import cargar, guardar

ARCHIVO = "productos.json"


class ProductoControlador:
    """CRUD de productos: crear, listar, editar y borrar."""

    def __init__(self, app):
        app.add_url_rule("/productos", "productos", self.listar)
        app.add_url_rule("/productos/guardar", "productos_guardar", self.guardar,
                         methods=["POST"])
        app.add_url_rule("/productos/borrar/<int:id_producto>", "productos_borrar",
                         self.borrar, methods=["POST"])

    def listar(self):
        """LISTAR: muestra la tabla. Si llega ?editar=3, llena el formulario con el 3."""
        productos = cargar(ARCHIVO, Producto)
        id_editar = request.args.get("editar", type=int)
        editando = next((p for p in productos if p.id == id_editar), None)
        return render_template("productos.html", productos=productos, editando=editando)

    def guardar(self):
        """CREAR (si el formulario no trae id) o EDITAR (si trae id)."""
        productos = cargar(ARCHIVO, Producto)
        id_texto = request.form.get("id")
        if id_texto:
            producto = next(p for p in productos if p.id == int(id_texto))
            producto.nombre = request.form["nombre"]
            producto.precio = float(request.form["precio"])
        else:
            nuevo_id = max((p.id for p in productos), default=0) + 1
            productos.append(Producto(nuevo_id, request.form["nombre"], request.form["precio"]))
        guardar(ARCHIVO, productos)
        return redirect("/productos")

    def borrar(self, id_producto):
        """BORRAR: guarda todos los productos menos ese."""
        productos = [p for p in cargar(ARCHIVO, Producto) if p.id != id_producto]
        guardar(ARCHIVO, productos)
        # tambien se quita de los carritos y del stock
        guardar("clientes.json", cargar("clientes.json", Cliente, productos))
        guardar("vendedores.json", cargar("vendedores.json", Vendedor, productos))
        return redirect("/productos")
