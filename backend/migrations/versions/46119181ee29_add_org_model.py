"""add organization status with a safe default

Revision ID: 46119181ee29
Revises: 0e8a4b57c4aa
Create Date: 2026-12-30 19:59:52.053679

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "46119181ee29"
down_revision: Union[str, Sequence[str], None] = "0e8a4b57c4aa"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "organizations",
        sa.Column(
            "status",
            sa.String(length=20),
            nullable=False,
            server_default="active",
        ),
    )


def downgrade() -> None:
    op.drop_column("organizations", "status")
