#!/usr/bin/python3
"""Unit tests for the FileStorage class."""
import os
import unittest
from models.engine.file_storage import FileStorage
from models.state import State


@unittest.skipIf(
    os.getenv("HBNB_TYPE_STORAGE") == "db",
    "FileStorage tests skipped when using DBStorage",
)
class TestFileStorage(unittest.TestCase):
    """Test cases for FileStorage."""

    def test_all_and_delete(self):
        """Test all(cls) filtering and delete(obj)."""
        fs = FileStorage()
        state = State(name="Nevada")
        fs.new(state)
        fs.save()
        key = "State.{}".format(state.id)
        self.assertIn(key, fs.all(State))
        fs.delete(state)
        self.assertNotIn(key, fs.all(State))
