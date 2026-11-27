"""Pruebas automáticas (unittest de la librería estándar, sin dependencias).

Ejecutar desde la raíz del proyecto:
    python -m unittest -v

Cada prueba parte de un ticket correcto y le introduce UN error, simulando
lo que el profesor puede hacer el día del examen ("cambio un dato y corro").
"""

from __future__ import annotations

import io
import re
import shutil
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from decimal import Decimal
from pathlib import Path

from ticket_miner import validadores as v
from ticket_miner.cli import main
from ticket_miner.generador_sql import sql_valor
from ticket_miner.modelos import ErrorFormato, TicketInvalido
from ticket_miner.parser import parsear_ticket
from ticket_miner.procesador import procesar_carpeta

RAIZ = Path(__file__).resolve().parent.parent
FACTURAS = RAIZ / "facturas"

TICKET_BASE = """\
          SUPERMERCADOS EL AHORRO
        Av. Principal #123 - Madrid
         CIF: B12345678  Tel: 910123456

------------------------------------------------
Fecha: 11/09/2025        Hora: 17:01
Cajero: 015 - Juan Pérez
Ticket: 20010001
------------------------------------------------
CANT  DESCRIPCIÓN                  IMPORTE
------------------------------------------------
  2   Pasta Spaghetti 500g              1.70 €
  1   Café Molido 250g                  3.80 €
  2.500 Manzana Golden (kg)               3.12 €
------------------------------------------------
SUBTOTAL                         8.62 €
IVA (21%)                        1.81 €
------------------------------------------------
TOTAL A PAGAR                   10.43 €
------------------------------------------------

FORMA DE PAGO: TARJETA
Autorización: 741486
------------------------------------------------

        ¡GRACIAS POR SU COMPRA!
     Conserve su ticket para cambios"""


class BaseConCarpeta(unittest.TestCase):
    """Crea una carpeta temporal por prueba y la borra al acabar."""

    def setUp(self) -> None:
        self.dir = Path(tempfile.mkdtemp())
        self.salida = self.dir / "out.sql"

    def tearDown(self) -> None:
        shutil.rmtree(self.dir, ignore_errors=True)

    def escribir(self, nombre: str, texto: str, encoding: str = "utf-8") -> Path:
        ruta = self.dir / nombre
        ruta.write_text(texto, encoding=encoding)
        return ruta

    def procesar(self, estricto: bool = False):
        return procesar_carpeta(self.dir, self.salida, estricto=estricto)


# ---------------------------------------------------------------------------
class TestValidadores(unittest.TestCase):
    def test_decimal_correcto(self):
        self.assertEqual(v.validar_decimal("13.00", "Importe"), Decimal("13.00"))

    def test_decimal_con_letra(self):
        with self.assertRaises(ErrorFormato):
            v.validar_decimal("1f.00", "Importe")

    def test_decimal_con_coma(self):
        with self.assertRaises(ErrorFormato):
            v.validar_decimal("1,70", "Importe")

    def test_demasiados_decimales(self):
        with self.assertRaises(ErrorFormato):
            v.validar_decimal("1.705", "Importe", max_decimales=2)

    def test_fecha_imposible(self):
        with self.assertRaises(ErrorFormato):
            v.validar_fecha_hora("31/02/2025", "10:00")

    def test_nombre_con_numeros(self):
        with self.assertRaises(ErrorFormato):
            v.validar_nombre_propio("Ju4n", "Nombre")

    def test_mismo_validador_para_nombre_y_apellidos(self):
        self.assertEqual(v.validar_nombre_propio("Pérez  García", "Apellidos"), "Pérez García")
        self.assertEqual(v.validar_nombre_propio("O'Brien", "Apellidos"), "O'Brien")

    def test_codigo_conserva_ceros(self):
        self.assertEqual(v.validar_entero("015", "Código", longitud=3), "015")

    def test_cif(self):
        self.assertEqual(v.validar_cif("b12345678"), "B12345678")
        with self.assertRaises(ErrorFormato):
            v.validar_cif("12345678B")

    def test_sql_escapa_comillas(self):
        self.assertEqual(sql_valor("O'Brien"), "'O''Brien'")
        self.assertEqual(sql_valor(None), "NULL")


