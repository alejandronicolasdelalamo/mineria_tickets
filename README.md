# Proyecto integrador: de tickets de supermercado a SQL

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white)
![Tests](https://img.shields.io/badge/tests-29%20OK-brightgreen)

Este programa lee los tickets de supermercado que están en la carpeta `facturas/` (archivos `.txt`) y crea un
archivo `InsertUnderlineTicket.sql` con todos los `INSERT` para cargar los datos en una base de datos MySQL.
Como base para tener las ideas claras me apoyé en Figma.

![Ejecución del script](capturas/03_ejecucion_script.png)

## Así funciona

**De un ticket en texto...**

![Ticket de ejemplo](capturas/02_factura_ejemplo.png)

**...a datos relacionados en MySQL**

![Tablas y filas cargadas](capturas/07_bd_tablas_y_filas.png)

![Consulta de un ticket](capturas/08_bd_consulta_ticket.png)

<details>
<summary>Más capturas: SQL generado, claves foráneas, pruebas y control de errores</summary>

![SQL generado](capturas/04_sql_generado.png)
![Claves foráneas](capturas/09_bd_claves_foraneas.png)
![Pruebas](capturas/05_tests.png)
![Control de errores](capturas/06_demo_errores.png)

</details>

## Qué necesitas

- Python 3.10 o superior (no hay que instalar ninguna librería)
- MySQL y MySQL Workbench

## Cómo ponerlo a funcionar

1. **Crear la base de datos.** Abre `sql/ddl.sql` en MySQL Workbench y ejecútalo (el rayito). Crea la base de datos
   `supermercado_tickets` con todas sus tablas.
2. **Generar los inserts.** Desde una terminal, en la carpeta del proyecto:

   ```
   python build_insert_from_tickets.py facturas/
   ```

   Esto crea `InsertUnderlineTicket.sql` y un `errores_procesamiento.log`.
3. **Cargar los datos.** Abre `InsertUnderlineTicket.sql` en Workbench y ejecútalo.
4. **Comprobar.** Por ejemplo `SELECT COUNT(*) FROM ticket;` debería dar 20.

Si algún ticket está mal (archivo vacío, fecha inválida, cajero repetido con otro nombre...) no se carga y el motivo
queda escrito en `errores_procesamiento.log`.

Para ver cómo reacciona a los errores hay otra carpeta, `facturas_demo_errores/`, con las 20 facturas más 5 estropeadas
a propósito:

```
python build_insert_from_tickets.py facturas_demo_errores/ -o demo.sql --log demo.log
```

Para pasar las pruebas: `python -m unittest`

## Cómo he diseñado la base de datos

Mirando los tickets vi que cada uno tiene una cabecera (tienda, fecha, cajero, número), unas líneas de productos, los
totales y la forma de pago. De ahí salen estas tablas (el diagrama está en [`docs/modelo_er.md`](docs/modelo_er.md)):

| Tabla | Para qué sirve |
|---|---|
| `sucursal` | La tienda donde se hace la venta |
| `empleado` | El cajero (su código se guarda como texto para no perder el `015`) |
| `producto` | Cada producto, por unidad (UD) o por peso (KG) |
| `ticket` | La cabecera de la venta y sus totales |
| `ticket_linea` | Cada línea del ticket: producto, cantidad, precio e importe |
| `metodo_pago` | TARJETA o EFECTIVO, para no repetir el texto en cada pago |
| `pago` | Cómo se pagó cada ticket (la autorización solo existe con tarjeta) |

No hay tabla de empresa porque todos los tickets son de la misma, así que guardarla no aportaba nada.

El dinero está en `DECIMAL` (nunca `FLOAT`) y las cantidades en `DECIMAL(10,3)` para poder vender a kilos.

## Cómo evito los duplicados

- Antes de crear un `INSERT` el programa comprueba en memoria si ese empleado, producto o sucursal ya se había visto.
- En el `.sql`, cada `INSERT` lleva un `WHERE NOT EXISTS`, así que se puede ejecutar dos veces sin duplicar datos.
- Si un cajero aparece con el mismo código pero otro nombre, o un ticket repite número, ese ticket se rechaza y
  se anota en el log.

## Qué hay en cada archivo

```
build_insert_from_tickets.py   se ejecuta este
ticket_miner/
  parser.py         lee un .txt y lo convierte en un ticket
  validadores.py    comprueba fechas, números, CIF, teléfonos...
  catalogo.py       controla los duplicados
  generador_sql.py  escribe el .sql
  procesador.py     recorre la carpeta y junta todo
  cli.py            argumentos de la terminal y mensajes por pantalla
  modelos.py        las clases de cada tabla
sql/ddl.sql         crea la base de datos
tests/              pruebas
capturas/           capturas de pantalla de todo el proceso
facturas/           los 20 tickets
```
