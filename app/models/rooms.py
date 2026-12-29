from decimal import Decimal

from sqlalchemy import Numeric

from app.database.connection import Base
from sqlalchemy.orm import Mapped, mapped_column


class Room(Base):
  __tablename__ = 'rooms'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  title: Mapped[str] = mapped_column(nullable=False)
  price_per_night: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
  capacity: Mapped[int] = mapped_column(nullable=False)