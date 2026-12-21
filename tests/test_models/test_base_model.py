
#!/usr/bin/python3
"""Unit tests for the BaseModel class."""

import unittest
from datetime import datetime
from models.base_model import BaseModel


class TestBaseModel(unittest.TestCase):
    """Test cases for BaseModel."""

    def test_initialization(self):
        """Test object initialization."""
        obj = BaseModel()

        self.assertIsInstance(obj.id, str)
        self.assertIsInstance(obj.created_at, datetime)
        self.assertIsInstance(obj.updated_at, datetime)

    def test_unique_ids(self):
        """Test that objects have unique IDs."""
        obj1 = BaseModel()
        obj2 = BaseModel()

        self.assertNotEqual(obj1.id, obj2.id)

    def test_save(self):
        """Test the save method."""
        obj = BaseModel()
        old_updated_at = obj.updated_at

        obj.save()

        self.assertGreaterEqual(obj.updated_at, old_updated_at)

    def test_to_dict(self):
        """Test dictionary conversion."""
        obj = BaseModel()
        obj_dict = obj.to_dict()

        self.assertEqual(obj_dict["__class__"], "BaseModel")
        self.assertIsInstance(obj_dict["created_at"], str)
        self.assertIsInstance(obj_dict["updated_at"], str)

    def test_kwargs_initialization(self):
        """Test initialization using keyword arguments."""
        obj = BaseModel()
        obj_dict = obj.to_dict()

        new_obj = BaseModel(**obj_dict)

        self.assertEqual(new_obj.id, obj.id)
        self.assertEqual(new_obj.__class__.__name__, "BaseModel")


if __name__ == "__main__":
    unittest.main()

