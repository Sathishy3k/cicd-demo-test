#!/usr/bin/env python3
"""
Functional tests for the cicd-demo application
These tests validate the application behavior from an end-to-end perspective
"""
import unittest
import sys
import os

# Add the parent directory to the path to import the app module
# In real scenario, this would import from the deployed/installed application
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'mock_app'))

from mock_app import greet, add_numbers


class TestGreetFunctionality(unittest.TestCase):
    """Functional tests for the greet function"""

    def test_001_greet_returns_string(self):
        """TC001: Verify greet function returns a string type"""
        result = greet("Test")
        self.assertIsInstance(result, str, "Greet function should return a string")

    def test_002_greet_default_world(self):
        """TC002: Verify greet function defaults to 'World' when no name provided"""
        result = greet()
        self.assertIn("World", result, "Default greeting should contain 'World'")
        self.assertEqual(result, "Hello, World!")

    def test_003_greet_with_special_characters(self):
        """TC003: Verify greet function handles special characters in name"""
        special_names = ["John@123", "Alice#$%", "Bob!&*"]
        for name in special_names:
            result = greet(name)
            self.assertIn(name, result, f"Greeting should contain the name: {name}")
            self.assertTrue(result.startswith("Hello, "), "Greeting should start with 'Hello, '")

    def test_004_greet_with_long_name(self):
        """TC004: Verify greet function handles very long names"""
        long_name = "A" * 1000
        result = greet(long_name)
        self.assertIn(long_name, result, "Greeting should contain the long name")

    def test_005_greet_with_unicode_characters(self):
        """TC005: Verify greet function handles Unicode characters"""
        unicode_names = ["José", "François", "北京", "مرحبا"]
        for name in unicode_names:
            result = greet(name)
            self.assertIn(name, result, f"Greeting should handle Unicode name: {name}")


class TestAddNumbersFunctionality(unittest.TestCase):
    """Functional tests for the add_numbers function"""

    def test_006_add_large_positive_numbers(self):
        """TC006: Verify addition of very large positive numbers"""
        result = add_numbers(999999999, 1)
        self.assertEqual(result, 1000000000, "Should correctly add large numbers")

    def test_007_add_large_negative_numbers(self):
        """TC007: Verify addition of very large negative numbers"""
        result = add_numbers(-999999999, -1)
        self.assertEqual(result, -1000000000, "Should correctly add large negative numbers")

    def test_008_add_decimal_precision(self):
        """TC008: Verify decimal precision in floating point addition"""
        result = add_numbers(0.1, 0.2)
        # Using assertAlmostEqual due to floating point precision
        self.assertAlmostEqual(result, 0.3, places=7, 
                              msg="Should handle floating point precision correctly")

    def test_009_add_mixed_integer_and_float(self):
        """TC009: Verify addition of mixed integer and float types"""
        result = add_numbers(5, 3.5)
        self.assertEqual(result, 8.5, "Should correctly add integer and float")
        self.assertIsInstance(result, float, "Result should be float when mixing types")

    def test_010_add_numbers_commutative_property(self):
        """TC010: Verify commutative property of addition (a+b = b+a)"""
        a, b = 42, 58
        result1 = add_numbers(a, b)
        result2 = add_numbers(b, a)
        self.assertEqual(result1, result2, 
                        "Addition should be commutative: a+b should equal b+a")


if __name__ == "__main__":
    # Run tests with verbose output
    unittest.main(verbosity=2)
