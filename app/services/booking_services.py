from datetime import date

from fastapi import HTTPException

from app.models.booking import Booking
from app.models.rooms import Room
from app.schemas.booking import CreateBooking

from sqlalchemy.orm import Session

def check_existing_booking(
  booking: CreateBooking,
  db: Session
):
  existing_booking = db.query(Booking).filter(
    Booking.room_id == booking.room_id,
    Booking.start_date < booking.end_date,
    Booking.end_date > booking.start_date
  ).first()
  
  return existing_booking

def calculate_booking_price(room: Room, start_date, end_date):
  booking_days = (end_date - start_date).days
  total_price = room.price_per_night * booking_days
  
  return total_price



def add_booking(booking: CreateBooking, db: Session):
  room = db.query(Room).filter(Room.id == booking.room_id).first()  
    
  if room is None:
    raise HTTPException(status_code=404, detail='Room not found')
  
  existing_booking = check_existing_booking(booking, db)
  
  if existing_booking:
    raise HTTPException(status_code=400, detail='Room is already booked')
  
  if booking.end_date <= booking.start_date:
    raise HTTPException(status_code=400, detail='Invalid booking dates')
  
  total_price = calculate_booking_price(
    room,
    booking.start_date,
    booking.end_date
  )
  
  new_booking = Booking(**booking.model_dump(), total_price = total_price)

  db.add(new_booking)
  db.commit()
  db.refresh(new_booking)
  
  return new_booking

def get_bookings(db: Session):
  return db.query(Booking).all()
  
def delete_booking(booking_id: int, db: Session):
  booking = db.query(Booking).filter(Booking.id == booking_id).first()
    
  if booking is None:
    raise HTTPException(status_code=404, detail='Booking not found')
  
  db.delete(booking)
  db.commit()
  
  return {'message': 'Booking deleted'}