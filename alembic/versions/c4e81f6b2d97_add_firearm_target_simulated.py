"""add firearm_target.simulated

Revision ID: c4e81f6b2d97
Revises: 95b50dba8c5c
Create Date: 2026-12-16 12:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c4e81f6b2d97'
down_revision: Union[str, None] = '95b50dba8c5c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # true for targets shot without live ammunition (VR, simulator), false for live
    # ones; null means not set, which queries treat as simulated
    op.add_column('firearm_target', sa.Column('simulated', sa.Boolean(), nullable=True))


def downgrade() -> None:
    op.drop_column('firearm_target', 'simulated')
