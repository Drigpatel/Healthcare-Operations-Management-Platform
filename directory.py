from pydantic import BaseModel, EmailStr, Field
from app.schemas.common import ORMModel

class HospitalCreate(BaseModel):
    name: str = Field(min_length=2, max_length=160)
    address: str
    city: str
    phone: str | None = None
    description: str | None = None

class HospitalRead(ORMModel):
    id: int
    name: str
    address: str
    city: str
    phone: str | None
    description: str | None

class DepartmentCreate(BaseModel):
    hospital_id: int
    name: str
    code: str = Field(min_length=2, max_length=20)

class DepartmentRead(ORMModel):
    id: int
    hospital_id: int
    name: str
    code: str

class DoctorCreate(BaseModel):
    department_id: int | None = None
    full_name: str
    specialty: str
    email: EmailStr | None = None
    phone: str | None = None

class DoctorRead(ORMModel):
    id: int
    department_id: int | None
    full_name: str
    specialty: str
    email: EmailStr | None
    phone: str | None
    is_active: bool
