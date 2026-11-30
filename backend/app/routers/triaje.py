from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.auth.dependencies import CurrentUser, require_roles
from app.database.session import get_db
from app.models.triaje import EvaluacionTriaje
from app.schemas.triaje import TriajeCreate, TriajeConfirmar, TriajeResponse
from sqlalchemy import select

router=APIRouter(prefix="/triaje", tags=["triaje"])
def prioridad(data):
    if data.dificultad_respiratoria or data.sangrado or (data.temperatura is not None and data.temperatura > 40): return "alta"
    if data.temperatura is not None and data.temperatura >= 39: return "media"
    return "baja"
@router.post("",response_model=TriajeResponse,status_code=201)
async def evaluar(data:TriajeCreate,db:AsyncSession=Depends(get_db),user:CurrentUser=Depends(require_roles("admin","veterinario","recepcionista"))):
    item=EvaluacionTriaje(**data.model_dump(),usuario_id=user.id,prioridad_sugerida=prioridad(data)); db.add(item); await db.commit(); await db.refresh(item); return item
@router.patch("/{evaluation_id}/confirmar",response_model=TriajeResponse)
async def confirmar(evaluation_id:int,data:TriajeConfirmar,db=Depends(get_db),user:CurrentUser=Depends(require_roles("admin","veterinario"))):
    item=await db.get(EvaluacionTriaje,evaluation_id)
    if not item: from fastapi import HTTPException; raise HTTPException(404,"Evaluación no encontrada")
    if data.prioridad_final not in {"alta","media","baja"}: from fastapi import HTTPException; raise HTTPException(422,"Prioridad inválida")
    item.prioridad_final=data.prioridad_final; item.confirmado_por=user.id; await db.commit(); await db.refresh(item); return item
