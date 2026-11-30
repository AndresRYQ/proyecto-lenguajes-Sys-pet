"""Carga datos demo únicamente para los módulos nuevos.

No borra registros y omite cada módulo que ya tenga datos.
Ejecutar con ALLOW_DEMO_SEED=true y DEMO_SEED_PASSWORD no es necesario.
"""

import asyncio
import os
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal

from sqlalchemy import func, select

from app.database.session import AsyncSessionLocal
from app.models import (
    Atencion, Auditoria, Cita, DetalleAtencion, EvaluacionTriaje, Factura,
    InventarioSede, LoteProducto, MovimientoInventario, Notificacion,
    Producto, Sede, Usuario,
)
from app.models.mascota import Mascota


async def count(db, model):
    return (await db.execute(select(func.count(model.id)))).scalar_one()


async def main():
    if os.getenv("ALLOW_DEMO_SEED", "").lower() not in {"1", "true", "yes"}:
        raise RuntimeError("Define ALLOW_DEMO_SEED=true para confirmar la carga demo")

    async with AsyncSessionLocal() as db:
        users = list((await db.execute(select(Usuario).order_by(Usuario.id))).scalars())
        sedes = list((await db.execute(select(Sede).order_by(Sede.id))).scalars())
        mascotas = list((await db.execute(select(Mascota).order_by(Mascota.id).limit(20))).scalars())
        citas = list((await db.execute(select(Cita).order_by(Cita.id).limit(20))).scalars())
        if not users or not sedes or not mascotas or not citas:
            raise RuntimeError("Se necesitan usuarios, sedes, mascotas y citas existentes")
        admin = users[0]

        productos = list((await db.execute(select(Producto).order_by(Producto.id))).scalars())
        if not productos:
            productos = [Producto(codigo=f"DEMO-{i:03d}", nombre=n, descripcion="Producto demo académico", categoria=c, unidad_medida="unidad", precio_compra=Decimal("10.00"), precio_venta=Decimal("18.00"), stock_minimo=Decimal("5")) for i, (n, c) in enumerate([
                ("Antibiótico veterinario", "Medicamentos"), ("Antiinflamatorio", "Medicamentos"), ("Jeringa 5 ml", "Insumos"), ("Gasas estériles", "Insumos"), ("Shampoo medicado", "Higiene"), ("Vitaminas", "Suplementos")], 1)]
            db.add_all(productos)
            await db.flush()

        if not await count(db, InventarioSede):
            db.add_all([
                InventarioSede(producto_id=p.id, sede_id=s.id, stock_actual=Decimal(str(3 + (p.id + s.id) % 12)))
                for p in productos[:4] for s in sedes[:2]
            ])
        if not await count(db, LoteProducto):
            db.add_all([LoteProducto(producto_id=p.id, numero_lote=f"LOTE-DEMO-{p.id:03d}", fecha_vencimiento=date.today() + timedelta(days=180 + p.id * 10), cantidad=Decimal("20")) for p in productos[:4]])
        await db.flush()

        if not await count(db, Atencion):
            atenciones = [Atencion(fecha=date.today(), observaciones="Atención demo para sustentación", diagnostico="Evaluación general", veterinario_id=None, fecha_inicio=datetime.now(timezone.utc), cita_id=c.id) for c in citas[:5]]
            db.add_all(atenciones)
            await db.flush()
        atenciones = list((await db.execute(select(Atencion).order_by(Atencion.id))).scalars())

        if not await count(db, DetalleAtencion):
            db.add_all([DetalleAtencion(atencion_id=a.id, tipo_item="servicio", descripcion="Consulta veterinaria demo", cantidad=Decimal("1"), precio_unitario=Decimal("50.00"), subtotal=Decimal("50.00")) for a in atenciones[:5]])
        if not await count(db, Factura):
            db.add_all([Factura(fecha=date.today(), numero=f"F001-DEMO-{i:03d}", subtotal=Decimal("50.00"), igv=Decimal("9.00"), total=Decimal("59.00"), cita_id=a.cita_id, atencion_id=a.id, estado="emitida") for i, a in enumerate(atenciones[:5], 1)])
        if not await count(db, MovimientoInventario):
            db.add_all([MovimientoInventario(producto_id=p.id, sede_id=sedes[0].id, tipo_movimiento="entrada", cantidad=Decimal("10"), motivo="Carga demo académica", usuario_id=admin.id) for p in productos[:4]])
        if not await count(db, EvaluacionTriaje):
            db.add_all([EvaluacionTriaje(mascota_id=m.id, usuario_id=admin.id, sintomas="Síntomas demo", frecuencia_cardiaca=90, temperatura=Decimal("38.5"), frecuencia_respiratoria=20, nivel_conciencia="alerta", sangrado=False, dificultad_respiratoria=False, prioridad_sugerida="media", prioridad_final="media") for m in mascotas[:5]])
        if not await count(db, Notificacion):
            db.add_all([Notificacion(usuario_id=admin.id, destinatario=admin.email, canal="SISTEMA", asunto="Recordatorio demo", mensaje="Recordatorio: cita programada para mañana.", estado="SIMULADO", fecha_envio=datetime.now(timezone.utc)) for _ in range(5)])
        if not await count(db, Auditoria):
            acciones = [("LOGIN", "auth"), ("CREAR_CITA", "citas"), ("REGISTRAR_ATENCION", "atenciones"), ("CREAR_FACTURA", "facturacion"), ("CREAR_MOVIMIENTO", "inventario"), ("CREAR_TRIAJE", "triaje")]
            db.add_all([Auditoria(usuario_id=admin.id, accion=a, modulo=m, descripcion="Registro demo para sustentación") for a, m in acciones])

        await db.commit()
        print("Módulos demo poblados sin borrar datos existentes.")


if __name__ == "__main__":
    asyncio.run(main())
