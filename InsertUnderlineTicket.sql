-- ==================================================================
--  InsertUnderlineTicket.sql
--  Generado automáticamente por build_insert_from_tickets.py
--  Fecha de generación : 2026-11-24 17:23:43
--  Carpeta de origen   : facturas
--  Tickets incluidos   : 20
--  Requisito: ejecutar antes sql/ddl.sql
-- ==================================================================

SET NAMES utf8mb4;
USE supermercado_tickets;

START TRANSACTION;

-- ------------------------------------------------------------------
-- SUCURSAL
-- ------------------------------------------------------------------
INSERT INTO sucursal (direccion, ciudad, telefono)
SELECT 'Av. Principal #123', 'Madrid', '910123456' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid');

-- EMPLEADO (7 cajeros distintos)
INSERT INTO empleado (codigo, nombre, apellidos)
SELECT '015', 'Juan', 'Pérez' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM empleado WHERE codigo = '015');
INSERT INTO empleado (codigo, nombre, apellidos)
SELECT '033', 'Laura', 'García' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM empleado WHERE codigo = '033');
INSERT INTO empleado (codigo, nombre, apellidos)
SELECT '011', 'Carlos', 'Ruiz' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM empleado WHERE codigo = '011');
INSERT INTO empleado (codigo, nombre, apellidos)
SELECT '028', 'Ana', 'Fernández' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM empleado WHERE codigo = '028');
INSERT INTO empleado (codigo, nombre, apellidos)
SELECT '019', 'Sofía', 'Martínez' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM empleado WHERE codigo = '019');
INSERT INTO empleado (codigo, nombre, apellidos)
SELECT '042', 'Diego', 'Gómez' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM empleado WHERE codigo = '042');
INSERT INTO empleado (codigo, nombre, apellidos)
SELECT '024', 'Marta', 'López' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM empleado WHERE codigo = '024');

-- PRODUCTO (20 productos distintos)
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Pasta Spaghetti 500g', 'UD', 0.85 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Pasta Spaghetti 500g');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Café Molido 250g', 'UD', 3.80 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Café Molido 250g');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Arroz Redondo 1kg', 'UD', 1.15 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Arroz Redondo 1kg');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Aceite de Oliva 1L', 'UD', 6.50 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Aceite de Oliva 1L');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Sal Fina 1kg', 'UD', 0.50 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Sal Fina 1kg');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Manzana Golden (kg)', 'KG', 1.25 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Manzana Golden (kg)');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Pechuga de Pollo (kg)', 'KG', 6.20 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Pechuga de Pollo (kg)');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Cebolla (kg)', 'KG', 1.10 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Cebolla (kg)');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Huevos Camperos 12u', 'UD', 3.10 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Huevos Camperos 12u');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Pimiento Rojo (kg)', 'KG', 2.40 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Pimiento Rojo (kg)');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Queso Manchego 250g', 'UD', 4.20 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Queso Manchego 250g');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Leche Entera 1L', 'UD', 0.95 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Leche Entera 1L');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Tomate Triturado 400g', 'UD', 0.90 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Tomate Triturado 400g');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Galletas María 200g', 'UD', 0.80 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Galletas María 200g');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Banana (kg)', 'KG', 1.75 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Banana (kg)');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Azúcar 1kg', 'UD', 1.10 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Azúcar 1kg');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Pan Baguette 250g', 'UD', 0.70 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Pan Baguette 250g');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Mantequilla 250g', 'UD', 1.60 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Mantequilla 250g');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Yogur Natural 125g', 'UD', 0.45 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Yogur Natural 125g');
INSERT INTO producto (nombre, unidad_medida, precio_unitario)
SELECT 'Refresco Cola 2L', 'UD', 1.30 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM producto WHERE nombre = 'Refresco Cola 2L');

-- METODO_PAGO
INSERT INTO metodo_pago (nombre)
SELECT 'TARJETA' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM metodo_pago WHERE nombre = 'TARJETA');
INSERT INTO metodo_pago (nombre)
SELECT 'EFECTIVO' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM metodo_pago WHERE nombre = 'EFECTIVO');

