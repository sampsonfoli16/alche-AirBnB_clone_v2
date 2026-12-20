#!/usr/bin/python3
"""Unit tests for the City class."""
import unittest
from models.city import City


class TestCity(unittest.TestCase):
    """Test cases for City."""

    def test_attributes(self):
        """Test City has name and state_id attributes."""
        city = City(name="San Francisco", state_id="1234")
        self.assertEqual(city.name, "San Francisco")
        self.assertEqual(city.state_id, "1234")
