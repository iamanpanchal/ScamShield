"""Add application uniqueness, query indexes, and token versioning.

Revision ID: 2d9c33a7b041
Revises: f07c178066ba
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "2d9c33a7b041"
down_revision: Union[str, Sequence[str], None] = "f07c178066ba"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "users",
        sa.Column("token_version", sa.Integer(), server_default="0", nullable=False),
    )
    op.alter_column("users", "token_version", server_default=None)
    op.create_unique_constraint(
        "uq_application_job_candidate",
        "candidate_applications",
        ["job_id", "candidate_id"],
    )
    op.create_index(
        "ix_candidate_applications_candidate_id",
        "candidate_applications",
        ["candidate_id"],
    )
    op.create_index("ix_job_requisitions_status", "job_requisitions", ["status"])


def downgrade() -> None:
    op.drop_index("ix_job_requisitions_status", table_name="job_requisitions")
    op.drop_index(
        "ix_candidate_applications_candidate_id",
        table_name="candidate_applications",
    )
    op.drop_constraint(
        "uq_application_job_candidate",
        "candidate_applications",
        type_="unique",
    )
    op.drop_column("users", "token_version")
