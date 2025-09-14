from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from sheets_service import append_attendance_row, append_user_row, get_user_by_name
from location_utils import is_within_office
import uuid

app = FastAPI(title="Attendance API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class RegisterUser(BaseModel):
    name: str

class LoginUser(BaseModel):
    name: str

class AttendanceIn(BaseModel):
    user_id: str
    latitude: float
    longitude: float
    action: str  # "check_in" or "check_out"

@app.post("/register")
def register_user(payload: RegisterUser):
    existing_user = get_user_by_name(payload.name)
    if existing_user:
        return {"status": "failed", "message": "User already exists", "user_id": existing_user['user_id']}
    
    user_id = str(uuid.uuid4())
    append_user_row(user_id, payload.name)
    return {"status": "success", "user_id": user_id, "name": payload.name}

@app.post("/login")
def login_user(payload: LoginUser):
    user = get_user_by_name(payload.name)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"status": "success", "user_id": user['user_id'], "name": user['name']}

@app.post("/mark-attendance")
def mark_attendance(payload: AttendanceIn):
    within, distance = is_within_office(payload.latitude, payload.longitude)
    if not within:
        append_attendance_row(payload.user_id, payload.action, f"Outside ({int(distance)}m)", payload.latitude, payload.longitude)
        raise HTTPException(status_code=400, detail=f"Outside allowed location. Distance: {int(distance)} meters")
    
    status = "Check In" if payload.action == "check_in" else "Check Out"
    append_attendance_row(payload.user_id, payload.action, status, payload.latitude, payload.longitude)
    return {"status": "success", "message": f"{status} marked successfully"}

@app.get("/ping")
def ping():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(debug=True)
