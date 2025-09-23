"""Add clolumn to the post table

Revision ID: 11ee0f56e2d0
Revises: b14ec5a8f77c
Create Date: 2025-09-23 14:07:32.231730

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '11ee0f56e2d0'
down_revision: Union[str, Sequence[str], None] = 'b14ec5a8f77c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts",sa.Column("content", sa.String(),nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts","content")
    