import logging
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import or_
from sqlalchemy.orm import Session
from app.api.deps import get_current_user, require_admin
from app.core.database import get_db
from app.models.patient import Patient
from app.schemas.patient import PatientCreate, PatientRead, PatientUpdate

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/", response_model=PatientRead, status_code=201)
def create_patient(payload: PatientCreate, db: Session = Depends(get_db), _=Depends(get_current_user)):
    if db.query(Patient).filter(Patient.medical_record_number == payload.medical_record_number).first():
        raise HTTPException(status_code=409, detail="Medical record number already exists")
    if payload.email and db.query(Patient).filter(Patient.email == payload.email).first():
        raise HTTPException(status_code=409, detail="Email already exists")
    item = Patient(**payload.model_dump())
    db.add(item); db.commit(); db.refresh(item)
    logger.info("patient_created id=%s", item.id)
    return item

@router.get("/", response_model=list[PatientRead])
def list_patients(search: str | None = None, status: str | None = Query(None, pattern="^(active|inactive|on_hold)$"),
                  limit: int = Query(50, ge=1, le=100), offset: int = Query(0, ge=0),
                  db: Session = Depends(get_db), _=Depends(get_current_user)):
    q = db.query(Patient)
    if search:
        term = f"%{search}%"
        q = q.filter(or_(Patient.first_name.ilike(term), Patient.last_name.ilike(term), Patient.medical_record_number.ilike(term)))
    if status:
        q = q.filter(Patient.status == status)
    return q.order_by(Patient.id.desc()).offset(offset).limit(limit).all()

@router.get("/{patient_id}", response_model=PatientRead)
def get_patient(patient_id: int, db: Session = Depends(get_db), _=Depends(get_current_user)):
    item = db.get(Patient, patient_id)
    if not item: raise HTTPException(status_code=404, detail="Patient not found")
    return item

@router.patch("/{patient_id}", response_model=PatientRead)
def update_patient(patient_id: int, payload: PatientUpdate, db: Session = Depends(get_db), _=Depends(get_current_user)):
    item = db.get(Patient, patient_id)
    if not item: raise HTTPException(status_code=404, detail="Patient not found")
    changes = payload.model_dump(exclude_unset=True)
    if changes.get("status", item.status) == "active" and not changes.get("email", item.email):
        raise HTTPException(status_code=422, detail="Email is required for active patients")
    email = changes.get("email", item.email)
    if email and db.query(Patient).filter(Patient.email == email, Patient.id != patient_id).first():
        raise HTTPException(status_code=409, detail="Email already exists")
    for key, value in changes.items(): setattr(item, key, value)
    db.commit(); db.refresh(item)
    logger.info("patient_updated id=%s", item.id)
    return item

@router.delete("/{patient_id}", status_code=204)
def delete_patient(patient_id: int, db: Session = Depends(get_db), _=Depends(require_admin)):
    item = db.get(Patient, patient_id)
    if not item: raise HTTPException(status_code=404, detail="Patient not found")
    if item.status == "active": raise HTTPException(status_code=409, detail="Deactivate patient before deletion")
    db.delete(item); db.commit()
