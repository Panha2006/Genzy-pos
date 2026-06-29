"""
auth.py  ->  LOGIN system (owner vs cashier)   [INTERMEDIATE FEATURE]

====== REQUIREMENT: file ======
====== REQUIREMENT: dictionary ======
====== REQUIREMENT: exception ======

OWNER: Person G (or whoever does login)
"""

import csv

USERS_FILE = "data/users.csv"


def load_users():
    """Read users.csv into a dictionary: {username: {password, role}}."""
    users = {}                                  # ====== dictionary ======
    try:
        with open(USERS_FILE, "r") as f:        # ====== file ======
            reader = csv.DictReader(f)
            for row in reader:
                users[row["username"]] = {
                    "password": row["password"],
                    "role": row["role"],
                }
    except FileNotFoundError:                    # ====== exception ======
        print("⚠️  users.csv not found. Cannot log in.")
    return users


def login(users):
    """Ask for username + password.

    Returns a TUPLE (username, role) if correct, or None if wrong.
    """
    print("\n======= LOGIN =======")
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    user = users.get(username)
    if user is not None and user["password"] == password:
        print(f"✅ Welcome, {username}!  (role: {user['role']})\n")
        return (username, user["role"])          # ====== tuple ======

    print("❌ Wrong username or password.\n")
    return None


def save_users(users):
    """Write all users back to users.csv."""
    with open(USERS_FILE, "w", newline="") as f:    # ====== file (writing) ======
        writer = csv.writer(f)
        writer.writerow(["username", "password", "role"])
        for username, info in users.items():
            writer.writerow([username, info["password"], info["role"]])


def signup(users):
    """Create a NEW account and save it. [NEW]

    Returns (username, role) if it worked, or None if it failed.
    """
    print("\n======= SIGN UP =======")
    username = input("New username: ").strip()

    if not username:
        print("⚠️  Username cannot be empty.")
        return None
    if username in users:                        # already exists?
        print("⚠️  That username already exists.")
        return None

    password = input("New password: ").strip()
    if not password:
        print("⚠️  Password cannot be empty.")
        return None

    role = input("Role - press Enter for cashier (owner / cashier): ").strip().lower()
    if role == "":
        role = "cashier"          # default = cashier (less typing!)
    if role not in ("owner", "cashier"):
        print("⚠️  Role must be 'owner' or 'cashier'.")
        return None

    users[username] = {"password": password, "role": role}   # add to dictionary
    save_users(users)
    print(f"✅ Account '{username}' created as {role}.")
    return (username, role)        # give it back so we can auto-login


def change_password(users, username):
    """Change the password of the logged-in user. [NEW]

    This is our simple version of 'forgot password' -
    the user sets a new password while logged in.
    """
    print("\n=== CHANGE PASSWORD ===")
    old = input("Current password: ").strip()

    if users[username]["password"] != old:
        print("❌ Current password is wrong.")
        return

    new1 = input("New password: ").strip()
    new2 = input("Type new password again: ").strip()

    if not new1:
        print("⚠️  Password cannot be empty.")
        return
    if new1 != new2:
        print("⚠️  The two passwords do not match.")
        return

    users[username]["password"] = new1
    save_users(users)
    print("✅ Password changed.\n")
