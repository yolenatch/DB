# test_dbttransform.py
"""
Tests for DBTTransform module.
"""

import unittest
from dbttransform import DBTTransform

class TestDBTTransform(unittest.TestCase):
    """Test cases for DBTTransform class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = DBTTransform()
        self.assertIsInstance(instance, DBTTransform)
        
    def test_run_method(self):
        """Test the run method."""
        instance = DBTTransform()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