-- ------------------------------------------------------------------
-- Ticket 20010001  (factura_001.txt)  ·  6 líneas  ·  30.76 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010001', '2025-09-11 17:01:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '015'), 25.42, 21, 5.34, 30.76 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010001');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010001');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Pasta Spaghetti 500g'), 2, 0.85, 1.70),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Café Molido 250g'), 1, 3.80, 3.80),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Arroz Redondo 1kg'), 2, 1.15, 2.30),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Aceite de Oliva 1L'), 2, 6.50, 13.00),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Sal Fina 1kg'), 3, 0.50, 1.50),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Manzana Golden (kg)'), 2.500, 1.25, 3.12);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'TARJETA'), 30.76, '741486');

-- ------------------------------------------------------------------
-- Ticket 20010002  (factura_002.txt)  ·  8 líneas  ·  34.00 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010002', '2025-09-12 18:26:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '033'), 28.10, 21, 5.90, 34.00 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010002');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010002');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Manzana Golden (kg)'), 0.500, 1.24, 0.62),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Pechuga de Pollo (kg)'), 1, 6.20, 6.20),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Sal Fina 1kg'), 2, 0.50, 1.00),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Cebolla (kg)'), 1.250, 1.10, 1.38),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Huevos Camperos 12u'), 1, 3.10, 3.10),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Pimiento Rojo (kg)'), 1.500, 2.40, 3.60),
    (@id_ticket, 7, (SELECT id_producto FROM producto WHERE nombre = 'Queso Manchego 250g'), 2, 4.20, 8.40),
    (@id_ticket, 8, (SELECT id_producto FROM producto WHERE nombre = 'Café Molido 250g'), 1, 3.80, 3.80);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'EFECTIVO'), 34.00, NULL);

-- ------------------------------------------------------------------
-- Ticket 20010003  (factura_003.txt)  ·  7 líneas  ·  26.98 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010003', '2025-09-13 10:15:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '011'), 22.30, 21, 4.68, 26.98 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010003');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010003');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Cebolla (kg)'), 2, 1.10, 2.20),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Huevos Camperos 12u'), 1, 3.10, 3.10),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Pasta Spaghetti 500g'), 3, 0.85, 2.55),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Queso Manchego 250g'), 2, 4.20, 8.40),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Sal Fina 1kg'), 1, 0.50, 0.50),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Leche Entera 1L'), 3, 0.95, 2.85),
    (@id_ticket, 7, (SELECT id_producto FROM producto WHERE nombre = 'Tomate Triturado 400g'), 3, 0.90, 2.70);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'EFECTIVO'), 26.98, NULL);

-- ------------------------------------------------------------------
-- Ticket 20010004  (factura_004.txt)  ·  6 líneas  ·  21.90 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010004', '2025-09-14 10:29:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '028'), 18.10, 21, 3.80, 21.90 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010004');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010004');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Galletas María 200g'), 2, 0.80, 1.60),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Arroz Redondo 1kg'), 3, 1.15, 3.45),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Banana (kg)'), 1, 1.75, 1.75),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Huevos Camperos 12u'), 1, 3.10, 3.10),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Aceite de Oliva 1L'), 1, 6.50, 6.50),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Pasta Spaghetti 500g'), 2, 0.85, 1.70);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'TARJETA'), 21.90, '257572');

-- ------------------------------------------------------------------
-- Ticket 20010005  (factura_005.txt)  ·  10 líneas  ·  39.63 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010005', '2025-09-15 13:37:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '019'), 32.75, 21, 6.88, 39.63 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010005');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010005');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Tomate Triturado 400g'), 2, 0.90, 1.80),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Huevos Camperos 12u'), 1, 3.10, 3.10),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Azúcar 1kg'), 1, 1.10, 1.10),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Pimiento Rojo (kg)'), 2.500, 2.40, 6.00),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Pan Baguette 250g'), 2, 0.70, 1.40),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Galletas María 200g'), 1, 0.80, 0.80),
    (@id_ticket, 7, (SELECT id_producto FROM producto WHERE nombre = 'Mantequilla 250g'), 3, 1.60, 4.80),
    (@id_ticket, 8, (SELECT id_producto FROM producto WHERE nombre = 'Café Molido 250g'), 3, 3.80, 11.40),
    (@id_ticket, 9, (SELECT id_producto FROM producto WHERE nombre = 'Yogur Natural 125g'), 1, 0.45, 0.45),
    (@id_ticket, 10, (SELECT id_producto FROM producto WHERE nombre = 'Leche Entera 1L'), 2, 0.95, 1.90);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'TARJETA'), 39.63, '114488');

