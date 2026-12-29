from datetime import date

from fastapi import APIRouter, Depends

from app.database.connection import db_create
from app.services import room_services

from sqlalchemy.orm import Session

from app.schemas.rooms import CreateRoom

router = APIRouter(prefix='/rooms')

@router.get('')
def get_rooms(db: Session = Depends(db_create)):
  return room_services.get_rooms(db)
    
@router.post('')
def add_room(room: CreateRoom, db: Session = Depends(db_create)):
  return room_services.add_room(room, db)

@router.get('/{room_id}')
def get_room(room_id: int, db: Session = Depends(db_create)):
  return room_services.get_room(room_id, db)

@router.get('/{room_id}/availability')
def check_availability(
  room_id: int,
  start_date: date,
  end_date: date,
  db: Session = Depends(db_create)
):
  return room_services.check_availability(
    room_id,
    start_date,
    end_date,
    db
  )