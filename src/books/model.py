from sqlalchemy import Column, Integer, String, Boolean
from src.database import Base

class Book(Base):
    __tablename__ = "book"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    author = Column(String)
    price = Column(Integer)