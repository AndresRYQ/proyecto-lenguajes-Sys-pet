# Normalización del sistema

## Primera forma normal (1FN)

Cada tabla contiene una clave primaria y sus atributos son atómicos. Por ejemplo, `Cliente` guarda un correo y un teléfono por columna; una mascota no contiene una lista de citas embebida.

## Segunda forma normal (2FN)

Las tablas usan claves primarias simples. Los atributos de `Mascota` dependen de `mascota.id`, los de `Cita` dependen de `cita.id` y los de `DetalleAtencion` dependen de `detalle.id`; no existen atributos dependientes de una parte de una clave compuesta.

## Tercera forma normal (3FN)

Se eliminan dependencias transitivas separando `Cliente`, `Mascota`, `Veterinario`, `Sede`, `Cita`, `Factura` y `Producto`. Por ejemplo, el nombre del cliente no se repite en `Mascota`: se obtiene mediante `cliente_id`. El stock se separa por producto y sede en `InventarioSede`.
