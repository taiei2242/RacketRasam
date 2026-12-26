# test_racketrasam.py
"""
Tests for RacketRasam module.
"""

import unittest
from racketrasam import RacketRasam

class TestRacketRasam(unittest.TestCase):
    """Test cases for RacketRasam class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = RacketRasam()
        self.assertIsInstance(instance, RacketRasam)
        
    def test_run_method(self):
        """Test the run method."""
        instance = RacketRasam()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
