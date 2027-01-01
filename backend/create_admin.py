
from getpass import getpass

from backend.database import SessionLocal
from backend.models import User
from backend.auth import hash_password


def create_admin():
    db = SessionLocal()

    try:
        print("=== InternSphere Admin Setup ===")

        full_name = input("Enter admin full name: ").strip()
        email = input("Enter admin email: ").strip().lower()

        if not full_name or not email or "@" not in email:
            print("Please enter a valid name and email.")
            return

        existing_user = db.query(User).filter(
            User.email == email
        ).first()

        if existing_user:
            print("This email is already registered.")
            return

        password = getpass("Enter admin password: ")
        confirm_password = getpass("Confirm admin password: ")

        if len(password) < 8:
            print("Password must contain at least 8 characters.")
            return

        if password != confirm_password:
            print("Passwords do not match.")
            return

        admin = User(
            full_name=full_name,
            email=email,
            hashed_password=hash_password(password),
            role="admin",
            is_active=True
        )

        db.add(admin)
        db.commit()

        print("Admin account created successfully!")

    except Exception as error:
        db.rollback()
        print("Admin creation failed:", error)

    finally:
        db.close()


if __name__ == "__main__":
    create_admin()
