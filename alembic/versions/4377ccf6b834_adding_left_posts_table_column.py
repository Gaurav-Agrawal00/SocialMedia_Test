"""adding left posts table column

Revision ID: 4377ccf6b834
Revises: c72bb54693bf
Create Date: 2026-12-17 13:44:34.200368

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4377ccf6b834'
down_revision: Union[str, Sequence[str], None] = 'c72bb54693bf'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts' , sa.Column("published" , sa.Boolean , nullable=False , server_default="TRUE"))
    op.add_column('posts',sa.Column("created_at" , sa.TIMESTAMP(timezone=True),nullable=False,server_default=sa.text('NOW()')))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts' , 'created_at')
    op.drop_column('posts',"published")
    pass
