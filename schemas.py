from pydantic import BaseModel


class UserCreate(BaseModel):
    name: str
    age: int
    city: str = "indore"


class UserUpdate(BaseModel):
    name: str
    age: int
    city: str