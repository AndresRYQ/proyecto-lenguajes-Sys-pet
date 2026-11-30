from sqlalchemy import Column, Integer, Date, DateTime, Text, ForeignKey, String
from sqlalchemy.orm import relationship
from app.database.engine import Base


class Atencion(Base):
    __tablename__ = "atenciones"

    id = Column(Integer, primary_key=True, index=True)
    fecha = Column(Date, nullable=False)
    observaciones = Column(Text, nullable=True)
    diagnostico = Column(Text, nullable=True)
    veterinario_id = Column(Integer, ForeignKey("veterinarios.id"), nullable=True)
    fecha_inicio = Column(DateTime(timezone=True), nullable=True)
    fecha_fin = Column(DateTime(timezone=True), nullable=True)
    cita_id = Column(Integer, ForeignKey("citas.id"), nullable=False, unique=True)

    cita = relationship("Cita", back_populates="atencion")
    veterinario = relationship("Veterinario")
    detalles = relationship("DetalleAtencion", back_populates="atencion", cascade="all, delete-orphan")
    factura = relationship("Factura", back_populates="atencion", uselist=False)
