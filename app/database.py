import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
from sqlalchemy.orm import DeclarativeBase

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)# sql lite single thread settings is overrided for fast api

SessionLocal = sessionmaker(bind=engine)
# Base = declarative_base()

class Base(DeclarativeBase):
    pass