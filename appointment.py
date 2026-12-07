from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field, model_validator
from app.schemas.common import ORMModel

class AppointmentCreate(BaseModel):
    patient_id: int
    doctor_id: int
    scheduled_at: datetime
    duration_minutes: int = Field(default=30, ge=10, le=240)
    reason: str | None = None

    @model_validator(mode="after")
    def future_appointment(self):
        if self.scheduled_at <= datetime.now(self.scheduled_at.tzinfo):
            raise ValueError("Appointment must be in the future")
        return self

class AppointmentUpdate(BaseModel):
    status: Literal["scheduled", "confirmed", "completed", "cancelled"] | None = None
    scheduled_at: datetime | None = None
    duration_minutes: int | None = Field(default=None, ge=10, le=240)
    reason: str | None = None

class AppointmentRead(ORMModel):
    id: int
    patient_id: int
    doctor_id: int
    scheduled_at: datetime
    duration_minutes: int
    status: str
    reason: str | None
