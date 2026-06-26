from sqlalchemy import Column, Integer, String, Float
from database import Base

# Address model
class Address(Base):
    """
    Address model to store address information in the database.
    """
    __tablename__ = "addresses" # table name
    id = Column(Integer, primary_key=True, index=True) # primary key
    name = Column(String, nullable=False) # name
    street = Column(String, nullable=False) # street
    city = Column(String, nullable=False) # city
    latitude = Column(Float, nullable=False) # latitude
    longitude = Column(Float, nullable=False) # longitude