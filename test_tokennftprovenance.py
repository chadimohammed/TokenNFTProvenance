# test_tokennftprovenance.py
"""
Tests for TokenNFTProvenance module.
"""

import unittest
from tokennftprovenance import TokenNFTProvenance

class TestTokenNFTProvenance(unittest.TestCase):
    """Test cases for TokenNFTProvenance class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = TokenNFTProvenance()
        self.assertIsInstance(instance, TokenNFTProvenance)
        
    def test_run_method(self):
        """Test the run method."""
        instance = TokenNFTProvenance()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
