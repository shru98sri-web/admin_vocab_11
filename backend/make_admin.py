"""Grant the Firebase admin custom claim to an existing account once.

Usage: python backend/make_admin.py admin@example.com
"""
import argparse
import os

import firebase_admin
from firebase_admin import auth, credentials


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("email", help="Email address of the existing Firebase user")
    args = parser.parse_args()
    key_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "serviceAccountKey.json")
    firebase_admin.initialize_app(credentials.Certificate(key_path))
    user = auth.get_user_by_email(args.email)
    claims = dict(user.custom_claims or {})
    claims["admin"] = True
    auth.set_custom_user_claims(user.uid, claims)
    print(f"Admin role granted to {user.email}")


if __name__ == "__main__":
    main()
