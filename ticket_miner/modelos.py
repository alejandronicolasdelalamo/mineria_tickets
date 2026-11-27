"""Modelos del dominio (una dataclass por tabla) y excepciones propias.

Las dataclasses son ``frozen`` (inmutables) en las entidades maestras para
poder compararlas por valor: dos ``Empleado`` con el mismo código y nombre
son iguales, y eso es justo lo que usa el catálogo para detectar duplicados.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal
from enum import Enum

# Valores de dominio con nombre (evita "strings mágicos" repartidos por el código).
UNIDAD = "UD"
KILO = "KG"
METODO_TARJETA = "TARJETA"


# ---------------------------------------------------------------------------
# Excepciones
# ---------------------------------------------------------------------------
class ErrorFormato(ValueError):
    """Un dato del ticket no tiene el formato esperado.

    Guarda el campo y el valor problemático para que el log diga
    exactamente *qué* falló y *por qué*.
    """

    def __init__(self, campo: str, valor: str, motivo: str) -> None:
        self.campo = campo
        self.valor = valor
        self.motivo = motivo
        super().__init__(f"{campo}: {motivo} (valor leído: {valor!r})")


class TicketInvalido(Exception):
    """El ticket entero no se puede procesar (error en cabecera, vacío...)."""

    def __init__(self, motivo: str, num_linea: int | None = None) -> None:
        self.motivo = motivo
        self.num_linea = num_linea
        super().__init__(motivo)


# ---------------------------------------------------------------------------
# Entidades maestras (se comparten entre tickets -> riesgo de duplicado)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Sucursal:
    direccion: str
    ciudad: str
    telefono: str

    @property
    def clave(self) -> tuple[str, str]:
        """Clave natural (coincide con el UNIQUE de la tabla)."""
        return (self.direccion, self.ciudad)


@dataclass(frozen=True)
class Empleado:
    codigo: str
    nombre: str
    apellidos: str

    @property
    def nombre_completo(self) -> str:
        return f"{self.nombre} {self.apellidos}"


@dataclass(frozen=True)
class Producto:
    nombre: str
    unidad_medida: str  # 'UD' o 'KG'
    precio_unitario: Decimal


# ---------------------------------------------------------------------------
# Entidades transaccionales (propias de cada ticket)
# ---------------------------------------------------------------------------
@dataclass
class LineaTicket:
    num_linea: int
    producto: Producto
    cantidad: Decimal
    precio_unitario: Decimal
    importe: Decimal


@dataclass
class Pago:
    metodo: str
    importe: Decimal
    autorizacion: str | None = None


class Nivel(Enum):
    """Gravedad de una incidencia."""

    WARNING = "WARNING"
    ERROR = "ERROR"


@dataclass
class Incidencia:
    """Algo que no impidió procesar el ticket pero hay que dejar en el log."""

    archivo: str
    num_linea: int | None
    mensaje: str
    nivel: Nivel = Nivel.WARNING
    descarta_linea: bool = False  # True si por su culpa se perdió una línea del ticket

    def __str__(self) -> str:
        donde = f"{self.archivo}:{self.num_linea}" if self.num_linea else self.archivo
        return f"{donde} | {self.mensaje}"


@dataclass
class Ticket:
    archivo: str
    numero: str
    fecha_hora: datetime
    sucursal: Sucursal
    empleado: Empleado
    lineas: list[LineaTicket]
    subtotal: Decimal
    iva_porcentaje: Decimal
    iva_importe: Decimal
    total: Decimal
    pago: Pago
    incidencias: list[Incidencia] = field(default_factory=list)
