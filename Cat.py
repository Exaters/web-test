
from sqlalchemy import Column, Integer, String

from database import Base


class Cat(Base):
    __tablename__ = "cat"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, index=True)
    breed = Column(String, index=True)