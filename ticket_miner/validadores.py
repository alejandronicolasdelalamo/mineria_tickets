"""Validadores reutilizables: texto -> dato tipado, o ``ErrorFormato``.

Cada función tiene UNA responsabilidad y no sabe nada de tickets: recibe el
texto y el nombre del campo (para el mensaje de error). Así, por ejemplo,
``validar_nombre_propio`` sirve igual para el nombre que para los apellidos
del cajero, sin duplicar código.

Se usa ``Decimal`` (no ``float``) para el dinero: 0.1 + 0.2 en float da
0.30000000000000004; en Decimal da 0.3 exacto, igual que DECIMAL en MySQL.
"""

from __future__ import annotations

import re
from datetime import datetime
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

from .modelos import ErrorFormato

# Patrones compilados una sola vez (más eficiente que compilar en cada uso).
_RE_DECIMAL = re.compile(r"^\d+(?:\.(\d+))?$")
_RE_CIF = re.compile(r"^[A-HJNPQRSUVW]\d{7}[0-9A-J]$")
_RE_TELEFONO = re.compile(r"^[6789]\d{8}$")
_RE_SOLO_DIGITOS = re.compile(r"^\d+$")


def validar_no_vacio(texto: str | None, campo: str) -> str:
    """Devuelve el texto sin espacios laterales; error si queda vacío."""
    if texto is None or not texto.strip():
        raise ErrorFormato(campo, texto or "", "el campo está vacío")
    return texto.strip()


def validar_decimal(texto: str, campo: str, max_decimales: int = 2) -> Decimal:
    """Convierte '13.00' -> Decimal('13.00').

    Rechaza letras, negativos, comas y más decimales de los permitidos.
    """
    texto = validar_no_vacio(texto, campo)
    coincidencia = _RE_DECIMAL.match(texto)
    if not coincidencia:
        raise ErrorFormato(campo, texto, "no es un número decimal válido (formato 0.00)")
    decimales = coincidencia.group(1) or ""
    if len(decimales) > max_decimales:
        raise ErrorFormato(campo, texto, f"admite como máximo {max_decimales} decimales")
    try:
        return Decimal(texto)
    except InvalidOperation as exc:  # defensivo: el regex ya lo garantiza
        raise ErrorFormato(campo, texto, "no es convertible a número") from exc


def validar_positivo(valor: Decimal, campo: str) -> Decimal:
    """Error si el valor es 0 (una cantidad o un importe nunca son 0)."""
    if valor <= 0:
        raise ErrorFormato(campo, str(valor), "debe ser mayor que 0")
    return valor


def validar_entero(texto: str, campo: str, longitud: int | None = None) -> str:
    """Valida un código numérico ('015') y lo devuelve como *texto*.

    Se devuelve str y no int para no perder los ceros a la izquierda.
    """
    texto = validar_no_vacio(texto, campo)
    if not _RE_SOLO_DIGITOS.match(texto):
        raise ErrorFormato(campo, texto, "solo puede contener dígitos")
    if longitud is not None and len(texto) != longitud:
        raise ErrorFormato(campo, texto, f"debe tener exactamente {longitud} dígitos")
    return texto


def validar_fecha_hora(fecha: str, hora: str) -> datetime:
    """'11/09/2025' + '17:01' -> datetime. strptime ya valida 31/02, 25:00..."""
    fecha = validar_no_vacio(fecha, "Fecha")
    hora = validar_no_vacio(hora, "Hora")
    try:
        return datetime.strptime(f"{fecha} {hora}", "%d/%m/%Y %H:%M")
    except ValueError as exc:
        raise ErrorFormato("Fecha/Hora", f"{fecha} {hora}",
                           "no es una fecha dd/mm/aaaa hh:mm válida") from exc


def validar_nombre_propio(texto: str, campo: str) -> str:
    """Nombre o apellidos: solo letras (con tildes), espacios, guion y apóstrofo.

    Se usa tanto para el nombre como para los apellidos (misma lógica,
    una sola función).
    """
    texto = validar_no_vacio(texto, campo)
    limpio = texto.replace(" ", "").replace("-", "").replace("'", "")
    if not limpio.isalpha():
        raise ErrorFormato(campo, texto, "solo puede contener letras")
    return " ".join(texto.split())  # normaliza espacios dobles


def validar_cif(texto: str) -> str:
    """CIF español: letra + 7 dígitos + carácter de control."""
    texto = validar_no_vacio(texto, "CIF").upper()
    if not _RE_CIF.match(texto):
        raise ErrorFormato("CIF", texto, "no tiene formato de CIF (p. ej. B12345678)")
    return texto


def validar_telefono(texto: str) -> str:
    """Teléfono español de 9 dígitos que empieza por 6, 7, 8 o 9."""
    texto = validar_no_vacio(texto, "Teléfono").replace(" ", "")
    if not _RE_TELEFONO.match(texto):
        raise ErrorFormato("Teléfono", texto, "debe tener 9 dígitos")
    return texto


def redondear_dinero(valor: Decimal) -> Decimal:
    """Redondeo comercial a céntimos (ROUND_HALF_UP, como en caja)."""
    return valor.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
