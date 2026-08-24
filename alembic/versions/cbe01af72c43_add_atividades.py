"""Add atividades

Revision ID: cbe01af72c43
Revises: 1a2b3c4d5e6f
Create Date: 2026-08-24 16:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'cbe01af72c43'
down_revision: Union[str, Sequence[str], None] = '1a2b3c4d5e6f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('atividades',
    sa.Column('id', sa.String(), nullable=False),
    sa.Column('tipo', sa.Enum('VENDEDOR_CRIADO', 'COMUNIDADE_CRIADA', 'PRODUTO_CRIADO', name='tipoatividade'), nullable=False),
    sa.Column('mensagem', sa.String(), nullable=False),
    sa.Column('criado_em', sa.DateTime(timezone=True), nullable=False),
    sa.PrimaryKeyConstraint('id')
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('atividades')
    sa.Enum(name='tipoatividade').drop(op.get_bind(), checkfirst=True)
