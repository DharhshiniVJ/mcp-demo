import re

users = []

EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')

def is_valid_email(email):
    """Returns True if the email address is valid."""
    return bool(EMAIL_REGEX.match(email))

def register_user(email):
    """Registers a user by email. Returns True on success, raises ValueError if invalid."""
    if not is_valid_email(email):
        raise ValueError(f"Invalid email address: {email}")
    users.append(email)
    return True

def get_user_count():
    return len(users)

# Test
try:
    print(register_user("bad-email"))
except ValueError as e:
    print(f"Caught error: {e}")

print(register_user("user@example.com"))