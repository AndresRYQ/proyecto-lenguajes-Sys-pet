"""inventory billing triage notifications audit

Revision ID: 9f2e4a7c1d10
Revises: 2c601af1d130
"""
from alembic import op
import sqlalchemy as sa

revision = "9f2e4a7c1d10"
down_revision = "2c601af1d130"
branch_labels = None
depends_on = None

def upgrade():
    op.add_column("atenciones", sa.Column("diagnostico", sa.Text(), nullable=True))
    op.add_column("atenciones", sa.Column("veterinario_id", sa.Integer(), nullable=True))
    op.add_column("atenciones", sa.Column("fecha_inicio", sa.DateTime(timezone=True), nullable=True))
    op.add_column("atenciones", sa.Column("fecha_fin", sa.DateTime(timezone=True), nullable=True))
    op.create_foreign_key("fk_atenciones_veterinario", "atenciones", "veterinarios", ["veterinario_id"], ["id"])
    op.add_column("facturas", sa.Column("numero", sa.String(30), nullable=True))
    op.add_column("facturas", sa.Column("subtotal", sa.Numeric(10,2), nullable=True))
    op.add_column("facturas", sa.Column("igv", sa.Numeric(10,2), nullable=True))
    op.add_column("facturas", sa.Column("atencion_id", sa.Integer(), nullable=True))
    op.add_column("facturas", sa.Column("estado", sa.String(20), server_default="emitida", nullable=False))
    op.create_unique_constraint("uq_facturas_numero", "facturas", ["numero"])
    op.create_foreign_key("fk_facturas_atencion", "facturas", "atenciones", ["atencion_id"], ["id"])
    op.create_table("productos", sa.Column("id",sa.Integer(),primary_key=True), sa.Column("codigo",sa.String(50),nullable=False), sa.Column("nombre",sa.String(150),nullable=False), sa.Column("descripcion",sa.String(500)), sa.Column("categoria",sa.String(80),nullable=False), sa.Column("unidad_medida",sa.String(30),nullable=False), sa.Column("precio_compra",sa.Numeric(10,2),nullable=False), sa.Column("precio_venta",sa.Numeric(10,2),nullable=False), sa.Column("stock_minimo",sa.Numeric(10,2),nullable=False), sa.Column("activo",sa.Boolean(),server_default=sa.true(),nullable=False), sa.Column("created_at",sa.DateTime(timezone=True),nullable=False))
    op.create_unique_constraint("uq_productos_codigo", "productos", ["codigo"])
    op.create_table("inventarios_sede", sa.Column("id",sa.Integer(),primary_key=True), sa.Column("producto_id",sa.Integer(),sa.ForeignKey("productos.id",ondelete="CASCADE"),nullable=False), sa.Column("sede_id",sa.Integer(),sa.ForeignKey("sedes.id"),nullable=False), sa.Column("stock_actual",sa.Numeric(10,2),nullable=False))
    op.create_unique_constraint("uq_inventario_producto_sede", "inventarios_sede", ["producto_id","sede_id"])
    op.create_table("movimientos_inventario", sa.Column("id",sa.Integer(),primary_key=True), sa.Column("producto_id",sa.Integer(),sa.ForeignKey("productos.id"),nullable=False), sa.Column("sede_id",sa.Integer(),sa.ForeignKey("sedes.id"),nullable=False), sa.Column("tipo_movimiento",sa.String(20),nullable=False), sa.Column("cantidad",sa.Numeric(10,2),nullable=False), sa.Column("motivo",sa.String(300)), sa.Column("usuario_id",sa.Integer(),sa.ForeignKey("usuarios.id"),nullable=False), sa.Column("fecha",sa.DateTime(timezone=True),nullable=False))
    op.create_table("lotes_productos", sa.Column("id",sa.Integer(),primary_key=True), sa.Column("producto_id",sa.Integer(),sa.ForeignKey("productos.id",ondelete="CASCADE"),nullable=False), sa.Column("numero_lote",sa.String(80),nullable=False), sa.Column("fecha_vencimiento",sa.Date(),nullable=False), sa.Column("cantidad",sa.Numeric(10,2),nullable=False))
    op.create_table("detalles_atencion", sa.Column("id",sa.Integer(),primary_key=True), sa.Column("atencion_id",sa.Integer(),sa.ForeignKey("atenciones.id",ondelete="CASCADE"),nullable=False), sa.Column("tipo_item",sa.String(20),nullable=False), sa.Column("descripcion",sa.String(200),nullable=False), sa.Column("cantidad",sa.Numeric(10,2),nullable=False), sa.Column("precio_unitario",sa.Numeric(10,2),nullable=False), sa.Column("subtotal",sa.Numeric(10,2),nullable=False), sa.Column("producto_id",sa.Integer(),sa.ForeignKey("productos.id")))
    op.create_table("evaluaciones_triaje", sa.Column("id",sa.Integer(),primary_key=True), sa.Column("mascota_id",sa.Integer(),sa.ForeignKey("mascotas.id"),nullable=False), sa.Column("usuario_id",sa.Integer(),sa.ForeignKey("usuarios.id"),nullable=False), sa.Column("sintomas",sa.Text()), sa.Column("frecuencia_cardiaca",sa.Integer()), sa.Column("temperatura",sa.Numeric(4,1)), sa.Column("frecuencia_respiratoria",sa.Integer()), sa.Column("nivel_conciencia",sa.String(30)), sa.Column("sangrado",sa.Boolean(),nullable=False), sa.Column("dificultad_respiratoria",sa.Boolean(),nullable=False), sa.Column("prioridad_sugerida",sa.String(10),nullable=False), sa.Column("prioridad_final",sa.String(10)), sa.Column("confirmado_por",sa.Integer(),sa.ForeignKey("usuarios.id")), sa.Column("fecha",sa.DateTime(timezone=True),nullable=False))
    op.create_table("notificaciones", sa.Column("id",sa.Integer(),primary_key=True), sa.Column("usuario_id",sa.Integer(),sa.ForeignKey("usuarios.id")), sa.Column("cliente_id",sa.Integer(),sa.ForeignKey("clientes.id")), sa.Column("destinatario",sa.String(200)), sa.Column("canal",sa.String(20),nullable=False), sa.Column("asunto",sa.String(200),nullable=False), sa.Column("mensaje",sa.Text(),nullable=False), sa.Column("estado",sa.String(20),nullable=False), sa.Column("fecha_envio",sa.DateTime(timezone=True)), sa.Column("error",sa.Text()), sa.Column("created_at",sa.DateTime(timezone=True),nullable=False))
    op.create_table("auditorias", sa.Column("id",sa.Integer(),primary_key=True), sa.Column("usuario_id",sa.Integer(),sa.ForeignKey("usuarios.id"),nullable=False), sa.Column("accion",sa.String(30),nullable=False), sa.Column("modulo",sa.String(80),nullable=False), sa.Column("entidad",sa.String(80)), sa.Column("entidad_id",sa.Integer()), sa.Column("descripcion",sa.Text()), sa.Column("valores_anteriores",sa.Text()), sa.Column("valores_nuevos",sa.Text()), sa.Column("fecha",sa.DateTime(timezone=True),nullable=False))

def downgrade():
    for table in ("auditorias","notificaciones","evaluaciones_triaje","detalles_atencion","lotes_productos","movimientos_inventario","inventarios_sede","productos"):
        op.drop_table(table)
    op.drop_constraint("fk_facturas_atencion", "facturas", type_="foreignkey")
    op.drop_constraint("uq_facturas_numero", "facturas", type_="unique")
    for c in ("estado","atencion_id","igv","subtotal","numero"): op.drop_column("facturas",c)
    op.drop_constraint("fk_atenciones_veterinario", "atenciones", type_="foreignkey")
    for c in ("fecha_fin","fecha_inicio","veterinario_id","diagnostico"): op.drop_column("atenciones",c)
