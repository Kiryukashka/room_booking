from decimal import Decimal

from pydantic import BaseModel


class CreateRoom(BaseModel):
  title: str
  price_per_night: Decimal
  capacity: int