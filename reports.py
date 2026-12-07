from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session
from app.api.deps import get_current_user
from app.core.database import get_db
from app.models.patient import Patient
from app.models.doctor import Doctor
from app.models.hospital import Hospital
from app.models.appointment import Appointment

router = APIRouter()

@router.get("/dashboard")
def dashboard(db: Session = Depends(get_db), _=Depends(get_current_user)):
    patients = dict(db.query(Patient.status, func.count(Patient.id)).group_by(Patient.status).all())
    appointments = dict(db.query(Appointment.status, func.count(Appointment.id)).group_by(Appointment.status).all())
    return {
        "patients": {"total": sum(patients.values()), "by_status": patients},
        "appointments": {"total": sum(appointments.values()), "by_status": appointments},
        "doctors": db.query(func.count(Doctor.id)).scalar(),
        "hospitals": db.query(func.count(Hospital.id)).scalar(),
    }
