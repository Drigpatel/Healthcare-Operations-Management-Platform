from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.api.deps import get_current_user
from app.core.database import get_db
from app.models.appointment import Appointment
from app.models.patient import Patient
from app.models.doctor import Doctor
from app.schemas.appointment import AppointmentCreate, AppointmentRead, AppointmentUpdate

router = APIRouter()

@router.post("/", response_model=AppointmentRead, status_code=201)
def create_appointment(payload: AppointmentCreate, db: Session = Depends(get_db), _=Depends(get_current_user)):
    patient = db.get(Patient, payload.patient_id)
    doctor = db.get(Doctor, payload.doctor_id)
    if not patient or patient.status != "active":
        raise HTTPException(status_code=422, detail="Appointment requires an active patient")
    if not doctor or not doctor.is_active:
        raise HTTPException(status_code=422, detail="Appointment requires an active doctor")
    item = Appointment(**payload.model_dump()); db.add(item)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Doctor already has an appointment at this time")
    db.refresh(item); return item

@router.get("/", response_model=list[AppointmentRead])
def list_appointments(status: str | None = None, db: Session = Depends(get_db), _=Depends(get_current_user)):
    q = db.query(Appointment)
    if status: q = q.filter(Appointment.status == status)
    return q.order_by(Appointment.scheduled_at).limit(100).all()

@router.patch("/{appointment_id}", response_model=AppointmentRead)
def update_appointment(appointment_id: int, payload: AppointmentUpdate, db: Session = Depends(get_db), _=Depends(get_current_user)):
    item = db.get(Appointment, appointment_id)
    if not item: raise HTTPException(status_code=404, detail="Appointment not found")
    for key, value in payload.model_dump(exclude_unset=True).items(): setattr(item, key, value)
    try: db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Doctor already has an appointment at this time")
    db.refresh(item); return item
