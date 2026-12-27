"""Unit tests for security and validation helpers. Run with: python -m unittest discover tests"""
import unittest

from src.security import hash_password, verify_password
from src.validators import validate_login, validate_signup


class SecurityTests(unittest.TestCase):
    def test_hash_is_not_plain_text_and_verifies(self):
        stored = hash_password("abc12345")
        self.assertNotIn("abc12345", stored)
        self.assertTrue(verify_password("abc12345", stored))

    def test_wrong_password_rejected(self):
        stored = hash_password("abc12345")
        self.assertFalse(verify_password("wrong1234", stored))

    def test_same_password_gets_different_salts(self):
        self.assertNotEqual(hash_password("abc12345"), hash_password("abc12345"))

    def test_malformed_hash_rejected(self):
        self.assertFalse(verify_password("abc12345", "not-a-valid-hash"))


class ValidationTests(unittest.TestCase):
    def test_valid_signup_has_no_errors(self):
        self.assertEqual(validate_signup("user_1", "a@b.com", "abc12345", "abc12345"), [])

    def test_invalid_signup_collects_errors(self):
        errors = validate_signup("x", "bad-email", "short", "other")
        self.assertGreaterEqual(len(errors), 4)

    def test_login_requires_both_fields(self):
        self.assertTrue(validate_login("", "pw"))
        self.assertEqual(validate_login("user", "pw"), [])


if __name__ == "__main__":
    unittest.main()
