import re

users = []

def register_user(email):
    # TODO: validate email
    users.append(email)
    return True

def get_user_count():
    return len(users)

print(register_user("bad-email"))