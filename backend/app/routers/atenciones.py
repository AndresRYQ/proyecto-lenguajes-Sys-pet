from datetime import date
from decimal import Decimal
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from io import BytesIO
from sqlalchemy import select
from app.models.inventario import InventarioSede, MovimientoInventario
from app.auth.dependencies import CurrentUser, require_roles
from app.database.session import get_db
from app.models.atencion import Atencion
from app.models.facturacion import DetalleAtencion
from app.models.cita import Cita
from app.models.factura import Factura
from app.schemas.facturacion import AtencionCreateFull, FacturaResponseFull

router=APIRouter(prefix="/atenciones",tags=["atenciones"])
@router.post("",response_model=FacturaResponseFull,status_code=201)
async def registrar(data:AtencionCreateFull,db=Depends(get_db),user:CurrentUser=Depends(require_roles("admin","veterinario"))):
    cita=await db.get(Cita,data.cita_id)
    if not cita: raise HTTPException(404,"Cita no encontrada")
    existing=(await db.execute(select(Atencion.id).where(Atencion.cita_id==data.cita_id))).scalar_one_or_none()
    if existing: raise HTTPException(409,"La cita ya tiene atención")
    at=Atencion(cita_id=cita.id,veterinario_id=cita.veterinario_id,fecha=date.today(),observaciones=data.observaciones,diagnostico=data.diagnostico)
    db.add(at); await db.flush(); subtotal=Decimal("0")
    for d in data.detalles:
        value=d.cantidad*d.precio_unitario; subtotal+=value
        if d.tipo_item == "medicamento":
            if not d.producto_id: raise HTTPException(422,"Un medicamento requiere producto_id")
            inv=(await db.execute(select(InventarioSede).where(InventarioSede.producto_id==d.producto_id, InventarioSede.sede_id==cita.sede_id).with_for_update())).scalar_one_or_none()
            if not inv or inv.stock_actual < d.cantidad: raise HTTPException(409,"Stock insuficiente para el medicamento")
            inv.stock_actual -= d.cantidad
            db.add(MovimientoInventario(producto_id=d.producto_id,sede_id=cita.sede_id,tipo_movimiento="SALIDA",cantidad=d.cantidad,motivo="Consumo en atención",usuario_id=user.id))
        db.add(DetalleAtencion(atencion_id=at.id,**d.model_dump(exclude={"cantidad","precio_unitario"}),cantidad=d.cantidad,precio_unitario=d.precio_unitario,subtotal=value))
    igv=(subtotal*Decimal("0.18")).quantize(Decimal("0.01")); total=subtotal+igv
    fac=Factura(fecha=date.today(),numero=f"F-{date.today():%Y%m%d}-{cita.id}",atencion_id=at.id,cita_id=cita.id,subtotal=subtotal,igv=igv,total=total,estado="emitida")
    db.add(fac); await db.commit(); await db.refresh(fac); return fac
@router.get("/facturas",response_model=list[FacturaResponseFull])
async def facturas(db=Depends(get_db),_:CurrentUser=Depends(require_roles("admin","recepcionista","veterinario"))): return list((await db.execute(select(Factura).order_by(Factura.fecha.desc()))).scalars().all())

@router.get("/facturas/{factura_id}/pdf")
async def factura_pdf(factura_id:int, db=Depends(get_db), _:CurrentUser=Depends(require_roles("admin","recepcionista","veterinario"))):
    fac=await db.get(Factura,factura_id)
    if not fac: raise HTTPException(404,"Factura no encontrada")
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas
    from reportlab.lib.units import mm
    stream=BytesIO(); pdf=canvas.Canvas(stream,pagesize=A4); _,height=A4
    pdf.setFont("Helvetica-Bold",16); pdf.drawString(25*mm,height-25*mm,"Huellitas Felices")
    pdf.setFont("Helvetica",10); pdf.drawString(25*mm,height-33*mm,"FACTURA ACADÉMICA - SIN VALIDEZ TRIBUTARIA")
    pdf.drawString(25*mm,height-48*mm,f"Número: {fac.numero or fac.id}"); pdf.drawString(25*mm,height-55*mm,f"Fecha: {fac.fecha}")
    y=height-75*mm; pdf.drawString(25*mm,y,"Detalle de atención"); y-=8*mm
    detalles=(await db.execute(select(DetalleAtencion).where(DetalleAtencion.atencion_id==fac.atencion_id))).scalars().all()
    for d in detalles: pdf.drawString(25*mm,y,f"{d.tipo_item}: {d.descripcion} x {d.cantidad} - S/ {d.subtotal}"); y-=6*mm
    y-=8*mm; pdf.drawString(120*mm,y,f"Subtotal: S/ {fac.subtotal}"); y-=6*mm; pdf.drawString(120*mm,y,f"IGV: S/ {fac.igv}"); y-=7*mm; pdf.setFont("Helvetica-Bold",11); pdf.drawString(120*mm,y,f"Total: S/ {fac.total}")
    pdf.save(); stream.seek(0)
    return StreamingResponse(stream,media_type="application/pdf",headers={"Content-Disposition":f"attachment; filename=factura-{fac.id}.pdf"})
@router.patch("/facturas/{factura_id}/anular",response_model=FacturaResponseFull)
async def anular(factura_id:int,db=Depends(get_db),_:CurrentUser=Depends(require_roles("admin"))):
    fac=await db.get(Factura,factura_id)
    if not fac: raise HTTPException(404,"Factura no encontrada")
    if fac.estado=="pagada": raise HTTPException(409,"No se puede anular una factura pagada")
    fac.estado="anulada"; fac.anulada=True; await db.commit(); await db.refresh(fac); return fac
