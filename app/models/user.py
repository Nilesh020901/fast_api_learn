from pydantic import BaseModel, Field, EmailStr

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=6, max_length=72)