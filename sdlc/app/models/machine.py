from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Boolean, String, Integer, ForeignKey
from app.db.base import Base
from datetime import datetime, timezone


class Machine(Base):
    __tablename__ = "machines"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(150), index=True)
    machines: Mapped[list["Machine"]] = relationship(back_populates='owner')
    owner_id = Mapped[int] = mapped_column(ForeignKey('users.id'), index=True)
    created_at: Mapped[datetime] = mapped_column(
        datetime(timezone=True), default=datetime(timezone.utc), nullable=False
    )
    owner: Mapped[list["User"]] = relationship(back_populates="machines")
