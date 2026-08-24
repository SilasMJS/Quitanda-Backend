"""Add vendedor_id em enderecos

Revision ID: 44d5b9fc973b
Revises: 4a2c8f5473ce
Create Date: 2026-08-25 13:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '44d5b9fc973b'
down_revision: Union[str, Sequence[str], None] = '4a2c8f5473ce'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    with op.batch_alter_table('enderecos', schema=None) as batch_op:
        batch_op.add_column(sa.Column('vendedor_id', sa.String(), nullable=True))
        batch_op.create_index(batch_op.f('ix_enderecos_vendedor_id'), ['vendedor_id'], unique=False)
        batch_op.create_foreign_key('fk_enderecos_vendedor_id_vendedores', 'vendedores', ['vendedor_id'], ['id'])


def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table('enderecos', schema=None) as batch_op:
        batch_op.drop_constraint('fk_enderecos_vendedor_id_vendedores', type_='foreignkey')
        batch_op.drop_index(batch_op.f('ix_enderecos_vendedor_id'))
        batch_op.drop_column('vendedor_id')
