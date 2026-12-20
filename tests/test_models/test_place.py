#!/usr/bin/python3
"""Unit tests for the Place class."""
import unittest
from models.place import Place


class TestPlace(unittest.TestCase):
    """Test cases for Place."""

    def test_attributes(self):
        """Test Place has expected attributes."""
        place = Place(city_id="1", user_id="2", name="Loft", number_rooms=2)
        self.assertEqual(place.city_id, "1")
        self.assertEqual(place.user_id, "2")
        self.assertEqual(place.name, "Loft")
        self.assertEqual(place.number_rooms, 2)
