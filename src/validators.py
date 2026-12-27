"""Input validation for login and signup forms."""
import re

from src.config import MIN_PASSWORD_LENGTH

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,20}$")


def validate_signup(username: str, email: str, password: str, confirm: str) -> list[str]:
    errors = []
    if not USERNAME_RE.match(username):
        errors.append("Username must be 3 to 20 characters: letters, digits or underscore.")
    if not EMAIL_RE.match(email):
        errors.append("Please enter a valid email address.")
    if len(password) < MIN_PASSWORD_LENGTH:
        errors.append(f"Password must be at least {MIN_PASSWORD_LENGTH} characters.")
    if not (re.search(r"[A-Za-z]", password) and re.search(r"\d", password)):
        errors.append("Password must contain at least one letter and one digit.")
    if password != confirm:
        errors.append("Passwords do not match.")
    return errors


def validate_login(username: str, password: str) -> list[str]:
    if not username or not password:
        return ["Username and password are required."]
    return []
