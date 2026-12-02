"""Modulo de la clase Vendedor"""
from modelos.producto import Producto
from modelos.cliente import Cliente
from modelos.usuario import Usuario

class Vendedor(Usuario):
    """Usuario que vende: tiene un stock de productos."""

    def __init__(self, id_usuario: int, nombre_usuario: str, saldo=0.0):
        super().__init__(id_usuario, nombre_usuario, saldo)
        self.stock = {}  # {Producto: cantidad}

    def rol(self) -> str:
        """Tipo de usuario."""
        return "vendedor"

    def agregar_stock(self, producto: "Producto", cantidad: int) -> None:
        """Suma 'cantidad' unidades de 'producto' al stock del vendedor."""
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que 0")
        llave = self._buscar_producto(self.stock, producto)
        if llave is None:
            self.stock[producto] = cantidad
        else:
            self.stock[llave] += cantidad

    def cambiar_precio(self, producto: "Producto", nuevo_precio: float) -> None:
        """Cambia el precio de un producto que este vendedor vende."""
        if self._buscar_producto(self.stock, producto) is None:
            raise ValueError("Solo puedes cambiar el precio de tus productos")
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser negativo")
        producto.precio = float(nuevo_precio)

    def enviar_productos(self, pedido: list, cliente: "Cliente") -> None:
        """Envia un pedido {Producto: cantidad} a un cliente:
        revisa el stock, le cobra al cliente y descuenta las unidades."""
        # 1. Revisar que haya stock suficiente de todo
        for producto, cantidad in pedido.items():
            llave = self._buscar_producto(self.stock, producto)
            if llave is None or self.stock[llave] < cantidad:
                raise ValueError(f"No hay stock suficiente de {producto.nombre}")

        # 2. Cobrar: el dinero pasa de la cuenta del cliente a la del vendedor
        total = 0.0
        for producto, cantidad in pedido.items():
            total += producto.precio * cantidad
        cliente.cuenta.transaccion(total, self.cuenta)

        # 3. Descontar del stock y sacar los productos del carrito del cliente
        for producto, cantidad in pedido.items():
            llave = self._buscar_producto(self.stock, producto)
            self.stock[llave] -= cantidad
            if self._buscar_producto(cliente.carrito, producto) is not None:
                cliente.remover_producto(producto, cantidad)

    def a_diccionario(self) -> dict:
        """Datos del vendedor listos para guardar en JSON."""
        datos = super().a_diccionario()
        datos["stock"] = self._productos_a_ids(self.stock)
        return datos

    @classmethod
    def desde_diccionario(cls, datos: dict, productos: list) -> "Vendedor":
        """Crea un Vendedor con lo guardado en JSON.
        'productos' es la lista de Producto existentes (para armar el stock)."""
        vendedor = cls(datos["id"], datos["nombre_usuario"], datos["cuenta"]["saldo"])
        vendedor.stock = cls._ids_a_productos(datos.get("stock", {}), productos)
        return vendedor
