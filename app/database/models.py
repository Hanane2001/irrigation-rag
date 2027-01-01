from datetime import datetime
from sqlalchemy import Integer, String, Boolean, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.connection import Base

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True,)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False,)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False,)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False,)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False,)
    queries: Mapped[list["QueryHistory"]] = relationship( back_populates="user", cascade="all, delete-orphan",)

class QueryHistory(Base):
    __tablename__ = "queries"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True,)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True,)
    question: Mapped[str] = mapped_column(String(2000), nullable=False,)
    answer: Mapped[str] = mapped_column(String, nullable=False,)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False,)
    user: Mapped["User"] = relationship(back_populates="queries",)