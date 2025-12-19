from typing import Optional
from pydantic import BaseModel , validator , EmailStr

class UserBase( BaseModel):
    name         : str
    email        : EmailStr
    phone_number : str
    job          : str
    image_url: Optional[str] = None

class UserUpdate ( UserBase):
    name         : Optional[str] = None
    email        : Optional[EmailStr] = None
    phone_number : Optional[str] = None
    job          : Optional[str] = None

class UserRespeonse (UserBase) :
    id: int  # Only in response
    name: str
    email: EmailStr
    phone_number: Optional[str] = None
    job: str

class UserModel ( UserBase):
    @validator("name")
    def validate_name (cls,v):
        if not v :
            raise ValueError ("name is required ")
        elif len(v) < 3 :
            raise ValueError ("name must be longer than 3 characters")
        return v


    class Config :
        from_attributes = True
