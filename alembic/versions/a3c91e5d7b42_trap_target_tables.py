"""trap_target and double_trap_target: one row per target

Revision ID: a3c91e5d7b42
Revises: d7b25a90e3f1
Create Date: 2026-12-18 12:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a3c91e5d7b42'
down_revision: Union[str, None] = 'd7b25a90e3f1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('trap_target',
    sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
    sa.Column('trap_round_id', sa.Integer(), nullable=False),
    sa.Column('shot_order', sa.SmallInteger(), nullable=False),
    sa.Column('station', sa.SmallInteger(), nullable=True),
    sa.Column('broken', sa.Boolean(), nullable=False),
    sa.ForeignKeyConstraint(['trap_round_id'], ['trap_round.id'], onupdate='CASCADE', ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('trap_round_id', 'shot_order', name='uq_trap_target_round_order'),
    )
    op.create_index(op.f('ix_trap_target_trap_round_id'), 'trap_target', ['trap_round_id'], unique=False)

    op.create_table('double_trap_target',
    sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
    sa.Column('double_trap_round_id', sa.Integer(), nullable=False),
    sa.Column('pair_number', sa.SmallInteger(), nullable=False),
    sa.Column('shot_order', sa.SmallInteger(), nullable=False),
    sa.Column('station', sa.SmallInteger(), nullable=True),
    sa.Column('broken', sa.Boolean(), nullable=False),
    sa.ForeignKeyConstraint(['double_trap_round_id'], ['double_trap_round.id'], onupdate='CASCADE', ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('double_trap_round_id', 'pair_number', 'shot_order',
                        name='uq_double_trap_target_round_pair_order'),
    sa.CheckConstraint('shot_order in (1, 2)', name='ck_double_trap_target_shot_order'),
    )
    op.create_index(op.f('ix_double_trap_target_double_trap_round_id'), 'double_trap_target',
                    ['double_trap_round_id'], unique=False)


def downgrade() -> None:
    op.drop_index(op.f('ix_double_trap_target_double_trap_round_id'), table_name='double_trap_target')
    op.drop_table('double_trap_target')
    op.drop_index(op.f('ix_trap_target_trap_round_id'), table_name='trap_target')
    op.drop_table('trap_target')
