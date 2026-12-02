"""Optional CLI utility to create an initial Admin user from environment/CLI input."""

import argparse
from getpass import getpass
import os
import sys

from sqlalchemy import select

from app.core.database import SessionLocal
from app.core.security import hash_password
from app.models.user import User, UserRole


def main() -> None:
    parser = argparse.ArgumentParser(description="Create an initial RecruitX Admin user.")
    parser.add_argument("--email", required=True, help="Admin email address")
    parser.add_argument("--name", default="RecruitX Admin", help="Admin full name")
    parser.add_argument(
        "--password",
        default=os.environ.get("RECRUITX_ADMIN_PASSWORD"),
        help="Admin password (or set RECRUITX_ADMIN_PASSWORD env var)",
    )
    args = parser.parse_args()
    password = args.password
    if not password:
        password = getpass("Initial admin password: ")
        confirmation = getpass("Confirm admin password: ")
        if password != confirmation:
            print("Error: Passwords do not match.", file=sys.stderr)
            sys.exit(1)

    if len(password) < 8:
        print("Error: Admin password must be at least 8 characters.", file=sys.stderr)
        sys.exit(1)

    with SessionLocal() as db:
        existing = db.scalar(select(User).where(User.email == args.email.lower().strip()))
        if existing:
            print(f"User {args.email} already exists with role '{existing.role.value}'.")
            return

        admin = User(
            email=args.email.lower().strip(),
            full_name=args.name.strip(),
            hashed_password=hash_password(password),
            role=UserRole.ADMIN,
            is_active=True,
            is_verified=True,
        )
        db.add(admin)
        db.commit()
        print(f"Created admin user: {admin.email}")


if __name__ == "__main__":
    main()
