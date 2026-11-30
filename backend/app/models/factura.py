from sqlalchemy import Boolean, Column, Integer, Date, Numeric, ForeignKey, String, Enum
from sqlalchemy.orm import relationship
from app.database.engine import Base


class Factura(Base):
    __tablename__ = "facturas"

    id = Column(Integer, primary_key=True, index=True)
    fecha = Column(Date, nullable=False, index=True)
    numero = Column(String(30), nullable=True, unique=True, index=True)
    subtotal = Column(Numeric(10, 2), nullable=False, default=0)
    igv = Column(Numeric(10, 2), nullable=False, default=0)
    total = Column(Numeric(10, 2), nullable=False)
    cita_id = Column(Integer, ForeignKey("citas.id"), nullable=True, unique=True)
    atencion_id = Column(Integer, ForeignKey("atenciones.id"), nullable=True, unique=True)
    anulada = Column(Boolean, nullable=False, default=False, server_default="false")
    estado = Column(String(20), nullable=False, default="emitida", server_default="emitida")

    cita = relationship("Cita", back_populates="factura")
    atencion = relationship("Atencion", back_populates="factura")
