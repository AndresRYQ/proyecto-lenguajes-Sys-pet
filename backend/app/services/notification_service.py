from datetime import datetime
from app.models.notificacion import Notificacion

async def create_system_notification(db, asunto, mensaje, usuario_id=None, cliente_id=None, destinatario=None, canal="SISTEMA"):
    item=Notificacion(usuario_id=usuario_id,cliente_id=cliente_id,destinatario=destinatario,canal=canal,asunto=asunto,mensaje=mensaje,estado="SIMULADO",fecha_envio=datetime.utcnow())
    db.add(item); await db.flush(); return item
