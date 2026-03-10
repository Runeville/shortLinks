from datetime import datetime

from sqlalchemy import DateTime, func
from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped


class Model(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )


class URLModel(Model):
    __tablename__ = "urls"

    short_id: Mapped[str] = mapped_column(unique=True, index=True)
    original_url: Mapped[str] = mapped_column()
    clicks: Mapped[int] = mapped_column(default=0)
