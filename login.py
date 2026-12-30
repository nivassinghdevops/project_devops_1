def login(username, password):
    """
    Authenticates a user based on the provided username and password.

    Args:
        username (str): The username of the user.
        password (str): The password of the user.
    """

    if username == "admin" and password == "12345":
        print("Login Successful!")
        return True
    else:
        print("Invalid Username or Password!")
        return False


# Function call
login("admin", "12345")
