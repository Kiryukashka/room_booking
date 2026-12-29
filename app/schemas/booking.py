from datetime import date

from pydantic import BaseModel


class CreateBooking(BaseModel):
  room_id: int
  start_date: date
  end_date: date
  