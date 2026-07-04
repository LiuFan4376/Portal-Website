import os

from sqlalchemy import select

from app.core.security import hash_password
from app.db.session import SessionLocal
from app.models import AdminUser


def main() -> None:
    username = os.environ.get("ADMIN_INITIAL_USERNAME", "admin")
    password = os.environ.get("ADMIN_INITIAL_PASSWORD")
    if not password:
        raise RuntimeError("ADMIN_INITIAL_PASSWORD is required")

    with SessionLocal() as db:
        existing = db.scalar(select(AdminUser).where(AdminUser.username == username))
        if existing:
            print(f"Admin user '{username}' already exists")
            return

        db.add(AdminUser(username=username, password_hash=hash_password(password)))
        db.commit()
        print(f"Admin user '{username}' created")


if __name__ == "__main__":
    main()
