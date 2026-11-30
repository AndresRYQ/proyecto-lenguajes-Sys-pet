from datetime import datetime
from sqlalchemy import Column, Integer, Numeric, String, Boolean, Date, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database.engine import Base


class Producto(Base):
    __tablename__ = "productos"
    id = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(50), nullable=False, unique=True, index=True)
    nombre = Column(String(150), nullable=False, index=True)
    descripcion = Column(String(500), nullable=True)
    categoria = Column(String(80), nullable=False)
    unidad_medida = Column(String(30), nullable=False, default="unidad")
    precio_compra = Column(Numeric(10, 2), nullable=False, default=0)
    precio_venta = Column(Numeric(10, 2), nullable=False, default=0)
    stock_minimo = Column(Numeric(10, 2), nullable=False, default=0)
    activo = Column(Boolean, nullable=False, default=True, server_default="true")
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    inventarios = relationship("InventarioSede", back_populates="producto", cascade="all, delete-orphan")
    lotes = relationship("LoteProducto", back_populates="producto", cascade="all, delete-orphan")


class InventarioSede(Base):
    __tablename__ = "inventarios_sede"
    __table_args__ = (UniqueConstraint("producto_id", "sede_id", name="uq_inventario_producto_sede"),)
    id = Column(Integer, primary_key=True, index=True)
    producto_id = Column(Integer, ForeignKey("productos.id", ondelete="CASCADE"), nullable=False)
    sede_id = Column(Integer, ForeignKey("sedes.id"), nullable=False)
    stock_actual = Column(Numeric(10, 2), nullable=False, default=0)
    producto = relationship("Producto", back_populates="inventarios")


class MovimientoInventario(Base):
    __tablename__ = "movimientos_inventario"
    id = Column(Integer, primary_key=True, index=True)
    producto_id = Column(Integer, ForeignKey("productos.id"), nullable=False)
    sede_id = Column(Integer, ForeignKey("sedes.id"), nullable=False)
    tipo_movimiento = Column(String(20), nullable=False)
    cantidad = Column(Numeric(10, 2), nullable=False)
    motivo = Column(String(300), nullable=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    fecha = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)


class LoteProducto(Base):
    __tablename__ = "lotes_productos"
    id = Column(Integer, primary_key=True, index=True)
    producto_id = Column(Integer, ForeignKey("productos.id", ondelete="CASCADE"), nullable=False)
    numero_lote = Column(String(80), nullable=False)
    fecha_vencimiento = Column(Date, nullable=False, index=True)
    cantidad = Column(Numeric(10, 2), nullable=False, default=0)
    producto = relationship("Producto", back_populates="lotes")
