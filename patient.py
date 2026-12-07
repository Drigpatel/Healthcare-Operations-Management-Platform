from datetime import date, datetime
from typing import Literal
from pydantic import BaseModel, EmailStr, Field, model_validator
from app.schemas.common import ORMModel

Status = Literal["active", "inactive", "on_hold"]

class PatientCreate(BaseModel):
    medical_record_number: str = Field(min_length=3, max_length=30)
    first_name: str = Field(min_length=1, max_length=80)
    last_name: str = Field(min_length=1, max_length=80)
    email: EmailStr | None = None
    date_of_birth: date
    status: Status = "active"
    notes: str | None = None

    @model_validator(mode="after")
    def validate_business_rules(self):
        if self.date_of_birth >= date.today():
            raise ValueError("Date of birth must be in the past")
        if self.status == "active" and not self.email:
            raise ValueError("Email is required for active patients")
        return self

class PatientUpdate(BaseModel):
    first_name: str | None = Field(default=None, min_length=1, max_length=80)
    last_name: str | None = Field(default=None, min_length=1, max_length=80)
    email: EmailStr | None = None
    status: Status | None = None
    notes: str | None = None

class PatientRead(ORMModel):
    id: int
    medical_record_number: str
    first_name: str
    last_name: str
    email: EmailStr | None
    date_of_birth: date
    status: str
    created_at: datetime | None
