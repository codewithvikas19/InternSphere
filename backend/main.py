from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from backend.database import engine, Base
from backend import models
from backend.dependencies import get_db, get_current_user, get_current_admin
from backend.auth import verify_password
from backend.security import create_access_token

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="InternSphere",
    description="Internship Management & Workspace Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to InternSphere!",
        "status": "Application is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/departments")
def get_departments(db: Session = Depends(get_db)):
    return db.query(models.Department).all()


@app.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = db.query(models.User).filter(
        models.User.email == form_data.username.lower()
    ).first()

    if not user or not verify_password(
        form_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is inactive"
        )

    access_token = create_access_token(
        data={
            "sub": user.email,
            "role": user.role
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "role": user.role
    }
@app.get("/admin/profile")
def admin_profile(
    current_admin: models.User = Depends(get_current_admin)
):
    return {
        "message": "Welcome, Admin!",
        "id": current_admin.id,
        "full_name": current_admin.full_name,
        "email": current_admin.email,
        "role": current_admin.role
    }
@app.get("/me")
def get_my_profile(
    current_user: models.User = Depends(get_current_user)
):
    return {
        "id": current_user.id,
        "full_name": current_user.full_name,
        "email": current_user.email,
        "role": current_user.role,
        "department_id": current_user.department_id
    }