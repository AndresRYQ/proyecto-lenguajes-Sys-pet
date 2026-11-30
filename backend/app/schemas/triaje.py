from decimal import Decimal
from pydantic import BaseModel, Field

class TriajeCreate(BaseModel):
    mascota_id: int
    sintomas: str | None = None
    frecuencia_cardiaca: int | None = Field(default=None, ge=0)
    temperatura: Decimal | None = Field(default=None, ge=0, le=50)
    frecuencia_respiratoria: int | None = Field(default=None, ge=0)
    nivel_conciencia: str | None = None
    sangrado: bool = False
    dificultad_respiratoria: bool = False

class TriajeConfirmar(BaseModel):
    prioridad_final: str

class TriajeResponse(TriajeCreate):
    id: int
    prioridad_sugerida: str
    prioridad_final: str | None
    model_config = {"from_attributes": True}
