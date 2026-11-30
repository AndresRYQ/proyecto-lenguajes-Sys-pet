"""Carga datos académicos demostrativos. Ejecutar solo en una base de pruebas."""
import asyncio
from datetime import date, timedelta, datetime
from decimal import Decimal
from sqlalchemy import select
from app.database.session import AsyncSessionLocal
from app.models.cliente import Cliente
from app.models.mascota import Mascota
from app.models.sede import Sede
from app.models.veterinario import Veterinario
from app.models.cita import Cita, EstadoCita, Prioridad
from app.models.inventario import Producto, InventarioSede, MovimientoInventario
from app.models.notificacion import Notificacion
from app.models.factura import Factura
from app.models.usuario import Usuario

async def main():
    async with AsyncSessionLocal() as db:
        sedes=list((await db.execute(select(Sede).limit(2))).scalars().all())
        if not sedes: print("Crea primero las sedes con seed.py"); return
        operator=(await db.execute(select(Usuario).limit(1))).scalar_one_or_none()
        if not operator: print("Crea primero un usuario con seed.py"); return
        clientes=[]
        for i in range(20):
            c=Cliente(nombre=f"Cliente Demo {i+1}",telefono=f"999000{i:03}",email=f"demo{i+1}@example.test",dni=f"{70000000+i}"); db.add(c); clientes.append(c)
        await db.flush()
        mascotas=[]
        for i in range(30):
            m=Mascota(nombre=f"Paciente {i+1}",especie="canino" if i%2 else "felino",raza="Mestizo",edad=(i%12)+1,cliente_id=clientes[i%20].id); db.add(m); mascotas.append(m)
        vets=[]
        for i in range(10):
            v=Veterinario(nombre=f"Veterinario Demo {i+1}",especialidad="Medicina general",sede_id=sedes[i%len(sedes)].id); db.add(v); vets.append(v)
        products=[]
        for i in range(10):
            p=Producto(codigo=f"DEMO-{i+1:03}",nombre=f"Medicamento Demo {i+1}",categoria="Medicamento",unidad_medida="unidad",precio_compra=Decimal("8"),precio_venta=Decimal("15"),stock_minimo=5,created_at=datetime.utcnow()); db.add(p); products.append(p)
        await db.flush()
        for i in range(100):
            sede=sedes[i%len(sedes)]; p=products[i%len(products)]; db.add(InventarioSede(producto_id=p.id,sede_id=sede.id,stock_actual=20)); db.add(MovimientoInventario(producto_id=p.id,sede_id=sede.id,tipo_movimiento="ENTRADA",cantidad=20,motivo="Carga demo",usuario_id=operator.id))
        await db.flush()
        citas=[]
        for i in range(100):
            c=Cita(fecha=date.today()+timedelta(days=i%10),hora=datetime.strptime(f"{8+i%10:02}:00","%H:%M").time(),estado=EstadoCita.finalizada if i<50 else EstadoCita.pendiente,prioridad=[Prioridad.baja,Prioridad.media,Prioridad.alta][i%3],mascota_id=mascotas[i%30].id,veterinario_id=vets[i%10].id,sede_id=sedes[i%len(sedes)].id,motivo="Consulta demo"); db.add(c); citas.append(c)
        await db.flush()
        for i in range(30): db.add(Factura(fecha=date.today(),numero=f"DEMO-{i+1:04}",cita_id=citas[i].id,subtotal=Decimal("100"),igv=Decimal("18"),total=Decimal("118"),estado="emitida"))
        for i in range(10): db.add(Notificacion(destinatario=f"cliente{i+1}@example.test",canal="WHATSAPP",asunto="Recordatorio demo",mensaje="Recordatorio: cita programada para mañana.",estado="SIMULADO",fecha_envio=datetime.utcnow(),created_at=datetime.utcnow()))
        await db.commit(); print("Datos demo cargados: 20 clientes, 30 mascotas, 10 veterinarios, 100 citas, 100 movimientos, 30 facturas y 10 notificaciones.")

if __name__ == "__main__": asyncio.run(main())
