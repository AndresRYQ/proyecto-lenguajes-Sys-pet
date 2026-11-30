from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, Field

class DetalleCreate(BaseModel):
    tipo_item: str
    descripcion: str
    cantidad: Decimal = Field(gt=0)
    precio_unitario: Decimal = Field(ge=0)
    producto_id: int | None = None

class AtencionCreateFull(BaseModel):
    cita_id: int
    observaciones: str | None = None
    diagnostico: str | None = None
    detalles: list[DetalleCreate] = []

class FacturaResponseFull(BaseModel):
    id: int
    numero: str | None
    atencion_id: int | None
    subtotal: Decimal
    igv: Decimal
    total: Decimal
    estado: str
    anulada: bool
    model_config = {"from_attributes": True}
