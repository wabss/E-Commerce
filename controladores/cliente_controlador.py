"""Controlador de Clientes"""
from flask import render_template, request, redirect

from modelos.producto import Producto
from modelos.cliente import Cliente
from modelos.persistencia import cargar, guardar

ARCHIVO = "clientes.json"


def cargar_clientes():
    """Los clientes necesitan los productos para armar su carrito."""
    return cargar(ARCHIVO, Cliente, cargar("productos.json", Producto))


class ClienteControlador:
    """CRUD de clientes: crear, listar, editar y borrar."""

    def __init__(self, app):
        app.add_url_rule("/clientes", "clientes", self.listar)
        app.add_url_rule("/clientes/guardar", "clientes_guardar", self.guardar,
                         methods=["POST"])
        app.add_url_rule("/clientes/borrar/<int:id_cliente>", "clientes_borrar",
                         self.borrar, methods=["POST"])

    def listar(self):
        """LISTAR: muestra la tabla. Si llega ?editar=3, llena el formulario con el 3."""
        clientes = cargar_clientes()
        id_editar = request.args.get("editar", type=int)
        editando = next((c for c in clientes if c.id == id_editar), None)
        return render_template("clientes.html", clientes=clientes, editando=editando)

    def guardar(self):
        """CREAR (si el formulario no trae id) o EDITAR (si trae id)."""
        clientes = cargar_clientes()
        id_texto = request.form.get("id")
        if id_texto:
            cliente = next(c for c in clientes if c.id == int(id_texto))
            cliente.nombre_usuario = request.form["nombre_usuario"]
            cliente.direccion = request.form["direccion"]
            cliente.cuenta.saldo = float(request.form["saldo"])
        else:
            nuevo_id = max((c.id for c in clientes), default=0) + 1
            clientes.append(Cliente(nuevo_id, request.form["nombre_usuario"],
                                    request.form["direccion"], request.form["saldo"]))
        guardar(ARCHIVO, clientes)
        return redirect("/clientes")

    def borrar(self, id_cliente):
        """BORRAR: guarda todos los clientes menos ese."""
        guardar(ARCHIVO, [c for c in cargar_clientes() if c.id != id_cliente])
        return redirect("/clientes")
