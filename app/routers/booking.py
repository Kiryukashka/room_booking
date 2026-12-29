from fastapi import APIRouter, Depends, HTTPException

from app.database.connection import db_create
from app.models.booking import Booking
from app.models.rooms import Room
from app.services import booking_services

from sqlalchemy.orm import Session

from app.schemas.booking import CreateBooking

router = APIRouter(prefix='/bookings')

@router.post('')
def add_booking(booking: CreateBooking, db: Session = Depends(db_create)):
  return booking_services.add_booking(booking, db)

@router.get('')
def get_bookings(db: Session = Depends(db_create)):
  return booking_services.get_bookings(db)
  
@router.delete('/{booking_id}')
def delete_booking(booking_id: int, db: Session = Depends(db_create)):
  return booking_services.delete_booking(booking_id, db)