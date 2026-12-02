"""Modulo de la clase abstracta Usuario"""
from abc import ABC, abstractmethod

from modelos.cuenta_asociada import CuentaAsociada

class Usuario(ABC):
    """Clase base de Cliente y Vendedor. Es abstracta"""

    def __init__(self, id_usuario: int, nombre_usuario: str, saldo=0.0):
        self.id = id_usuario
        self.nombre_usuario = nombre_usuario
        # Composicion: la cuenta nace con el usuario y muere con el
        self.cuenta = CuentaAsociada(saldo)

    @abstractmethod
    def rol(self) -> str:
        """Devuelve el tipo de usuario: 'cliente' o 'vendedor'."""

    def a_diccionario(self) -> None:
        """Datos comunes de todo usuario, listos para guardar en JSON."""
        return {
            "id": self.id,
            "nombre_usuario": self.nombre_usuario,
            "cuenta": {"saldo": self.cuenta.saldo},
        }

    # ---- Ayudantes para los diccionarios {Producto: cantidad} ----

    @staticmethod
    def _buscar_producto(diccionario: dict, producto):
        """Busca en el diccionario el producto que tenga el mismo id."""
        for llave in diccionario:
            if llave.id == producto.id:
                return llave
        return None

    @staticmethod
    def _productos_a_ids(diccionario: dict) -> dict:
        """{Producto: cantidad} -> {"id": cantidad}  (para guardar en JSON)."""
        return {str(producto.id): cantidad for producto, cantidad in diccionario.items()}

    @staticmethod
    def _ids_a_productos(guardado: dict, productos: list) -> dict:
        """{"id": cantidad} -> {Producto: cantidad}  (para leer del JSON)."""
        por_id = {producto.id: producto for producto in productos}
        resultado = {}
        for id_texto, cantidad in guardado.items():
            producto = por_id.get(int(id_texto))
            if producto is not None:  # Si el producto fue borrado, se ignora
                resultado[producto] = cantidad
        return resultado
