from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from datetime import datetime
from app.config import Base

class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    start_datetime = Column(DateTime)
    end_datetime = Column(DateTime)
    venue_name = Column(String(255))
    address = Column(String(255))
    latitude = Column(Float)
    longitude = Column(Float)
    tags = Column(String(255))
    source_url = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
