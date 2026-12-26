"""Create a staff account or reset any password. Run on the server machine only.

    python scripts/set_password.py <username>              reset a password
    python scripts/set_password.py <username> --role admin create the account
"""

import argparse
import getpass
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.services.auth_service import hash_password, load_users, save_users  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("username")
    parser.add_argument("--role", choices=["admin", "teacher"], help="create a new staff account")
    args = parser.parse_args()

    users = load_users()
    if args.username not in users:
        if not args.role:
            sys.exit("User not found. Pass --role to create a staff account.")
        users[args.username] = {"role": args.role, "name": args.username}

    password = getpass.getpass("New password: ").strip()
    if len(password) < 8 or password != getpass.getpass("Repeat password: ").strip():
        sys.exit("Passwords must match and be at least 8 characters.")

    users[args.username]["password"] = hash_password(password)
    save_users(users)
    print("Password saved.")


if __name__ == "__main__":
    main()
