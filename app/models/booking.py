from datetime import date
from decimal import Decimal

from sqlalchemy import Date, ForeignKey, Numeric

from app.database.connection import Base
from sqlalchemy.orm import Mapped, mapped_column


class Booking(Base):
  __tablename__ = 'bookings'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  room_id: Mapped[int] = mapped_column(ForeignKey('rooms.id', ondelete="CASCADE"), nullable=False)
  start_date: Mapped[date] = mapped_column(Date, nullable=False)
  end_date: Mapped[date] = mapped_column(Date, nullable=False)
  total_price: Mapped[Decimal] = mapped_column(Numeric, nullable=False)