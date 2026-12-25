# test_jadepipeline.py
"""
Tests for JadePipeline module.
"""

import unittest
from jadepipeline import JadePipeline

class TestJadePipeline(unittest.TestCase):
    """Test cases for JadePipeline class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = JadePipeline()
        self.assertIsInstance(instance, JadePipeline)
        
    def test_run_method(self):
        """Test the run method."""
        instance = JadePipeline()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
