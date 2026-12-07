"""add missing phone number column

Revision ID: f7f384d9f7fb
Revises: fbafb5b9f71e
Create Date: 2026-10-27 09:14:43.809105

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f7f384d9f7fb'
down_revision: Union[str, Sequence[str], None] = 'fbafb5b9f71e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        'users',
        sa.Column('phone_number', sa.String(), nullable=True)
    )



def downgrade() -> None:
    op.drop_column('users', 'phone_number')