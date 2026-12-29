from fastapi import FastAPI

from app.database.init_db import create_tables
from app.routers import rooms, booking



app = FastAPI(title='Room Booking App')
app.include_router(rooms.router)
app.include_router(booking.router)


@app.on_event('startup')
def startup():
  create_tables()