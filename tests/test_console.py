#!/usr/bin/python3
"""Unit tests for the HBNBCommand console."""
import io
import os
import unittest
from unittest.mock import patch
from console import HBNBCommand
from models import storage
from models.place import Place
from models.state import State


class TestHBNBCommand(unittest.TestCase):
    """Test cases for HBNBCommand."""

    @unittest.skipIf(
        os.getenv("HBNB_TYPE_STORAGE") == "db",
        "Console param test runs with FileStorage",
    )
    def test_create_with_params(self):
        """Test create command with string, integer, and float parameters."""
        with patch("sys.stdout", new=io.StringIO()) as out:
            HBNBCommand().onecmd('create State name="California"')
            state_id = out.getvalue().strip()
        self.assertIn("State.{}".format(state_id), storage.all(State))
        state = storage.all(State)["State.{}".format(state_id)]
        self.assertEqual(state.name, "California")

        with patch("sys.stdout", new=io.StringIO()) as out:
            HBNBCommand().onecmd(
                'create Place city_id="0001" name="My_little_house" '
                "number_rooms=4 latitude=37.773972 bad_param"
            )
            place_id = out.getvalue().strip()
        place = storage.all(Place)["Place.{}".format(place_id)]
        self.assertEqual(place.name, "My little house")
        self.assertEqual(place.number_rooms, 4)
        self.assertEqual(place.latitude, 37.773972)

    def test_create_missing_class(self):
        """Test create command with missing or invalid class name."""
        with patch("sys.stdout", new=io.StringIO()) as out:
            HBNBCommand().onecmd("create")
            self.assertEqual(out.getvalue().strip(), "** class name missing **")
        with patch("sys.stdout", new=io.StringIO()) as out:
            HBNBCommand().onecmd("create NonExistent")
            self.assertEqual(
                out.getvalue().strip(), "** class doesn't exist **"
            )
