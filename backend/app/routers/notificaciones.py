from fastapi import APIRouter, Depends
from sqlalchemy import select
from app.auth.dependencies import CurrentUser, require_roles
from app.database.session import get_db
from app.models.notificacion import Notificacion
router=APIRouter(prefix="/notificaciones",tags=["notificaciones"])
@router.get("")
async def listar(db=Depends(get_db),user:CurrentUser=Depends(require_roles("admin","recepcionista","veterinario"))):
    q=select(Notificacion).where((Notificacion.usuario_id==user.id)|(Notificacion.usuario_id.is_(None))).order_by(Notificacion.created_at.desc()).limit(100)
    return list((await db.execute(q)).scalars().all())

@router.post("/demo", status_code=201)
async def crear_demo(asunto: str, mensaje: str, destinatario: str, canal: str = "WHATSAPP", db=Depends(get_db), user:CurrentUser=Depends(require_roles("admin","recepcionista","veterinario"))):
    from app.services.notification_service import create_system_notification
    item=await create_system_notification(db, asunto, mensaje, usuario_id=user.id, destinatario=destinatario, canal=canal)
    await db.commit(); await db.refresh(item); return item
