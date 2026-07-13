
from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    role: str="guest"

class UserResponse(UserCreate):
    id: int
    name: str

    class Config:
     from_attributes = True

class BlogBase(BaseModel):
    title: str
    description: str

class BlogCreate(BlogBase):
    pass

class BlogResponse(BlogBase):
    id: int

    class Config:
        from_attributes = True