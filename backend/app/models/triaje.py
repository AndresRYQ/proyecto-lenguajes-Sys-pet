from datetime import datetime
from sqlalchemy import Column, Integer, Boolean, Numeric, Text, String, DateTime, ForeignKey
from app.database.engine import Base


class EvaluacionTriaje(Base):
    __tablename__ = "evaluaciones_triaje"
    id = Column(Integer, primary_key=True, index=True)
    mascota_id = Column(Integer, ForeignKey("mascotas.id"), nullable=False, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    sintomas = Column(Text, nullable=True)
    frecuencia_cardiaca = Column(Integer, nullable=True)
    temperatura = Column(Numeric(4, 1), nullable=True)
    frecuencia_respiratoria = Column(Integer, nullable=True)
    nivel_conciencia = Column(String(30), nullable=True)
    sangrado = Column(Boolean, nullable=False, default=False)
    dificultad_respiratoria = Column(Boolean, nullable=False, default=False)
    prioridad_sugerida = Column(String(10), nullable=False)
    prioridad_final = Column(String(10), nullable=True)
    confirmado_por = Column(Integer, ForeignKey("usuarios.id"), nullable=True)
    fecha = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
