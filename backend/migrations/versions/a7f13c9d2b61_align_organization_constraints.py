"""align organization column constraints with the model

Revision ID: a7f13c9d2b61
Revises: 91bc5e6038cf
Create Date: 2026-12-30

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "a7f13c9d2b61"
down_revision: Union[str, Sequence[str], None] = "91bc5e6038cf"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Backfill legacy rows before enforcing NOT NULL constraints.
    op.execute("UPDATE organizations SET status = 'active' WHERE status IS NULL")
    op.execute("UPDATE organizations SET created_at = CURRENT_TIMESTAMP WHERE created_at IS NULL")
    op.execute("UPDATE organizations SET updated_at = CURRENT_TIMESTAMP WHERE updated_at IS NULL")

    op.alter_column(
        "organizations",
        "status",
        existing_type=sa.String(),
        type_=sa.String(length=20),
        nullable=False,
        server_default="active",
    )
    op.alter_column(
        "organizations",
        "name",
        existing_type=sa.String(),
        type_=sa.String(length=100),
        nullable=False,
    )
    op.alter_column(
        "organizations",
        "created_at",
        existing_type=sa.DateTime(timezone=True),
        nullable=False,
    )
    op.alter_column(
        "organizations",
        "updated_at",
        existing_type=sa.DateTime(timezone=True),
        nullable=False,
    )


def downgrade() -> None:
    op.alter_column(
        "organizations",
        "updated_at",
        existing_type=sa.DateTime(timezone=True),
        nullable=True,
    )
    op.alter_column(
        "organizations",
        "created_at",
        existing_type=sa.DateTime(timezone=True),
        nullable=True,
    )
    op.alter_column(
        "organizations",
        "name",
        existing_type=sa.String(length=100),
        type_=sa.String(),
        nullable=False,
    )
    op.alter_column(
        "organizations",
        "status",
        existing_type=sa.String(length=20),
        type_=sa.String(),
        nullable=True,
        server_default=None,
    )