-- ------------------------------------------------------------------
-- Ticket 20010006  (factura_006.txt)  ·  10 líneas  ·  41.44 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010006', '2025-09-16 17:35:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '042'), 34.25, 21, 7.19, 41.44 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010006');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010006');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Sal Fina 1kg'), 2, 0.50, 1.00),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Banana (kg)'), 1, 1.75, 1.75),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Arroz Redondo 1kg'), 1, 1.15, 1.15),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Café Molido 250g'), 1, 3.80, 3.80),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Queso Manchego 250g'), 1, 4.20, 4.20),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Aceite de Oliva 1L'), 2, 6.50, 13.00),
    (@id_ticket, 7, (SELECT id_producto FROM producto WHERE nombre = 'Manzana Golden (kg)'), 1, 1.25, 1.25),
    (@id_ticket, 8, (SELECT id_producto FROM producto WHERE nombre = 'Leche Entera 1L'), 3, 0.95, 2.85),
    (@id_ticket, 9, (SELECT id_producto FROM producto WHERE nombre = 'Yogur Natural 125g'), 1, 0.45, 0.45),
    (@id_ticket, 10, (SELECT id_producto FROM producto WHERE nombre = 'Pimiento Rojo (kg)'), 2, 2.40, 4.80);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'TARJETA'), 41.44, '253659');

-- ------------------------------------------------------------------
-- Ticket 20010007  (factura_007.txt)  ·  9 líneas  ·  35.21 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010007', '2025-09-17 10:57:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '024'), 29.10, 21, 6.11, 35.21 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010007');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010007');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Huevos Camperos 12u'), 2, 3.10, 6.20),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Queso Manchego 250g'), 1, 4.20, 4.20),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Aceite de Oliva 1L'), 1, 6.50, 6.50),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Pechuga de Pollo (kg)'), 1, 6.20, 6.20),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Azúcar 1kg'), 1, 1.10, 1.10),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Leche Entera 1L'), 2, 0.95, 1.90),
    (@id_ticket, 7, (SELECT id_producto FROM producto WHERE nombre = 'Galletas María 200g'), 2, 0.80, 1.60),
    (@id_ticket, 8, (SELECT id_producto FROM producto WHERE nombre = 'Sal Fina 1kg'), 1, 0.50, 0.50),
    (@id_ticket, 9, (SELECT id_producto FROM producto WHERE nombre = 'Yogur Natural 125g'), 2, 0.45, 0.90);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'TARJETA'), 35.21, '286629');

-- ------------------------------------------------------------------
-- Ticket 20010008  (factura_008.txt)  ·  7 líneas  ·  46.16 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010008', '2025-09-18 19:12:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '015'), 38.15, 21, 8.01, 46.16 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010008');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010008');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Sal Fina 1kg'), 2, 0.50, 1.00),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Pechuga de Pollo (kg)'), 2.500, 6.20, 15.50),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Pimiento Rojo (kg)'), 1, 2.40, 2.40),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Tomate Triturado 400g'), 3, 0.90, 2.70),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Queso Manchego 250g'), 3, 4.20, 12.60),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Leche Entera 1L'), 3, 0.95, 2.85),
    (@id_ticket, 7, (SELECT id_producto FROM producto WHERE nombre = 'Cebolla (kg)'), 1, 1.10, 1.10);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'TARJETA'), 46.16, '656754');

