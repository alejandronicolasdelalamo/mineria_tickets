# Modelo entidad-relación

Pega el bloque en <https://mermaid.live> o en draw.io (*Organizar → Insertar → Avanzado → Mermaid*)
para exportarlo como imagen. También puedes sacarlo en MySQL Workbench con
*Database → Reverse Engineer* después de ejecutar `sql/ddl.sql`.

```mermaid
erDiagram
    SUCURSAL ||--o{ TICKET : "emite"
    EMPLEADO ||--o{ TICKET : "cobra"
    TICKET ||--|{ TICKET_LINEA : "contiene"
    PRODUCTO ||--o{ TICKET_LINEA : "aparece en"
    TICKET ||--|| PAGO : "se paga con"
    METODO_PAGO ||--o{ PAGO : "tipo de"

    SUCURSAL {
        int id_sucursal PK
        varchar direccion UK "UK(direccion, ciudad)"
        varchar ciudad
        char telefono
    }
    EMPLEADO {
        int id_empleado PK
        char codigo UK "015"
        varchar nombre
        varchar apellidos
    }
    PRODUCTO {
        int id_producto PK
        varchar nombre UK
        enum unidad_medida "UD | KG"
        decimal precio_unitario
    }
    METODO_PAGO {
        tinyint id_metodo_pago PK
        varchar nombre UK "TARJETA | EFECTIVO"
    }
    TICKET {
        int id_ticket PK
        varchar numero UK "20010001"
        datetime fecha_hora
        int id_sucursal FK
        int id_empleado FK
        decimal subtotal
        decimal iva_porcentaje
        decimal iva_importe
        decimal total
    }
    TICKET_LINEA {
        int id_ticket PK, FK
        smallint num_linea PK
        int id_producto FK
        decimal cantidad "10,3: 2 ó 2.500 kg"
        decimal precio_unitario
        decimal importe
    }
    PAGO {
        int id_pago PK
        int id_ticket FK, UK
        tinyint id_metodo_pago FK
        decimal importe
        varchar autorizacion "NULL si efectivo"
    }
```

## Del ticket a las tablas

| Dato en el ticket | Tabla.columna |
|---|---|
| `SUPERMERCADOS EL AHORRO` y `CIF: B12345678` | no se guardan (solo hay una empresa) |
| `Av. Principal #123 - Madrid` | `sucursal.direccion` + `sucursal.ciudad` |
| `Tel: 910123456` | `sucursal.telefono` |
| `Fecha: 11/09/2025  Hora: 17:01` | `ticket.fecha_hora` |
| `Cajero: 015 - Juan Pérez` | `empleado.codigo`, `nombre`, `apellidos` |
| `Ticket: 20010001` | `ticket.numero` |
| `2   Pasta Spaghetti 500g   1.70 €` | `ticket_linea` (cantidad, importe) + `producto` |
| `(kg)` en la descripción | `producto.unidad_medida = 'KG'` |
| `SUBTOTAL / IVA (21%) / TOTAL` | `ticket.subtotal`, `iva_porcentaje`, `iva_importe`, `total` |
| `FORMA DE PAGO: TARJETA` | `metodo_pago.nombre` (vía `pago`) |
| `Autorización: 741486` | `pago.autorizacion` |
