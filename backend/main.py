from fastapi import FastAPI, Query
from pydantic import BaseModel
from datetime import datetime, timedelta
import json
import os

app = FastAPI(title="Mock Calendly API")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BOOKING_FILE = os.path.join(BASE_DIR, "data", "bookings.json")
appointment_types = {
    "Consultation": 30,
    "Follow-up": 15,
    "Therapy": 45
}

def load_bookings():
    if os.path.exists(BOOKING_FILE):
        with open(BOOKING_FILE, "r") as f:
            return json.load(f)
    return {}

def save_bookings(data):
    with open(BOOKING_FILE, "w") as f:
        json.dump(data, f, indent=4)

booked_slots = load_bookings()
@app.get("/api/calendly/availability")
def get_availability(date: str = Query(...), appointment_type: str = Query(...)):
    if appointment_type not in appointment_types:
        return {"error": "Invalid appointment type"}

    start_time = datetime.strptime(date + " 09:00", "%Y-%m-%d %H:%M")
    end_time = datetime.strptime(date + " 17:00", "%Y-%m-%d %H:%M")
    duration = appointment_types[appointment_type]

    available_slots = []
    while start_time < end_time:
        slot_str = start_time.strftime("%H:%M")
        if slot_str not in booked_slots.get(date, []):
            available_slots.append(slot_str)
        start_time += timedelta(minutes=duration)

    if not available_slots:
        return {
            "date": date,
            "appointment_type": appointment_type,
            "message": "No availability for this date",
            "available_slots": []
        }

    return {
        "date": date,
        "appointment_type": appointment_type,
        "available_slots": available_slots
    }
class BookingRequest(BaseModel):
    date: str
    time: str
    appointment_type: str
    patient_name: str

@app.post("/api/calendly/book")
def book_slot(request: BookingRequest):
    if request.appointment_type not in appointment_types:
        return {"error": "Invalid appointment type"}

    if request.date not in booked_slots:
        booked_slots[request.date] = []

    if request.time in booked_slots[request.date]:
        return {"error": "Slot already booked"}

    booked_slots[request.date].append(request.time)
    save_bookings(booked_slots)  

    return {
        "status": "success",
        "message": f"Booking confirmed for {request.patient_name} at {request.time} on {request.date}."
    }
