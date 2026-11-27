"""Parser de tickets: convierte un .txt de supermercado en un ``Ticket``.

Estructura del ticket (analizada a mano sobre las 20 facturas)::

        SUPERMERCADOS EL AHORRO               ┐
      Av. Principal #123 - Madrid             │ bloque 0: empresa + sucursal
       CIF: B12345678  Tel: 910123456         ┘ (parte FIJA)
    ------------------------------------------------
    Fecha: 11/09/2025        Hora: 17:01      ┐
    Cajero: 015 - Juan Pérez                  │ datos del ticket
    Ticket: 20010001                          ┘
    ------------------------------------------------
    CANT  DESCRIPCIÓN                  IMPORTE   <- cabecera de columnas
    ------------------------------------------------
      2   Pasta Spaghetti 500g        1.70 €  ┐ detalle (parte VARIABLE):
      2.500 Manzana Golden (kg)       3.12 €  ┘ se lee hasta la siguiente
    ------------------------------------------------    línea de guiones
    SUBTOTAL / IVA (21%) / TOTAL A PAGAR
    FORMA DE PAGO: TARJETA  [Autorización: 741486]

Estrategia:
1. Se trocea el texto en *bloques* separados por líneas de guiones.
2. Los campos de cabecera se buscan por su *etiqueta* ("Fecha:", "Cajero:"...)
   con expresiones regulares, así no dependemos de la posición exacta.
3. El detalle es el bloque que va justo después de la cabecera de columnas.

Política de errores (parseo robusto):
* Error en la cabecera, totales o pago -> ``TicketInvalido``: el ticket
  entero se descarta y se registra el motivo en el log.
* Error en UNA línea de detalle -> esa línea se descarta, se registra una
  ``Incidencia`` y el resto del ticket se procesa (modo normal).
  Con ``estricto=True`` cualquier línea errónea invalida el ticket.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from typing import NamedTuple, TypeVar

from . import validadores
from .modelos import (
    KILO,
    METODO_TARJETA,
    UNIDAD,
    Empleado,
    ErrorFormato,
    Incidencia,
    LineaTicket,
    Nivel,
    Pago,
    Producto,
    Sucursal,
    Ticket,
    TicketInvalido,
)

T = TypeVar("T")

# ---------------------------------------------------------------------------
# Expresiones regulares (una por "forma" de línea que conocemos)
# ---------------------------------------------------------------------------
RE_SEPARADOR = re.compile(r"^\s*-{10,}\s*$")
RE_DIRECCION = re.compile(r"^(?P<direccion>.+?)\s+-\s+(?P<ciudad>[^-]+)$")
RE_CIF_TEL = re.compile(r"CIF:\s*(?P<cif>\S+)\s+Tel:\s*(?P<tel>\S+)", re.IGNORECASE)
RE_FECHA_HORA = re.compile(r"^Fecha:\s*(?P<fecha>\S+)\s+Hora:\s*(?P<hora>\S+)", re.IGNORECASE)
RE_CAJERO = re.compile(r"^Cajero:\s*(?P<codigo>\S+)\s*-\s*(?P<nombre>.+)$", re.IGNORECASE)
RE_NUM_TICKET = re.compile(r"^Ticket:\s*(?P<numero>\S+)", re.IGNORECASE)
RE_CABECERA_COLUMNAS = re.compile(r"^\s*CANT\s+DESCRIPCI", re.IGNORECASE)
# Línea de detalle: <cantidad> <descripción> <importe> €
# La cantidad se captura como \S+ (cualquier cosa) A PROPÓSITO: así si viene
# "2f" la línea encaja y el validador da un error preciso ("Cantidad no es
# un número") en lugar de un genérico "línea no reconocida".
RE_LINEA = re.compile(r"^\s*(?P<cant>\S+)\s+(?P<desc>.+?)\s+(?P<importe>\S+)\s*€\s*$")
RE_SUBTOTAL = re.compile(r"^SUBTOTAL\s+(?P<valor>\S+)\s*€", re.IGNORECASE)
RE_IVA = re.compile(r"^IVA\s*\((?P<pct>[^)%]+)%\)\s+(?P<valor>\S+)\s*€", re.IGNORECASE)
RE_TOTAL = re.compile(r"^TOTAL A PAGAR\s+(?P<valor>\S+)\s*€", re.IGNORECASE)
RE_FORMA_PAGO = re.compile(r"^FORMA DE PAGO:\s*(?P<metodo>.+)$", re.IGNORECASE)
RE_AUTORIZACION = re.compile(r"^Autorizaci[oó]n:\s*(?P<codigo>\S+)", re.IGNORECASE)
RE_POR_PESO = re.compile(r"\(kg\)", re.IGNORECASE)

TOLERANCIA = Decimal("0.01")  # 1 céntimo de margen por redondeos
MAX_DECIMALES_CANTIDAD = 3  # los kilos admiten gramos: 2.500
LONGITUD_CODIGO_CAJERO = 3


# ---------------------------------------------------------------------------
# Tipos auxiliares
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Linea:
    """Una línea del fichero con su número real (para los mensajes de log)."""

    num: int
    texto: str


class Hallazgo(NamedTuple):
    """Resultado de una búsqueda: la coincidencia y la línea donde se halló."""

    coincidencia: re.Match[str]
    linea: Linea


@dataclass(frozen=True)
class Cabecera:
    """Datos fijos y de cabecera del ticket."""

    sucursal: Sucursal
    empleado: Empleado
    numero: str
    fecha_hora: datetime


@dataclass(frozen=True)
class Totales:
    subtotal: Decimal
    iva_porcentaje: Decimal
    iva_importe: Decimal
    total: Decimal


# ---------------------------------------------------------------------------
# Lectura y troceado
# ---------------------------------------------------------------------------
def leer_archivo(ruta: Path) -> tuple[str, list[str]]:
    """Lee el fichero en UTF-8; si falla, reintenta en cp1252 (Windows).

    Devuelve (texto, avisos). Lanza ``TicketInvalido`` si está vacío.
    """
    avisos: list[str] = []
    datos = ruta.read_bytes()
    try:
        texto = datos.decode("utf-8-sig")  # -sig elimina el BOM si lo hay
    except UnicodeDecodeError:
        texto = datos.decode("cp1252", errors="replace")
        avisos.append("el fichero no está en UTF-8; se ha leído como Windows-1252")
    if not texto.strip():
        raise TicketInvalido("documento vacío")
    return texto, avisos


def dividir_en_bloques(texto: str) -> list[list[Linea]]:
    """Trocea el ticket por las líneas de guiones, ignorando líneas en blanco."""
    bloques: list[list[Linea]] = [[]]
    for num, contenido in enumerate(texto.splitlines(), start=1):
        if RE_SEPARADOR.match(contenido):
            bloques.append([])
        elif contenido.strip():
            bloques[-1].append(Linea(num, contenido.strip()))
    return [bloque for bloque in bloques if bloque]


def buscar_opcional(lineas: list[Linea], patron: re.Pattern[str]) -> Hallazgo | None:
    """Primera línea que encaja con ``patron``, o ``None`` si no hay ninguna."""
    for linea in lineas:
        coincidencia = patron.search(linea.texto)
        if coincidencia:
            return Hallazgo(coincidencia, linea)
    return None


def buscar_obligatorio(lineas: list[Linea], patron: re.Pattern[str], campo: str) -> Hallazgo:
    """Como ``buscar_opcional``, pero si no aparece el ticket es inválido."""
    hallazgo = buscar_opcional(lineas, patron)
    if hallazgo is None:
        raise TicketInvalido(f"no se encuentra el campo '{campo}'")
    return hallazgo


def validar_en_linea(hallazgo: Hallazgo, convertir: Callable[[re.Match[str]], T]) -> T:
    """Aplica ``convertir`` a la coincidencia; si el dato es erróneo, el ticket
    es inválido y el error apunta a la línea concreta del fichero."""
    try:
        return convertir(hallazgo.coincidencia)
    except ErrorFormato as exc:
        raise TicketInvalido(str(exc), hallazgo.linea.num) from exc


# ---------------------------------------------------------------------------
# Parseo por secciones (una función por sección = una responsabilidad)
# ---------------------------------------------------------------------------
def parsear_sucursal(bloque: list[Linea]) -> Sucursal:
    """Bloque fijo de cabecera: razón social, dirección - ciudad, CIF y teléfono.

    Solo hay una empresa (la que emite todos los tickets), así que su razón
    social y su CIF se validan como parte del formato pero no se guardan.
    """
    if len(bloque) < 3:
        raise TicketInvalido("cabecera de empresa incompleta", bloque[0].num if bloque else None)
    validadores.validar_no_vacio(bloque[0].texto, "Razón social")

    direccion = RE_DIRECCION.match(bloque[1].texto)
    if not direccion:
        raise TicketInvalido(f"dirección sin formato 'Dirección - Ciudad': {bloque[1].texto!r}",
                             bloque[1].num)
    cif_tel = buscar_obligatorio(bloque, RE_CIF_TEL, "CIF/Tel").coincidencia

    validadores.validar_cif(cif_tel["cif"])
    return Sucursal(
        direccion=validadores.validar_no_vacio(direccion["direccion"], "Dirección"),
        ciudad=validadores.validar_nombre_propio(direccion["ciudad"], "Ciudad"),
        telefono=validadores.validar_telefono(cif_tel["tel"]),
    )


def parsear_empleado(codigo: str, nombre_completo: str) -> Empleado:
    """'015', 'Juan Pérez' -> Empleado(codigo='015', nombre='Juan', apellidos='Pérez')."""
    partes = nombre_completo.split()
    if len(partes) < 2:
        raise ErrorFormato("Cajero", nombre_completo, "debe incluir nombre y apellido")
    return Empleado(
        codigo=validadores.validar_entero(codigo, "Código de cajero",
                                          longitud=LONGITUD_CODIGO_CAJERO),
        nombre=validadores.validar_nombre_propio(partes[0], "Nombre del cajero"),
        apellidos=validadores.validar_nombre_propio(" ".join(partes[1:]),
                                                    "Apellidos del cajero"),
    )


def parsear_cabecera(bloques: list[list[Linea]], todas: list[Linea]) -> Cabecera:
    """Sucursal, fecha, cajero y número. Un error aquí invalida el ticket
    entero: sin esos datos no se puede garantizar la integridad."""
    try:
        sucursal = parsear_sucursal(bloques[0])
    except ErrorFormato as exc:
        raise TicketInvalido(str(exc), bloques[0][0].num) from exc

    fecha_hora = validar_en_linea(
        buscar_obligatorio(todas, RE_FECHA_HORA, "Fecha/Hora"),
        lambda m: validadores.validar_fecha_hora(m["fecha"], m["hora"]))
    empleado = validar_en_linea(
        buscar_obligatorio(todas, RE_CAJERO, "Cajero"),
        lambda m: parsear_empleado(m["codigo"], m["nombre"]))
    numero = validar_en_linea(
        buscar_obligatorio(todas, RE_NUM_TICKET, "Ticket"),
        lambda m: validadores.validar_entero(m["numero"], "Número de ticket"))
    return Cabecera(sucursal, empleado, numero, fecha_hora)


def parsear_linea_detalle(linea: Linea, num_linea: int) -> LineaTicket:
    """Convierte '  2   Pasta Spaghetti 500g   1.70 €' en una ``LineaTicket``.

    Lanza ``ErrorFormato`` si algún dato no es válido.
    """
    coincidencia = RE_LINEA.match(linea.texto)
    if not coincidencia:
        raise ErrorFormato("Línea de detalle", linea.texto,
                           "no tiene la forma 'CANTIDAD DESCRIPCIÓN IMPORTE €'")

    descripcion = " ".join(
        validadores.validar_no_vacio(coincidencia["desc"], "Descripción").split())
    por_peso = bool(RE_POR_PESO.search(descripcion))
    cantidad = validadores.validar_positivo(
        validadores.validar_decimal(coincidencia["cant"], "Cantidad",
                                    max_decimales=MAX_DECIMALES_CANTIDAD),
        "Cantidad")
    if not por_peso and cantidad != cantidad.to_integral_value():
        raise ErrorFormato("Cantidad", coincidencia["cant"],
                           f"'{descripcion}' se vende por unidades y la cantidad no es entera")
    importe = validadores.validar_positivo(
        validadores.validar_decimal(coincidencia["importe"], "Importe"), "Importe")
    precio_unitario = validadores.redondear_dinero(importe / cantidad)

    producto = Producto(nombre=descripcion,
                        unidad_medida=KILO if por_peso else UNIDAD,
                        precio_unitario=precio_unitario)
    return LineaTicket(num_linea=num_linea, producto=producto, cantidad=cantidad,
                       precio_unitario=precio_unitario, importe=importe)


def extraer_bloque_detalle(bloques: list[list[Linea]]) -> list[Linea]:
    """Devuelve el bloque que sigue a la cabecera 'CANT DESCRIPCIÓN IMPORTE'."""
    for i, bloque in enumerate(bloques):
        if RE_CABECERA_COLUMNAS.match(bloque[0].texto):
            if i + 1 >= len(bloques):
                break
            return bloques[i + 1]
    raise TicketInvalido("no se encuentra la sección de artículos (CANT DESCRIPCIÓN IMPORTE)")


def parsear_detalle(bloques: list[list[Linea]], archivo: str,
                    estricto: bool) -> tuple[list[LineaTicket], list[Incidencia]]:
    """Líneas de artículo. Una línea errónea se descarta (y se avisa), salvo en
    modo estricto, donde invalida el ticket."""
    lineas: list[LineaTicket] = []
    incidencias: list[Incidencia] = []
    for linea in extraer_bloque_detalle(bloques):
        try:
            lineas.append(parsear_linea_detalle(linea, num_linea=len(lineas) + 1))
        except ErrorFormato as exc:
            if estricto:
                raise TicketInvalido(f"línea de detalle inválida: {exc}", linea.num) from exc
            incidencias.append(Incidencia(archivo, linea.num, f"línea descartada -> {exc}",
                                          Nivel.ERROR, descarta_linea=True))
    if not lineas:
        raise TicketInvalido("el ticket no tiene ninguna línea de artículo válida")
    return lineas, incidencias


def parsear_totales(todas: list[Linea]) -> Totales:
    """SUBTOTAL, IVA (porcentaje e importe) y TOTAL A PAGAR."""
    subtotal = validar_en_linea(
        buscar_obligatorio(todas, RE_SUBTOTAL, "SUBTOTAL"),
        lambda m: validadores.validar_decimal(m["valor"], "SUBTOTAL"))
    total = validar_en_linea(
        buscar_obligatorio(todas, RE_TOTAL, "TOTAL A PAGAR"),
        lambda m: validadores.validar_decimal(m["valor"], "TOTAL A PAGAR"))
    iva_porcentaje, iva_importe = validar_en_linea(
        buscar_obligatorio(todas, RE_IVA, "IVA"),
        lambda m: (validadores.validar_decimal(m["pct"], "Porcentaje de IVA"),
                   validadores.validar_decimal(m["valor"], "IVA")))
    return Totales(subtotal, iva_porcentaje, iva_importe, total)


def parsear_pago(todas: list[Linea], total: Decimal,
                 archivo: str) -> tuple[Pago, list[Incidencia]]:
    """Forma de pago y, si la hay, su código de autorización."""
    forma_pago = buscar_obligatorio(todas, RE_FORMA_PAGO, "Forma de pago")
    metodo = validadores.validar_no_vacio(
        forma_pago.coincidencia["metodo"], "Forma de pago").upper()

    autorizacion = None
    hallazgo_autorizacion = buscar_opcional(todas, RE_AUTORIZACION)
    if hallazgo_autorizacion:
        autorizacion = validar_en_linea(
            hallazgo_autorizacion,
            lambda m: validadores.validar_entero(m["codigo"], "Autorización"))

    incidencias: list[Incidencia] = []
    if metodo == METODO_TARJETA and autorizacion is None:
        incidencias.append(Incidencia(archivo, forma_pago.linea.num,
                                      "pago con tarjeta sin código de autorización"))
    return Pago(metodo=metodo, importe=total, autorizacion=autorizacion), incidencias


# ---------------------------------------------------------------------------
# Función principal
# ---------------------------------------------------------------------------
def parsear_ticket(ruta: Path, estricto: bool = False) -> Ticket:
    """Lee ``ruta`` y devuelve un ``Ticket`` validado.

    Lanza ``TicketInvalido`` si el ticket no se puede cargar. Las incidencias
    no bloqueantes quedan en ``ticket.incidencias``.
    """
    archivo = ruta.name
    texto, avisos = leer_archivo(ruta)
    incidencias = [Incidencia(archivo, None, aviso) for aviso in avisos]
    bloques = dividir_en_bloques(texto)
    todas = [linea for bloque in bloques for linea in bloque]

    cabecera = parsear_cabecera(bloques, todas)
    lineas, incidencias_detalle = parsear_detalle(bloques, archivo, estricto)
    totales = parsear_totales(todas)
    pago, incidencias_pago = parsear_pago(todas, totales.total, archivo)

    ticket = Ticket(
        archivo=archivo, numero=cabecera.numero, fecha_hora=cabecera.fecha_hora,
        sucursal=cabecera.sucursal, empleado=cabecera.empleado,
        lineas=lineas, subtotal=totales.subtotal, iva_porcentaje=totales.iva_porcentaje,
        iva_importe=totales.iva_importe, total=totales.total, pago=pago,
        incidencias=incidencias + incidencias_detalle + incidencias_pago,
    )
    ticket.incidencias.extend(comprobar_totales(ticket))
    if estricto and any(i.nivel is Nivel.ERROR for i in ticket.incidencias):
        raise TicketInvalido("descuadre en los totales (modo estricto)")
    return ticket


def _descuadre(archivo: str, mensaje: str) -> Incidencia:
    return Incidencia(archivo, None, mensaje, Nivel.ERROR)


def comprobar_totales(ticket: Ticket) -> list[Incidencia]:
    """Verifica que el ticket cuadra: suma de líneas, IVA y total.

    Si se descartó alguna línea, el subtotal impreso ya no cuadrará con la
    suma de las líneas cargadas: se avisa para que quede constancia.
    """
    incidencias: list[Incidencia] = []
    suma = sum((linea.importe for linea in ticket.lineas), Decimal("0"))
    iva_calculado = validadores.redondear_dinero(
        ticket.subtotal * ticket.iva_porcentaje / 100)

    if abs(suma - ticket.subtotal) > TOLERANCIA:
        incidencias.append(_descuadre(
            ticket.archivo,
            f"la suma de las líneas cargadas ({suma}) no coincide con el SUBTOTAL impreso "
            f"({ticket.subtotal})"))
    if abs(iva_calculado - ticket.iva_importe) > TOLERANCIA:
        incidencias.append(_descuadre(
            ticket.archivo,
            f"IVA impreso {ticket.iva_importe} distinto del calculado {iva_calculado}"))
    if abs(ticket.subtotal + ticket.iva_importe - ticket.total) > TOLERANCIA:
        incidencias.append(_descuadre(
            ticket.archivo,
            f"TOTAL impreso {ticket.total} distinto de SUBTOTAL + IVA "
            f"({ticket.subtotal + ticket.iva_importe})"))
    return incidencias