-- ------------------------------------------------------------------
-- Ticket 20010009  (factura_009.txt)  ·  10 líneas  ·  37.81 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010009', '2025-09-19 13:36:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '033'), 31.25, 21, 6.56, 37.81 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010009');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010009');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Pasta Spaghetti 500g'), 3, 0.85, 2.55),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Refresco Cola 2L'), 3, 1.30, 3.90),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Banana (kg)'), 2, 1.75, 3.50),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Pechuga de Pollo (kg)'), 0.500, 6.20, 3.10),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Leche Entera 1L'), 3, 0.95, 2.85),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Cebolla (kg)'), 0.500, 1.10, 0.55),
    (@id_ticket, 7, (SELECT id_producto FROM producto WHERE nombre = 'Azúcar 1kg'), 1, 1.10, 1.10),
    (@id_ticket, 8, (SELECT id_producto FROM producto WHERE nombre = 'Arroz Redondo 1kg'), 2, 1.15, 2.30),
    (@id_ticket, 9, (SELECT id_producto FROM producto WHERE nombre = 'Pan Baguette 250g'), 3, 0.70, 2.10),
    (@id_ticket, 10, (SELECT id_producto FROM producto WHERE nombre = 'Huevos Camperos 12u'), 3, 3.10, 9.30);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'TARJETA'), 37.81, '388285');

-- ------------------------------------------------------------------
-- Ticket 20010010  (factura_010.txt)  ·  8 líneas  ·  26.80 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010010', '2025-09-20 17:58:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '011'), 22.15, 21, 4.65, 26.80 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010010');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010010');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Azúcar 1kg'), 1, 1.10, 1.10),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Pasta Spaghetti 500g'), 2, 0.85, 1.70),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Mantequilla 250g'), 2, 1.60, 3.20),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Aceite de Oliva 1L'), 1, 6.50, 6.50),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Cebolla (kg)'), 1, 1.10, 1.10),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Café Molido 250g'), 2, 3.80, 7.60),
    (@id_ticket, 7, (SELECT id_producto FROM producto WHERE nombre = 'Yogur Natural 125g'), 1, 0.45, 0.45),
    (@id_ticket, 8, (SELECT id_producto FROM producto WHERE nombre = 'Sal Fina 1kg'), 1, 0.50, 0.50);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'TARJETA'), 26.80, '132091');

-- ------------------------------------------------------------------
-- Ticket 20010011  (factura_011.txt)  ·  7 líneas  ·  48.40 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010011', '2025-09-21 11:53:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '028'), 40.00, 21, 8.40, 48.40 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010011');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010011');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Azúcar 1kg'), 3, 1.10, 3.30),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Galletas María 200g'), 2, 0.80, 1.60),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Huevos Camperos 12u'), 2, 3.10, 6.20),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Aceite de Oliva 1L'), 1, 6.50, 6.50),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Café Molido 250g'), 3, 3.80, 11.40),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Queso Manchego 250g'), 2, 4.20, 8.40),
    (@id_ticket, 7, (SELECT id_producto FROM producto WHERE nombre = 'Refresco Cola 2L'), 2, 1.30, 2.60);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'TARJETA'), 48.40, '539623');

-- ------------------------------------------------------------------
-- Ticket 20010012  (factura_012.txt)  ·  6 líneas  ·  17.18 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010012', '2025-09-22 13:25:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '019'), 14.20, 21, 2.98, 17.18 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010012');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010012');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Refresco Cola 2L'), 1, 1.30, 1.30),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Pasta Spaghetti 500g'), 1, 0.85, 0.85),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Yogur Natural 125g'), 1, 0.45, 0.45),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Tomate Triturado 400g'), 3, 0.90, 2.70),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Sal Fina 1kg'), 1, 0.50, 0.50),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Queso Manchego 250g'), 2, 4.20, 8.40);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'EFECTIVO'), 17.18, NULL);

-- ------------------------------------------------------------------
-- Ticket 20010013  (factura_013.txt)  ·  6 líneas  ·  33.94 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010013', '2025-09-23 16:10:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '042'), 28.05, 21, 5.89, 33.94 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010013');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010013');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Yogur Natural 125g'), 3, 0.45, 1.35),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Queso Manchego 250g'), 3, 4.20, 12.60),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Galletas María 200g'), 2, 0.80, 1.60),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Refresco Cola 2L'), 1, 1.30, 1.30),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Arroz Redondo 1kg'), 3, 1.15, 3.45),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Pechuga de Pollo (kg)'), 1.250, 6.20, 7.75);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'TARJETA'), 33.94, '997874');

