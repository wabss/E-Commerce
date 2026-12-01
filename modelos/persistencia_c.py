"""Controlador para la persistencia"""
import json
from pathlib import Path
from . import *

RUTA_BASE = Path(__file__).resolve().parent.parent
RUTA_CLIENTES = RUTA_BASE / "controladores" / "clientes.json"
RUTA_VENDEDORES = RUTA_BASE / "controladores" / "vendedores.json"
RUTA_PRODUCTOS = RUTA_BASE / "controladores" / "productos.json"

class ControladorPersistencia:
    """Clase encargada de manejar la persistencia del programa"""

    def cargar(self, nombre_archivo: str, clase: type[Usuario]) -> dict[str, Usuario]:
        """Recupera los datos de un usuario."""
        with open(nombre_archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
            productos = self.mostrar_productos()
            return {
                id: clase.desde_diccionario(objeto, productos)
                for id, objeto in datos.items()
            }

    def guardar(self, nombre_archivo: str, usuario: Usuario) -> None:
        """Guarda los datos de un usuario."""
        datos = self.cargar(nombre_archivo, type(usuario))
        datos[str(usuario.id)] = usuario

        with open(nombre_archivo, "w", encoding="utf-8") as f:
            json.dump(
                {id: u.a_diccionario() for id, u in datos.items()},
                f,
                ensure_ascii=False,
                indent=4
            )

    def guardar_producto(self, producto: Producto) -> None:
        with open(RUTA_PRODUCTOS, "r", encoding="utf-8") as f:
            datos = json.load(f)

        datos[str(producto.id)] = producto.a_diccionario()

        with open(RUTA_PRODUCTOS, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=4)

    def mostrar_productos(self) -> dict[str, Producto]:
        with open(RUTA_PRODUCTOS, "r", encoding="utf-8") as f:
            datos = json.load(f)

        return {
            id: Producto.desde_diccionario(producto)
            for id, producto in datos.items()
        }

    def anadir_vendendor(self, vendedor: Vendedor) -> None:
        """Guarda un vendedor en la base de datos"""
        self.guardar(RUTA_VENDEDORES, vendedor)

    def anadir_cliente(self, cliente: Cliente) -> None:
        """Guarda un cliente en la base de datos"""
        self.guardar(RUTA_CLIENTES, cliente)

    def eliminar_vendedor(self, vendedor: Vendedor) -> None:
        """Elimina un vendedor de la base de datos."""
        vendedores = self.cargar(RUTA_VENDEDORES, Vendedor)
        vendedores.pop(str(vendedor.id), None)

        with open(RUTA_VENDEDORES, "w", encoding="utf-8") as f:
            json.dump(
                {id: v.a_diccionario() for id, v in vendedores.items()},
                f,
                ensure_ascii=False,
                indent=4
            )

    def eliminar_cliente(self, cliente: Cliente) -> None:
        """Elimina un cliente de la base de datos."""
        clientes = self.cargar(RUTA_CLIENTES, Cliente)
        clientes.pop(str(cliente.id), None)

        with open(RUTA_CLIENTES, "w", encoding="utf-8") as f:
            json.dump(
                {id: c.a_diccionario() for id, c in clientes.items()},
                f,
                ensure_ascii=False,
                indent=4
            )

    def mostrar_vendedores(self) -> list[Vendedor]:
        """Recupera todos los vendedores"""
        return self.cargar(RUTA_VENDEDORES, Vendedor)

    def mostrar_clientes(self) -> list[Cliente]:
        """Recupera todos los clientes"""
        return self.cargar(RUTA_CLIENTES, Cliente)
