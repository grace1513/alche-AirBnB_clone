
#!/usr/bin/python3
"""Unit tests for the command interpreter."""

import unittest
from console import HBNBCommand


class TestHBNBCommand(unittest.TestCase):
    """Test cases for HBNBCommand."""

    def setUp(self):
        """Create a command interpreter for testing."""
        self.command = HBNBCommand()

    def test_quit(self):
        """Test that quit exits the interpreter."""
        self.assertTrue(self.command.do_quit(""))

    def test_eof(self):
        """Test that EOF exits the interpreter."""
        self.assertTrue(self.command.do_EOF(""))

    def test_emptyline(self):
        """Test that an empty line does nothing."""
        self.assertIsNone(self.command.emptyline())


if __name__ == "__main__":
    unittest.main()