-- ------------------------------------------------------------------
-- Ticket 20010014  (factura_014.txt)  ·  10 líneas  ·  33.59 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010014', '2025-09-24 11:21:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '024'), 27.76, 21, 5.83, 33.59 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010014');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010014');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Arroz Redondo 1kg'), 2, 1.15, 2.30),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Banana (kg)'), 2, 1.75, 3.50),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Pechuga de Pollo (kg)'), 1, 6.20, 6.20),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Sal Fina 1kg'), 2, 0.50, 1.00),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Pan Baguette 250g'), 2, 0.70, 1.40),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Azúcar 1kg'), 2, 1.10, 2.20),
    (@id_ticket, 7, (SELECT id_producto FROM producto WHERE nombre = 'Aceite de Oliva 1L'), 1, 6.50, 6.50),
    (@id_ticket, 8, (SELECT id_producto FROM producto WHERE nombre = 'Manzana Golden (kg)'), 1.250, 1.25, 1.56),
    (@id_ticket, 9, (SELECT id_producto FROM producto WHERE nombre = 'Pasta Spaghetti 500g'), 3, 0.85, 2.55),
    (@id_ticket, 10, (SELECT id_producto FROM producto WHERE nombre = 'Cebolla (kg)'), 0.500, 1.10, 0.55);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'EFECTIVO'), 33.59, NULL);

-- ------------------------------------------------------------------
-- Ticket 20010015  (factura_015.txt)  ·  10 líneas  ·  23.29 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010015', '2025-09-25 15:58:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '015'), 19.25, 21, 4.04, 23.29 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010015');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010015');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Pimiento Rojo (kg)'), 1, 2.40, 2.40),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Pan Baguette 250g'), 2, 0.70, 1.40),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Tomate Triturado 400g'), 3, 0.90, 2.70),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Galletas María 200g'), 3, 0.80, 2.40),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Mantequilla 250g'), 1, 1.60, 1.60),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Cebolla (kg)'), 2, 1.10, 2.20),
    (@id_ticket, 7, (SELECT id_producto FROM producto WHERE nombre = 'Huevos Camperos 12u'), 1, 3.10, 3.10),
    (@id_ticket, 8, (SELECT id_producto FROM producto WHERE nombre = 'Sal Fina 1kg'), 2, 0.50, 1.00),
    (@id_ticket, 9, (SELECT id_producto FROM producto WHERE nombre = 'Arroz Redondo 1kg'), 1, 1.15, 1.15),
    (@id_ticket, 10, (SELECT id_producto FROM producto WHERE nombre = 'Refresco Cola 2L'), 1, 1.30, 1.30);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'TARJETA'), 23.29, '134875');

-- ------------------------------------------------------------------
-- Ticket 20010016  (factura_016.txt)  ·  7 líneas  ·  28.13 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010016', '2025-09-26 10:34:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '033'), 23.25, 21, 4.88, 28.13 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010016');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010016');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Pechuga de Pollo (kg)'), 1, 6.20, 6.20),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Queso Manchego 250g'), 1, 4.20, 4.20),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Mantequilla 250g'), 2, 1.60, 3.20),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Galletas María 200g'), 3, 0.80, 2.40),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Pimiento Rojo (kg)'), 1, 2.40, 2.40),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Pan Baguette 250g'), 2, 0.70, 1.40),
    (@id_ticket, 7, (SELECT id_producto FROM producto WHERE nombre = 'Arroz Redondo 1kg'), 3, 1.15, 3.45);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'TARJETA'), 28.13, '819358');

-- ------------------------------------------------------------------
-- Ticket 20010017  (factura_017.txt)  ·  7 líneas  ·  28.71 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010017', '2025-09-27 18:14:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '011'), 23.73, 21, 4.98, 28.71 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010017');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010017');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Arroz Redondo 1kg'), 2, 1.15, 2.30),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Banana (kg)'), 0.500, 1.76, 0.88),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Cebolla (kg)'), 2.500, 1.10, 2.75),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Pimiento Rojo (kg)'), 1, 2.40, 2.40),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Huevos Camperos 12u'), 1, 3.10, 3.10),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Tomate Triturado 400g'), 1, 0.90, 0.90),
    (@id_ticket, 7, (SELECT id_producto FROM producto WHERE nombre = 'Café Molido 250g'), 3, 3.80, 11.40);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'TARJETA'), 28.71, '199052');

