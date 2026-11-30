"""Organization ORM model."""

import uuid

from sqlalchemy import String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.base import TimestampMixin


class Organization(TimestampMixin, Base):
    """Represents a hiring company or workspace tenant."""

    __tablename__ = "organizations"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(160), nullable=False)
    slug: Mapped[str] = mapped_column(String(120), unique=True, index=True, nullable=False)
    industry: Mapped[str | None] = mapped_column(String(120), nullable=True)
    size_tier: Mapped[str | None] = mapped_column(String(64), nullable=True)

    users = relationship("User", back_populates="organization")
    jobs = relationship("JobRequisition", back_populates="organization")
