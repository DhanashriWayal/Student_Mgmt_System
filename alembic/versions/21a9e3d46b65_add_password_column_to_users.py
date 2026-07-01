"""add password column to users"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision = '21a9e3d46b65'
down_revision = 'c5234bcc2367'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        'users',
        sa.Column(
            'password',
            sa.String(length=255),
            nullable=True
        )
    )


def downgrade() -> None:
    op.drop_column(
        'users',
        'password'
    )