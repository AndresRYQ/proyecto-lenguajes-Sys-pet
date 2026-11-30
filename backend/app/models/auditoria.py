from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from app.database.engine import Base


class Auditoria(Base):
    __tablename__ = "auditorias"
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    accion = Column(String(30), nullable=False)
    modulo = Column(String(80), nullable=False, default="sistema")
    entidad = Column(String(80), nullable=True)
    entidad_id = Column(Integer, nullable=True)
    descripcion = Column(Text, nullable=True)
    valores_anteriores = Column(Text, nullable=True)
    valores_nuevos = Column(Text, nullable=True)
    fecha = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
