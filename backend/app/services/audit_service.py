import json
from app.models.auditoria import Auditoria

async def registrar(db, usuario_id, accion, modulo, descripcion, entidad=None, entidad_id=None):
    item = Auditoria(usuario_id=usuario_id, accion=accion, modulo=modulo, descripcion=descripcion, entidad=entidad, entidad_id=entidad_id)
    db.add(item)
    await db.flush()
    return item
