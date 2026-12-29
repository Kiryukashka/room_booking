from datetime import date

from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.models.booking import Booking
from app.models.rooms import Room
from app.schemas.rooms import CreateRoom

def get_room_or_404(room_id: int, db: Session):
  room = db.query(Room).filter(Room.id == room_id).first()
    
  if room is None:
    raise HTTPException(status_code=404, detail='Room not found')
    
  return room

def check_existing_booking(
  room_id: int,
  start_date: date,
  end_date: date,
  db: Session
):
  existing_booking = db.query(Booking).filter(
    Booking.room_id == room_id,
    Booking.start_date < end_date,
    Booking.end_date > start_date
    ).first()

  return existing_booking

def get_rooms(db: Session):
  return db.query(Room).all()

def add_room(room: CreateRoom, db: Session):
  new_room = Room(**room.model_dump())
    
  db.add(new_room)
  db.commit()
  db.refresh(new_room)
  
  return new_room

def get_room(room_id: int, db: Session):
  return get_room_or_404(room_id, db)

def check_availability(
  room_id: int,
  start_date: date,
  end_date: date,
  db: Session
):
  get_room_or_404(room_id, db)
  
  if end_date <= start_date:
    raise HTTPException(status_code=400, detail='Invalid dates')
  
  existing_booking = check_existing_booking(
    room_id, start_date, end_date, db
  )
  
  if existing_booking:
    return {'room_id': room_id, 'available': False}
  
  return {'room_id': room_id, 'available': True}
  