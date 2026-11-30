from datetime import date
from decimal import Decimal
from pydantic import BaseModel, Field

class ProductoCreate(BaseModel):
    codigo: str = Field(min_length=1, max_length=50)
    nombre: str = Field(min_length=1, max_length=150)
    descripcion: str | None = None
    categoria: str = Field(min_length=1, max_length=80)
    unidad_medida: str = "unidad"
    precio_compra: Decimal = Field(ge=0)
    precio_venta: Decimal = Field(ge=0)
    stock_minimo: Decimal = Field(ge=0, default=0)

class ProductoUpdate(ProductoCreate):
    pass

class ProductoResponse(ProductoCreate):
    id: int
    activo: bool
    model_config = {"from_attributes": True}

class MovimientoCreate(BaseModel):
    producto_id: int = Field(gt=0)
    sede_id: int = Field(gt=0)
    tipo_movimiento: str
    cantidad: Decimal = Field(gt=0)
    motivo: str | None = None
    sede_destino_id: int | None = Field(default=None, gt=0)

class LoteCreate(BaseModel):
    producto_id: int
    numero_lote: str
    fecha_vencimiento: date
    cantidad: Decimal = Field(ge=0)

class InventarioResponse(BaseModel):
    id: int
    producto_id: int
    sede_id: int
    stock_actual: Decimal
    model_config = {"from_attributes": True}