-- ------------------------------------------------------------------
-- Ticket 20010018  (factura_018.txt)  ·  7 líneas  ·  57.60 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010018', '2025-09-28 14:51:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '028'), 47.60, 21, 10.00, 57.60 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010018');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010018');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Arroz Redondo 1kg'), 2, 1.15, 2.30),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Aceite de Oliva 1L'), 3, 6.50, 19.50),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Yogur Natural 125g'), 2, 0.45, 0.90),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Galletas María 200g'), 3, 0.80, 2.40),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Café Molido 250g'), 1, 3.80, 3.80),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Pechuga de Pollo (kg)'), 2.500, 6.20, 15.50),
    (@id_ticket, 7, (SELECT id_producto FROM producto WHERE nombre = 'Mantequilla 250g'), 2, 1.60, 3.20);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'TARJETA'), 57.60, '643300');

-- ------------------------------------------------------------------
-- Ticket 20010019  (factura_019.txt)  ·  10 líneas  ·  44.19 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010019', '2025-09-29 10:47:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '019'), 36.52, 21, 7.67, 44.19 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010019');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010019');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Café Molido 250g'), 2, 3.80, 7.60),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Yogur Natural 125g'), 2, 0.45, 0.90),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Azúcar 1kg'), 2, 1.10, 2.20),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Galletas María 200g'), 3, 0.80, 2.40),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Manzana Golden (kg)'), 0.500, 1.24, 0.62),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Arroz Redondo 1kg'), 1, 1.15, 1.15),
    (@id_ticket, 7, (SELECT id_producto FROM producto WHERE nombre = 'Cebolla (kg)'), 1, 1.10, 1.10),
    (@id_ticket, 8, (SELECT id_producto FROM producto WHERE nombre = 'Leche Entera 1L'), 3, 0.95, 2.85),
    (@id_ticket, 9, (SELECT id_producto FROM producto WHERE nombre = 'Huevos Camperos 12u'), 3, 3.10, 9.30),
    (@id_ticket, 10, (SELECT id_producto FROM producto WHERE nombre = 'Queso Manchego 250g'), 2, 4.20, 8.40);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'EFECTIVO'), 44.19, NULL);

-- ------------------------------------------------------------------
-- Ticket 20010020  (factura_020.txt)  ·  6 líneas  ·  45.98 €
-- ------------------------------------------------------------------
INSERT INTO ticket (numero, fecha_hora, id_sucursal, id_empleado, subtotal, iva_porcentaje, iva_importe, total)
SELECT '20010020', '2025-09-30 12:55:00', (SELECT id_sucursal FROM sucursal WHERE direccion = 'Av. Principal #123' AND ciudad = 'Madrid'), (SELECT id_empleado FROM empleado WHERE codigo = '042'), 38.00, 21, 7.98, 45.98 FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM ticket WHERE numero = '20010020');
SET @id_ticket = (SELECT id_ticket FROM ticket WHERE numero = '20010020');
INSERT IGNORE INTO ticket_linea (id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) VALUES
    (@id_ticket, 1, (SELECT id_producto FROM producto WHERE nombre = 'Pechuga de Pollo (kg)'), 2.500, 6.20, 15.50),
    (@id_ticket, 2, (SELECT id_producto FROM producto WHERE nombre = 'Aceite de Oliva 1L'), 1, 6.50, 6.50),
    (@id_ticket, 3, (SELECT id_producto FROM producto WHERE nombre = 'Pan Baguette 250g'), 3, 0.70, 2.10),
    (@id_ticket, 4, (SELECT id_producto FROM producto WHERE nombre = 'Galletas María 200g'), 2, 0.80, 1.60),
    (@id_ticket, 5, (SELECT id_producto FROM producto WHERE nombre = 'Tomate Triturado 400g'), 1, 0.90, 0.90),
    (@id_ticket, 6, (SELECT id_producto FROM producto WHERE nombre = 'Café Molido 250g'), 3, 3.80, 11.40);
INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) VALUES (@id_ticket, (SELECT id_metodo_pago FROM metodo_pago WHERE nombre = 'EFECTIVO'), 45.98, NULL);

COMMIT;
