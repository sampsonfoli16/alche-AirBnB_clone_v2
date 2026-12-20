#!/usr/bin/python3
"""Defines the City class for the AirBnB clone."""
from sqlalchemy import Column, ForeignKey, String
from sqlalchemy.orm import relationship
from models.base_model import Base, BaseModel


class City(BaseModel, Base):
    """Represents a city for the AirBnB clone."""

    __tablename__ = "cities"
    name = Column(String(128), nullable=False)
    state_id = Column(String(60), ForeignKey("states.id"), nullable=False)
    places = relationship(
        "Place", backref="cities", cascade="all, delete-orphan"
    )
