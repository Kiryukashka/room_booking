from fastapi import FastAPI, Depends, HTTPException
from datetime import date
from sqlalchemy import create_engine, Numeric, ForeignKey, Date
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
  room_id: Mapped[int] = mapped_column(ForeignKey('rooms.id', ondelete="CASCADE", nullable=False))
  start_date: Mapped[date] = mapped_column(Date, nullable=False)
  end_date: Mapped[date] = mapped_column(Date, nullable=False)
  total_price: Mapped[Decimal] = mapped_column(Numeric, nullable=False)
  
Base.metadata.create_all(bind=engine)

class CreateRoom(BaseModel):
  title: str
  price_per_night: Decimal
  capacity: int
  
class CreateBooking(BaseModel):
  room_id: int
  start_date: date
  end_date: date
  total_price: Decimal
  
app = FastAPI(title='Room Booking App')

def db_create():
  db = SessionLocal()
  try:
    yield db
  finally:
    db.close()
  
@app.get('/rooms')
def get_rooms(db: Session = Depends(db_create)):
  rooms = db.query(Room).all()
  
  return rooms

@app.post('/rooms')
def add_romm(room: CreateRoom, db: Session = Depends(db_create)):
  new_room = Room(**room.model_dump())
  
  db.add(new_room)
  db.commit()
  db.refresh(new_room)

@app.get('/rooms/{room_id}')
def get_room(room_id: int, db: Session = Depends(db_create)):
  room = db.query(Room).filter(Room.id == room_id).first()
  
  if room is None:
    raise HTTPException(status_code=404, detail='Room not found')
  
  return room
