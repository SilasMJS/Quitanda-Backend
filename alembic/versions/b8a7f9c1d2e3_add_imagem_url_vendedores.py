"""add imagem url vendedores

Revision ID: b8a7f9c1d2e3
Revises: 7d35fe78d80a
Create Date: 2026-08-23 20:50:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b8a7f9c1d2e3'
down_revision: Union[str, Sequence[str], None] = '7d35fe78d80a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('vendedores', sa.Column('imagem_url', sa.String(), nullable=True))


def downgrade() -> None:
    op.drop_column('vendedores', 'imagem_url')
