from sqlalchemy import Column, Integer, Numeric, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database.engine import Base


class DetalleAtencion(Base):
    __tablename__ = "detalles_atencion"

    id = Column(Integer, primary_key=True, index=True)
    atencion_id = Column(Integer, ForeignKey("atenciones.id", ondelete="CASCADE"), nullable=False, index=True)
    tipo_item = Column(String(20), nullable=False)  # servicio | medicamento
    descripcion = Column(String(200), nullable=False)
    cantidad = Column(Numeric(10, 2), nullable=False)
    precio_unitario = Column(Numeric(10, 2), nullable=False)
    subtotal = Column(Numeric(10, 2), nullable=False)

    atencion = relationship("Atencion", back_populates="detalles")
    producto_id = Column(Integer, ForeignKey("productos.id"), nullable=True)
