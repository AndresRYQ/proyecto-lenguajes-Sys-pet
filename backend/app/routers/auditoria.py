from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from app.auth.dependencies import CurrentUser, require_roles
from app.database.session import get_db
from app.models.auditoria import Auditoria

router=APIRouter(prefix="/auditoria", tags=["auditoria"])
@router.get("")
async def listar(usuario_id:int|None=Query(None), accion:str|None=None, modulo:str|None=None, db=Depends(get_db), _:CurrentUser=Depends(require_roles("admin"))):
    q=select(Auditoria).order_by(Auditoria.fecha.desc())
    if usuario_id is not None: q=q.where(Auditoria.usuario_id==usuario_id)
    if accion: q=q.where(Auditoria.accion==accion)
    if modulo: q=q.where(Auditoria.modulo==modulo)
    return list((await db.execute(q.limit(500))).scalars().all())
