"""Create a content column in posts

Revision ID: 7150671a9598
Revises: 9d8b017b93b3
Create Date: 2026-12-17 12:09:37.571200

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7150671a9598'
down_revision: Union[str, Sequence[str], None] = '9d8b017b93b3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts' , sa.Column('content' , sa.String(),nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts','content')
    pass
