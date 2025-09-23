"""add user table

Revision ID: 448ab027c75f
Revises: 11ee0f56e2d0
Create Date: 2025-09-23 14:23:40.642594

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '448ab027c75f'
down_revision: Union[str, Sequence[str], None] = '11ee0f56e2d0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table("users",
                    sa.Column("id", sa.Integer(), nullable= False),
                    sa.Column("email", sa.String(255), nullable=False),
                    sa.Column("password", sa.String(), nullable=False),
                    sa.Column("created_at",sa.TIMESTAMP(timezone=True), nullable= False, server_default= sa.text('now()')),
                    sa.PrimaryKeyConstraint("id"),
                    sa.UniqueConstraint("email")
                    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("users")
