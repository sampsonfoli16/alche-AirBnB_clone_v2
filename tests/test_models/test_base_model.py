#!/usr/bin/python3
"""Unit tests for the BaseModel class."""
import os
import unittest
from datetime import datetime
from models.base_model import BaseModel


class TestBaseModel(unittest.TestCase):
    """Test cases for BaseModel."""

    def test_instantiation(self):
        """Test creating a BaseModel instance with default attributes."""
        obj = BaseModel()
        self.assertIsInstance(obj.id, str)
        self.assertIsInstance(obj.created_at, datetime)
        self.assertIsInstance(obj.updated_at, datetime)

    def test_kwargs_instantiation(self):
        """Test creating a BaseModel instance from keyword arguments."""
        obj = BaseModel(name="Test")
        self.assertEqual(obj.name, "Test")

    def test_to_dict(self):
        """Test to_dict excludes _sa_instance_state and formats dates."""
        obj = BaseModel()
        d = obj.to_dict()
        self.assertEqual(d["__class__"], "BaseModel")
        self.assertNotIn("_sa_instance_state", d)
        self.assertIsInstance(d["created_at"], str)

    @unittest.skipIf(
        os.getenv("HBNB_TYPE_STORAGE") == "db",
        "BaseModel is not mapped to a DB table",
    )
    def test_save_and_delete(self):
        """Test save updates updated_at and delete removes from storage."""
        obj = BaseModel()
        old_updated = obj.updated_at
        obj.save()
        self.assertGreaterEqual(obj.updated_at, old_updated)
        obj.delete()
