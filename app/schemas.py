from pydantic import BaseModel ,EmailStr
from datetime import datetime


class PostBase(BaseModel):
    title : str 
    content : str 
    published : bool = True

class PostCreate(PostBase):
    pass

class Post(PostBase):
    created_at : datetime

class UserCreate(BaseModel):
    email : EmailStr
    password : str

class UserOut(BaseModel):
    email : str
    id : int

class UserLogin(BaseModel):
    email  : EmailStr
    password : str
