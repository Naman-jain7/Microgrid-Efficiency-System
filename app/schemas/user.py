from pydantic import BaseModel, EmailStr


class UserSignup(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    username: str



class UserOut(BaseModel):
    id: str
    full_name: str
    username: str
    email: str
