import json
import os
import random
import string
from datetime import datetime


DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
DOCTORS_FILE = os.path.join(DATA_DIR, "doctors.json")
APPOINTMENTS_FILE = os.path.join(DATA_DIR, "appointments.json")


def load_doctors():
    """Load all doctors from the JSON file."""
    with open(DOCTORS_FILE, "r") as f:
        data = json.load(f)
    return data["doctors"]


def load_appointments():
    """Load all appointments from the JSON file."""
    with open(APPOINTMENTS_FILE, "r") as f:
        data = json.load(f)
    return data["appointments"]


def save_appointments(appointments):
    """Save the appointments list back to the JSON file."""
    with open(APPOINTMENTS_FILE, "w") as f:
        json.dump({"appointments": appointments}, f, indent=2)


def generate_appointment_id():
    """Generate a unique appointment ID."""
    random_part = ''.join(random.choices(string.digits, k=4))
    return f"APT{random_part}"


def get_doctors_summary():
    """Return a formatted string summary of all doctors for the LLM context."""
    doctors = load_doctors()
    summary_lines = []
    for doc in doctors:
        summary_lines.append(
            f"- **{doc['name']}** (ID: {doc['id']})\n"
            f"  Specialisation: {doc['specialization']}\n"
            f"  Experience: {doc['experience_years']} years\n"
            f"  Available Days: {', '.join(doc['available_days'])}\n"
            f"  Time Slots: {', '.join(doc['available_slots'])}\n"
            f"  Fee: £{doc['consultation_fee']}\n"
            f"  Rating: {doc['rating']}/5.0"
        )
    return "\n\n".join(summary_lines)


def get_appointments_summary():
    """Return a formatted string summary of all appointments for the LLM context."""
    appointments = load_appointments()
    if not appointments:
        return "No appointments currently booked."
    summary_lines = []
    for apt in appointments:
        summary_lines.append(
            f"- Appointment ID: {apt['appointment_id']}\n"
            f"  Patient: {apt['patient_name']} (Phone: {apt['patient_phone']})\n"
            f"  Doctor: {apt['doctor_name']} ({apt['specialization']})\n"
            f"  Date: {apt['date']} | Time: {apt['time_slot']}\n"
            f"  Reason: {apt['reason']}\n"
            f"  Status: {apt['status']}"
        )
    return "\n\n".join(summary_lines)


def book_appointment(patient_name, patient_phone, doctor_id, date, time_slot, reason):
    """Book a new appointment and save it."""
    doctors = load_doctors()
    doctor = next((d for d in doctors if d["id"] == doctor_id), None)
    if not doctor:
        return None, "Doctor not found."

    appointments = load_appointments()
    # Check for slot conflict
    for apt in appointments:
        if (apt["doctor_id"] == doctor_id and apt["date"] == date
                and apt["time_slot"] == time_slot and apt["status"] == "Confirmed"):
            return None, "This time slot is already booked for the selected doctor."

    appointment_id = generate_appointment_id()
    new_appointment = {
        "appointment_id": appointment_id,
        "patient_name": patient_name,
        "patient_phone": patient_phone,
        "doctor_id": doctor_id,
        "doctor_name": doctor["name"],
        "specialization": doctor["specialization"],
        "date": date,
        "time_slot": time_slot,
        "reason": reason,
        "status": "Confirmed"
    }
    appointments.append(new_appointment)
    save_appointments(appointments)
    return new_appointment, "Appointment booked successfully!"


def cancel_appointment(appointment_id):
    """Cancel an appointment by its ID."""
    appointments = load_appointments()
    for apt in appointments:
        if apt["appointment_id"] == appointment_id:
            if apt["status"] == "Cancelled":
                return False, "This appointment is already cancelled."
            apt["status"] = "Cancelled"
            save_appointments(appointments)
            return True, "Appointment cancelled successfully."
    return False, "Appointment ID not found."


def search_appointments(phone=None, appointment_id=None):
    """Search appointments by phone number or appointment ID."""
    appointments = load_appointments()
    results = []
    for apt in appointments:
        if phone and apt["patient_phone"] == phone:
            results.append(apt)
        elif appointment_id and apt["appointment_id"] == appointment_id:
            results.append(apt)
    return results