# Casos de prueba académicos

| ID | Caso | Resultado esperado |
|---|---|---|
| 01 | Login válido | Token JWT |
| 02 | Login inválido | HTTP 401 |
| 03 | Cliente duplicado | Rechazo controlado |
| 04 | Mascota asociada | Registro creado |
| 05 | Cita válida | Estado pendiente |
| 06 | Cita fuera de horario | HTTP 400 |
| 07 | Solapamiento | HTTP 400 |
| 08 | Veterinario de otra sede | Rechazo |
| 09 | Cambio de estado | Estado actualizado |
| 10 | Cola de emergencias | Orden por prioridad |
| 11 | Historial clínico | Consulta descendente |
| 12 | Rol sin permiso | HTTP 403 |
| 13 | Producto creado | Registro persistido |
| 14 | Entrada inventario | Stock incrementa |
| 15 | Salida con stock | Stock decrementa |
| 16 | Salida sin stock | HTTP 409 |
| 17 | Triaje respiratorio | Prioridad alta |
| 18 | Triaje temperatura 39.5 | Prioridad media |
| 19 | Factura sin atención | Rechazo |
| 20 | PDF de factura | Descarga académica |
| 21 | Anulación emitida | Estado anulada |
| 22 | Anulación pagada | Rechazo |
| 23 | Medicamento en atención | Descuento de stock |
| 24 | Notificación simulada | Estado SIMULADO |
| 25 | Auditoría | Registro de acción |
