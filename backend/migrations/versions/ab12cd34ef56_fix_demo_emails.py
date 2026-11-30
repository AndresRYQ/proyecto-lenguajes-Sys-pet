"""replace reserved demo email domain

Revision ID: ab12cd34ef56
Revises: 9f2e4a7c1d10
"""

from alembic import op


revision = "ab12cd34ef56"
down_revision = "9f2e4a7c1d10"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute(
        "UPDATE usuarios SET email = REPLACE(email, '@example.invalid', '@example.com') "
        "WHERE email LIKE '%@example.invalid'"
    )
    op.execute(
        "UPDATE clientes SET email = REPLACE(email, '@example.invalid', '@example.com') "
        "WHERE email LIKE '%@example.invalid'"
    )


def downgrade() -> None:
    op.execute(
        "UPDATE usuarios SET email = REPLACE(email, '@example.com', '@example.invalid') "
        "WHERE email LIKE 'demo.%@example.com'"
    )
    op.execute(
        "UPDATE clientes SET email = REPLACE(email, '@example.com', '@example.invalid') "
        "WHERE email LIKE 'cliente.%@example.com'"
    )
