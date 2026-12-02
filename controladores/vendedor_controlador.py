"""Controlador de Vendedores"""
from flask import render_template, request, redirect

from modelos.producto import Producto
from modelos.vendedor import Vendedor
from modelos.persistencia import cargar, guardar

ARCHIVO = "vendedores.json"


def cargar_vendedores():
    """Los vendedores necesitan los productos para armar su stock."""
    return cargar(ARCHIVO, Vendedor, cargar("productos.json", Producto))


class VendedorControlador:
    """CRUD de vendedores: crear, listar, editar y borrar."""

    def __init__(self, app):
        app.add_url_rule("/vendedores", "vendedores", self.listar)
        app.add_url_rule("/vendedores/guardar", "vendedores_guardar", self.guardar,
                         methods=["POST"])
        app.add_url_rule("/vendedores/borrar/<int:id_vendedor>", "vendedores_borrar",
                         self.borrar, methods=["POST"])

    def listar(self):
        """LISTAR: muestra la tabla. Si llega ?editar=3, llena el formulario con el 3."""
        vendedores = cargar_vendedores()
        id_editar = request.args.get("editar", type=int)
        editando = next((v for v in vendedores if v.id == id_editar), None)
        return render_template("vendedores.html", vendedores=vendedores, editando=editando)

    def guardar(self):
        """CREAR (si el formulario no trae id) o EDITAR (si trae id)."""
        vendedores = cargar_vendedores()
        id_texto = request.form.get("id")
        if id_texto:
            vendedor = next(v for v in vendedores if v.id == int(id_texto))
            vendedor.nombre_usuario = request.form["nombre_usuario"]
            vendedor.cuenta.saldo = float(request.form["saldo"])
        else:
            nuevo_id = max((v.id for v in vendedores), default=0) + 1
            vendedores.append(Vendedor(nuevo_id, request.form["nombre_usuario"],
                                       request.form["saldo"]))
        guardar(ARCHIVO, vendedores)
        return redirect("/vendedores")

    def borrar(self, id_vendedor):
        """BORRAR: guarda todos los vendedores menos ese."""
        guardar(ARCHIVO, [v for v in cargar_vendedores() if v.id != id_vendedor])
        return redirect("/vendedores")
