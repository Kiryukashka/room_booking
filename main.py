from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, Numeric, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, Session, sessionmaker, DeclarativeBase
from decimal import Decimal
from pydantic import BaseModel

DATABASE_URL = "postgresql+psycopg://postgres:postgres@localhost:5432/room_booking"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
  pass

class Room(Base):
  __tablename__ = 'rooms'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  title: Mapped[str] = mapped_column(nullable=False)
  price_per_night: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
  capacity: Mapped[int] = mapped_column(nullable=False)
  
class Booking(Base):
  __tablename__ = 'bookings'
  
  id: Mapped[int] = mapped_column(primary_key=True)
  room_id: Mapped[int] = mapped_column(ForeignKey('rooms.id', ondelete="CASCADE"), nullable=False)
  start_date: Mapped[int] = mapped_column()