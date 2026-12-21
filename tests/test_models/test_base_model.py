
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

    def test_recreate_instance(self):
        """Test recreating an instance from a dictionary."""
        original = BaseModel()
        original.name = "My_First_Model"
        original.my_number = 89

        obj_dict = original.to_dict()
        new_obj = BaseModel(**obj_dict)

        self.assertEqual(original.id, new_obj.id)
        self.assertEqual(original.name, new_obj.name)
        self.assertEqual(original.my_number, new_obj.my_number)
        self.assertEqual(original.created_at, new_obj.created_at)
        self.assertEqual(original.updated_at, new_obj.updated_at)
        self.assertIsNot(original, new_obj)

    def test_class_attribute_not_created(self):
        """Test that __class__ is not added as an attribute."""
        original = BaseModel()
        new_obj = BaseModel(**original.to_dict())

        self.assertNotIn("__class__", new_obj.__dict__)


if __name__ == "__main__":
    unittest.main()

