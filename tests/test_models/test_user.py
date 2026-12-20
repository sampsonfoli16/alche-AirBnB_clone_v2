#!/usr/bin/python3
"""Unit tests for the User class."""
import unittest
from models.user import User


class TestUser(unittest.TestCase):
    """Test cases for User."""

    def test_attributes(self):
        """Test User has expected attributes."""
        user = User(email="a@b.com", password="pwd", first_name="A", last_name="B")
        self.assertEqual(user.email, "a@b.com")
        self.assertEqual(user.password, "pwd")
        self.assertEqual(user.first_name, "A")
        self.assertEqual(user.last_name, "B")
