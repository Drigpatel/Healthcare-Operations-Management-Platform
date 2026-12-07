from pydantic import BaseModel, EmailStr, Field

class RegisterRequest(BaseModel):
    email: EmailStr
    full_name: str = Field(min_length=2, max_length=150)
    password: str = Field(min_length=10, max_length=72)

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
