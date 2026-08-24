"""Criar tabela postagens

Revision ID: 4a2c8f5473ce
Revises: cbe01af72c43
Create Date: 2026-08-24 21:20:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4a2c8f5473ce'
down_revision: Union[str, Sequence[str], None] = 'cbe01af72c43'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('postagens',
    sa.Column('id', sa.String(), nullable=False),
    sa.Column('usuario_id', sa.String(), nullable=False),
    sa.Column('vendedor_id', sa.String(), nullable=True),
    sa.Column('legenda', sa.Text(), nullable=False),
    sa.Column('imagem_url', sa.String(), nullable=False),
    sa.Column('tipo_midia', sa.String(), nullable=True),
    sa.Column('criado_em', sa.DateTime(), nullable=True),
    sa.Column('ativo', sa.Boolean(), nullable=True),
    sa.ForeignKeyConstraint(['usuario_id'], ['usuarios.id'], ),
    sa.ForeignKeyConstraint(['vendedor_id'], ['vendedores.id'], ),
    sa.PrimaryKeyConstraint('id')
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('postagens')