# ---------------------------------------------------------------------------
class TestParser(BaseConCarpeta):
    def test_ticket_correcto(self):
        t = parsear_ticket(self.escribir("t.txt", TICKET_BASE))
        self.assertEqual(t.numero, "20010001")
        self.assertEqual(t.empleado.codigo, "015")
        self.assertEqual(t.empleado.apellidos, "Pérez")
        self.assertEqual(len(t.lineas), 3)
        self.assertEqual(t.lineas[2].producto.unidad_medida, "KG")
        self.assertEqual(t.lineas[2].cantidad, Decimal("2.500"))
        self.assertEqual(t.pago.autorizacion, "741486")
        self.assertEqual(t.incidencias, [])

    def test_documento_vacio(self):
        with self.assertRaisesRegex(TicketInvalido, "vacío"):
            parsear_ticket(self.escribir("t.txt", "   \n\n"))

    def test_cantidad_con_letra_descarta_solo_la_linea(self):
        t = parsear_ticket(self.escribir("t.txt", TICKET_BASE.replace("  1   Café", "  1f  Café")))
        self.assertEqual(len(t.lineas), 2)
        mensajes = " ".join(i.mensaje for i in t.incidencias)
        self.assertIn("Cantidad", mensajes)
        self.assertIn("SUBTOTAL", mensajes)  # el descuadre también queda en el log

    def test_cantidad_con_letra_en_modo_estricto_rechaza_ticket(self):
        with self.assertRaises(TicketInvalido):
            parsear_ticket(self.escribir("t.txt", TICKET_BASE.replace("  1   Café", "  1f  Café")),
                           estricto=True)

    def test_unidades_con_decimales(self):
        t = parsear_ticket(self.escribir("t.txt", TICKET_BASE.replace("  2   Pasta", "  1.5 Pasta")))
        self.assertTrue(any("no es entera" in i.mensaje for i in t.incidencias))

    def test_linea_sin_simbolo_euro(self):
        t = parsear_ticket(self.escribir("t.txt", TICKET_BASE.replace("3.80 €", "3.80")))
        self.assertEqual(len(t.lineas), 2)

    def test_fecha_invalida_rechaza_ticket(self):
        with self.assertRaisesRegex(TicketInvalido, "fecha"):
            parsear_ticket(self.escribir("t.txt", TICKET_BASE.replace("11/09/2025", "31/02/2025")))

    def test_falta_cajero(self):
        texto = re.sub(r"^Cajero:.*$", "", TICKET_BASE, flags=re.M)
        with self.assertRaisesRegex(TicketInvalido, "Cajero"):
            parsear_ticket(self.escribir("t.txt", texto))

    def test_total_mal_formado(self):
        with self.assertRaises(TicketInvalido):
            parsear_ticket(self.escribir("t.txt", TICKET_BASE.replace("10.43 €", "1O.43 €")))

    def test_total_descuadrado_se_avisa(self):
        t = parsear_ticket(self.escribir("t.txt", TICKET_BASE.replace("10.43 €", "99.99 €")))
        self.assertTrue(any("TOTAL" in i.mensaje for i in t.incidencias))

    def test_fichero_en_windows_1252(self):
        t = parsear_ticket(self.escribir("t.txt", TICKET_BASE, encoding="cp1252"))
        self.assertEqual(t.empleado.apellidos, "Pérez")
        self.assertTrue(any("UTF-8" in i.mensaje for i in t.incidencias))


# ---------------------------------------------------------------------------
class TestDuplicados(BaseConCarpeta):
    def test_cajero_y_productos_no_se_repiten(self):
        self.escribir("a.txt", TICKET_BASE)
        self.escribir("b.txt", TICKET_BASE.replace("20010001", "20010002"))
        r = self.procesar()
        self.assertEqual(len(r.cargados), 2)
        sql = self.salida.read_text(encoding="utf-8")
        self.assertEqual(sql.count("INSERT INTO empleado"), 1)
        self.assertEqual(sql.count("INSERT INTO producto"), 3)
        self.assertEqual(sql.count("INSERT INTO ticket "), 2)

    def test_id_cajero_repetido_con_otro_nombre(self):
        self.escribir("a.txt", TICKET_BASE)
        self.escribir("b.txt", TICKET_BASE.replace("20010001", "20010002")
                      .replace("Juan Pérez", "Ana Ruiz"))
        r = self.procesar()
        self.assertEqual(len(r.cargados), 1)
        self.assertIn("cajero repetido", r.rechazados["b.txt"])

    def test_ticket_duplicado(self):
        self.escribir("a.txt", TICKET_BASE)
        self.escribir("copia.txt", TICKET_BASE)
        r = self.procesar()
        self.assertIn("duplicado", r.rechazados["copia.txt"])

    def test_producto_con_distinta_capitalizacion_es_el_mismo(self):
        self.escribir("a.txt", TICKET_BASE)
        self.escribir("b.txt", TICKET_BASE.replace("20010001", "20010002")
                      .replace("Café Molido 250g", "CAFÉ MOLIDO 250G"))
        self.procesar()
        sql = self.salida.read_text(encoding="utf-8")
        self.assertEqual(sql.count("INSERT INTO producto"), 3)
        self.assertNotIn("'CAFÉ MOLIDO 250G'", sql)

    def test_resumen_cuenta_las_lineas_descartadas(self):
        self.escribir("a.txt", TICKET_BASE.replace("  1   Café", "  1f  Café"))
        resumen = self.procesar()
        self.assertEqual(resumen.lineas_descartadas, 1)

    def test_ticket_rechazado_no_deja_datos_a_medias(self):
        self.escribir("a.txt", TICKET_BASE)
        malo = (TICKET_BASE.replace("20010001", "20010002").replace("Juan Pérez", "Ana Ruiz")
                .replace("Pasta Spaghetti 500g", "Producto Nuevo"))
        self.escribir("b.txt", malo)
        r = self.procesar()
        self.assertNotIn("Producto Nuevo", self.salida.read_text(encoding="utf-8"))
        self.assertEqual(len(r.catalogo.productos), 3)


# ---------------------------------------------------------------------------
class TestCLI(unittest.TestCase):
    def ejecutar(self, *args: str) -> int:
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            return main(list(args))

    def test_carpeta_inexistente(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self.ejecutar(str(Path(tmp) / "no_existe"),
                                           "--log", str(Path(tmp) / "l.log")), 1)

    @unittest.skipUnless(FACTURAS.is_dir(), "no está la carpeta facturas/")
    def test_las_20_facturas_reales(self):
        with tempfile.TemporaryDirectory() as tmp:
            salida = Path(tmp) / "InsertUnderlineTicket.sql"
            codigo = self.ejecutar(str(FACTURAS), "-o", str(salida),
                                   "--log", str(Path(tmp) / "l.log"))
            self.assertEqual(codigo, 0)
            sql = salida.read_text(encoding="utf-8")
            self.assertEqual(sql.count("INSERT INTO ticket "), 20)
            self.assertEqual(sql.count("INSERT INTO empleado"), 7)
            self.assertEqual(sql.count("INSERT INTO producto"), 20)
            self.assertTrue(sql.rstrip().endswith("COMMIT;"))


if __name__ == "__main__":
    unittest.main()
