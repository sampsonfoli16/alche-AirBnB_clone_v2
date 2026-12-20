#!/usr/bin/python3
"""Unit tests for the DBStorage class."""
import os
import unittest
from models import storage
from models.state import State


@unittest.skipIf(
    os.getenv("HBNB_TYPE_STORAGE") != "db",
    "DBStorage tests skipped when using FileStorage",
)
class TestDBStorage(unittest.TestCase):
    """Test cases for DBStorage."""

    def test_all_and_new(self):
        """Test creating and querying a State in DBStorage."""
        before = len(storage.all(State))
        state = State(name="Oregon")
        state.save()
        after = len(storage.all(State))
        self.assertEqual(after, before + 1)
        state.delete()
        storage.save()
