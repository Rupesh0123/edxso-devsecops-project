from pydantic import BaseModel, EmailStr, Field


class UserRegister(BaseModel):
    email: EmailStr
    password: str = Field(min_length=12, max_length=128)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class GenerateRequest(BaseModel):
    prompt: str = Field(min_length=3, max_length=1000)
    idempotency_key: str = Field(min_length=16, max_length=128)


class JobResponse(BaseModel):
    job_id: str
    status: str
    message: str
