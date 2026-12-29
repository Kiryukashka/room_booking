from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


DATABASE_URL = "postgresql+psycopg://postgres:postgres@localhost:5432/room_booking"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
  pass

def db_create():
  db = SessionLocal()
  try:
    yield db
  finally:
    db.close()