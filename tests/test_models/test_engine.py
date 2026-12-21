
#!/usr/bin/python3
"""Unit tests for the FileStorage class."""

import os
import unittest
import tempfile
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage


class TestFileStorage(unittest.TestCase):
    """Test cases for FileStorage."""

    def setUp(self):
        """Set up a temporary storage file."""
        self.storage = FileStorage()
        self.original_path = FileStorage._FileStorage__file_path
        self.original_objects = FileStorage._FileStorage__objects

        self.temp_dir = tempfile.TemporaryDirectory()
        FileStorage._FileStorage__file_path = os.path.join(
            self.temp_dir.name, "test_file.json"
        )
        FileStorage._FileStorage__objects = {}

    def tearDown(self):
        """Restore the original storage settings."""
        FileStorage._FileStorage__file_path = self.original_path
        FileStorage._FileStorage__objects = self.original_objects
        self.temp_dir.cleanup()

    def test_all(self):
        """Test that all returns the storage dictionary."""
        self.assertIsInstance(self.storage.all(), dict)

    def test_new(self):
        """Test adding an object to storage."""
        obj = BaseModel()
        self.storage.new(obj)

        key = "BaseModel.{}".format(obj.id)
        self.assertIn(key, self.storage.all())
        self.assertIs(self.storage.all()[key], obj)

    def test_save(self):
        """Test saving objects to a JSON file."""
        obj = BaseModel()
        self.storage.new(obj)
        self.storage.save()

        self.assertTrue(
            os.path.exists(FileStorage._FileStorage__file_path)
        )

    def test_reload(self):
        """Test loading objects from a JSON file."""
        obj = BaseModel()
        self.storage.new(obj)
        self.storage.save()

        FileStorage._FileStorage__objects = {}
        self.storage.reload()

        key = "BaseModel.{}".format(obj.id)
        self.assertIn(key, self.storage.all())
        self.assertIsInstance(self.storage.all()[key], BaseModel)

    def test_reload_missing_file(self):
        """Test reload when the storage file does not exist."""
        self.storage.reload()
        self.assertEqual(self.storage.all(), {})


if __name__ == "__main__":
    unittest.main()

