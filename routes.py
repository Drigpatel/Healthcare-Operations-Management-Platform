from fastapi import APIRouter
from app.api.endpoints import auth, patients, directory, appointments, reports

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(patients.router, prefix="/patients", tags=["Patients"])
api_router.include_router(directory.hospitals_router, prefix="/hospitals", tags=["Hospitals"])
api_router.include_router(directory.departments_router, prefix="/departments", tags=["Departments"])
api_router.include_router(directory.doctors_router, prefix="/doctors", tags=["Doctors"])
api_router.include_router(appointments.router, prefix="/appointments", tags=["Appointments"])
api_router.include_router(reports.router, prefix="/reports", tags=["Reporting"])
