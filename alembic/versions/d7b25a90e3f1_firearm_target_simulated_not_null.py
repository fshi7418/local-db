"""make firearm_target.simulated not nullable

Revision ID: d7b25a90e3f1
Revises: c4e81f6b2d97
Create Date: 2026-12-16 13:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd7b25a90e3f1'
down_revision: Union[str, None] = 'c4e81f6b2d97'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # no default on purpose: every new target has to say whether it is simulated.
    # this fails, changing nothing, if any target is still null
    op.alter_column('firearm_target', 'simulated', existing_type=sa.Boolean(), nullable=False)


def downgrade() -> None:
    op.alter_column('firearm_target', 'simulated', existing_type=sa.Boolean(), nullable=True)
