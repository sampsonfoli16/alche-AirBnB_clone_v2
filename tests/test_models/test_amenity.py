#!/usr/bin/python3
"""Unit tests for the Amenity class."""
import unittest
from models.amenity import Amenity


class TestAmenity(unittest.TestCase):
    """Test cases for Amenity."""

    def test_attributes(self):
        """Test Amenity has name attribute."""
        amenity = Amenity(name="Wifi")
        self.assertEqual(amenity.name, "Wifi")
