#!/usr/bin/python3
"""Unit tests for the Review class."""
import unittest
from models.review import Review


class TestReview(unittest.TestCase):
    """Test cases for Review."""

    def test_attributes(self):
        """Test Review has expected attributes."""
        review = Review(place_id="1", user_id="2", text="Great stay")
        self.assertEqual(review.place_id, "1")
        self.assertEqual(review.user_id, "2")
        self.assertEqual(review.text, "Great stay")
