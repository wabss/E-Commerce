"""Modulo de la clase CuentaAsociada"""

class CuentaAsociada:
    """Cuenta de dinero que pertenece a un Usuario (composicion)."""

    def __init__(self, saldo=0.0):
        self.saldo = float(saldo)

    def transaccion(self, monto: float, destino: "CuentaAsociada") -> None:
        """Pasa 'monto' de esta cuenta a la cuenta 'destino'."""
        if monto <= 0:
            raise ValueError("El monto debe ser mayor que 0")
        if monto > self.saldo:
            raise ValueError("Saldo insuficiente")
        self.saldo -= monto
        destino.saldo += monto
