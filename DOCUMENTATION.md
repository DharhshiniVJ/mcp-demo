# MCP Demo Project — Documentation

## Overview

A minimal Python project for learning MCP (Model Context Protocol). It implements a simple user registration system with email validation.

---

## Project Structure

```
mcp-demo/
├── app.py        # Core application logic
├── notes.txt     # Developer to-do notes
└── README.md     # Project readme
```

---

## Module: `app.py`

### Description
Provides user registration functionality backed by an in-memory list.

### Constants

| Name | Description |
|------|-------------|
| `EMAIL_REGEX` | Compiled regex pattern for validating email addresses. Matches standard `user@domain.tld` format. |
| `users` | In-memory list storing registered email addresses. |

### Functions

#### `is_valid_email(email: str) -> bool`
Validates whether a given string is a properly formatted email address.

- **Parameters:** `email` — the string to validate
- **Returns:** `True` if valid, `False` otherwise
- **Example:**
  ```python
  is_valid_email("user@example.com")  # True
  is_valid_email("bad-email")         # False
  ```

#### `register_user(email: str) -> bool`
Registers a new user by their email address.

- **Parameters:** `email` — the email address to register
- **Returns:** `True` on success
- **Raises:** `ValueError` if the email address is invalid
- **Example:**
  ```python
  register_user("user@example.com")  # True
  register_user("bad-email")         # raises ValueError
  ```

#### `get_user_count() -> int`
Returns the total number of registered users.

- **Returns:** Integer count of entries in the `users` list
- **Example:**
  ```python
  get_user_count()  # 0 (before any registrations)
  ```

---

## Open TODOs

| File | TODO |
|------|------|
| `notes.txt` | Review architecture |
| `notes.txt` | Add error handling |
| `notes.txt` | Clean up code |
| `README.md` | Update documentation |

---

## Known Limitations

- **No persistence** — the `users` list is in-memory only; all data is lost when the process exits.
- **No duplicate checking** — the same email can be registered multiple times.
- **No logging** — registration events are not recorded anywhere.
- **No tests** — there is currently no test suite.

---

## Planned Improvements

As noted in `README.md` and `notes.txt`:

1. Improve input validation
2. Add logging
3. Write tests
4. Review overall architecture
5. Add error handling throughout
6. Update documentation

---

## Usage

```python
from app import register_user, get_user_count

try:
    register_user("alice@example.com")
    print(f"Total users: {get_user_count()}")
except ValueError as e:
    print(f"Registration failed: {e}")
```
