#!/usr/bin/python3
"""Unit tests for the State class."""
import unittest
from models.state import State


class TestState(unittest.TestCase):
    """Test cases for State."""

    def test_attributes(self):
        """Test State has name attribute."""
        state = State(name="California")
        self.assertEqual(state.name, "California")
        self.assertTrue(hasattr(state, "cities"))
