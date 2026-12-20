#!/usr/bin/python3
"""Defines the State class for the AirBnB clone."""
import os
from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from models.base_model import Base, BaseModel


class State(BaseModel, Base):
    """Represents a state for the AirBnB clone."""

    __tablename__ = "states"
    name = Column(String(128), nullable=False)

    if os.getenv("HBNB_TYPE_STORAGE") == "db":
        cities = relationship(
            "City", backref="state", cascade="all, delete-orphan"
        )
    else:
        @property
        def cities(self):
            """Return the list of City objects linked to this State."""
            from models import storage
            from models.city import City
            return [
                city for city in storage.all(City).values()
                if city.state_id == self.id
            ]
