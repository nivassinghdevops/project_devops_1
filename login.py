import bcrypt

# Example mock database storing hashed passwords (bytes)
MOCK_USER_DB = {
    "alice": bcrypt.hashpw(b"supersecret123", bcrypt.gensalt()),
}


def login(username: str, password: str) -> bool:
    """
    Authenticates a user based on the provided username and password.

    Args:
        username (str): The username of the user.
        password (str): The password of the user.

    Returns:
        bool: True if authentication succeeds, False otherwise.
    """
    if not username or not password:
        return False

    stored_hash = MOCK_USER_DB.get(username)
    if not stored_hash:
        return False

    # Securely compare the provided password against the stored hash
    return bcrypt.checkpw(password.encode("utf-8"), stored_hash)
