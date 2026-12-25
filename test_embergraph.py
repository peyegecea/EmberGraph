# test_embergraph.py
"""
Tests for EmberGraph module.
"""

import unittest
from embergraph import EmberGraph

class TestEmberGraph(unittest.TestCase):
    """Test cases for EmberGraph class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = EmberGraph()
        self.assertIsInstance(instance, EmberGraph)
        
    def test_run_method(self):
        """Test the run method."""
        instance = EmberGraph()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
