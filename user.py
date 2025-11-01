# ---- IMPORTS -----
# to run: python main.py
import json, os

USER_FILE = "users.json"

# Load users from the JSON file
def load_users():
    if not os.path.exists(USER_FILE):
        return {}
    with open(USER_FILE, "r") as f:
        try:
            users = json.load(f)
            if isinstance(users, dict):
                return users
            return {}
        except json.JSONDecodeError:
            return {}

# Save users to the JSON file
def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f, indent=4)

# Register a new user
def register_user(username, password):
    users = load_users()
    if username in users:
        return False, "Username already exists!"
    users[username] = {"password": password}
    save_users(users)
    return True, "User registered successfully!"

# Login an existing user
def login_user(username, password):
    users = load_users()
    if username in users and users[username]["password"] == password:
        return True, "Login successful!"
    return False, "Invalid username or password!"
