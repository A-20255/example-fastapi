"""add content column

Revision ID: 3aa3475290c2
Revises: d83d8ebc795c
Create Date: 2026-11-29 23:48:50.170045

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '3aa3475290c2'
down_revision: Union[str, Sequence[str], None] = 'd83d8ebc795c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade(): 
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade():
    op.drop_column('posts', 'content')
    pass
