from api.user.models import User
from api.user.schemas import UserModel , UserUpdate , UserRespeonse
from main import app
from core.db import get_db 
from fastapi import Depends , HTTPException, Query, status
from sqlalchemy.orm import Session
from fastapi import UploadFile, File, Form
import os
from typing import Optional


UPLOAD_DIR = "static/images"
os.makedirs(UPLOAD_DIR, exist_ok=True)

from fastapi import UploadFile, File
import shutil
import os

# Create a folder for uploads if it doesn't exist
UPLOAD_DIR = "static/images"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/users/create/", tags=["users"])
async def create_user(
    name: str = Form(...),
    email: str = Form(...),
    phone_number: str = Form(None),
    job: str = Form(...),
    image: UploadFile = File(None), 
    db: Session = Depends(get_db)
): 
    image_path = None
    if image:
        image_path = f"{UPLOAD_DIR}/{image.filename}"
        with open(image_path, "wb") as buffer:
            shutil.copyfileobj(image.file, buffer)

    new_user = User(
        name=name,
        job=job,
        email=email,
        phone_number=phone_number,
        image_url=image_path
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@app.get(
        "/users/{user_id}" , 
        response_model=UserRespeonse, 
        tags=["users"])

async def get_user ( 
    user_id : int , 
    db : Session = Depends(get_db)
    ) :

    user = db.query(User).filter(User.id == user_id).first()

    if not user :
        raise HTTPException (
            status_code=404 ,
            detail= f" User with {user_id} not found"
        )
    return user

@app.get (
    "/users/",
    response_model= list[UserRespeonse] , 
    tags= ["users"]
)

async def get_users (
    skip  : int = Query(0  , ge= 0 , description="number of record to skip"),
    limit : int = Query(10 , ge= 0 , description="maximuim number of record to return "),
    db    : Session = Depends(get_db)
):
    users = db.query(User).offset(skip).limit(limit).all()
    return users

@app.put (
    "/users/{user_id}",
    response_model = UserUpdate,
    tags = ["users"] 
)
async def update_user (
    user_id      : int, 
    name         : Optional[str] = Form(None),
    email        : Optional[str] = Form(None),
    phone_number : Optional[str] = Form(None),
    job          : Optional[str] = Form(None),
    image        : Optional[UploadFile] = File(None),
    db           : Session = Depends(get_db)
) :
    # 1. Find the existing user
    db_user = db.query(User).filter(User.id == user_id).first()

    if not db_user:
        raise HTTPException (
            status_code=404, 
            detail= f"user with {user_id} not found"
        )

    # 2. Update text fields if provided
    if name is not None:
        db_user.name = name
    if email is not None:
        db_user.email = email
    if phone_number is not None:
        db_user.phone_number = phone_number
    if job is not None:
        db_user.job = job

    # 3. Handle new image upload
    if image:
        # Generate path and save new file
        image_path = f"{UPLOAD_DIR}/{image.filename}"
        with open(image_path, "wb") as buffer:
            shutil.copyfileobj(image.file, buffer)
        
        # Update the database path
        db_user.image_url = image_path

    db.commit()
    db.refresh(db_user)
    return db_user


@app.delete(
    "/users/{user_id}",
    tags=["users"]
)
async def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    """Delete a user by ID"""
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    
    db.delete(user)
    db.commit()
    
    return f"user with {user_id} deleted successfully"