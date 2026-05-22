from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL, SYSTEM_PROMPT
from utils.data_manager import get_doctors_summary, get_appointments_summary


def get_groq_client():
    """Initialize and return a Groq client."""
    return Groq(api_key=GROQ_API_KEY)


def build_context_message():
    """Build a dynamic context message with current doctor and appointment data."""
    doctors_info = get_doctors_summary()
    appointments_info = get_appointments_summary()

    context = (
        f"\n\n--- CURRENT DOCTOR DATABASE ---\n{doctors_info}"
        f"\n\n--- CURRENT APPOINTMENTS DATABASE ---\n{appointments_info}"
        f"\n\n--- INSTRUCTIONS FOR DATA OPERATIONS ---\n"
        f"When the user wants to BOOK an appointment, after collecting all required details, "
        f"respond with a confirmation message that includes all details and the text "
        f"'[ACTION: BOOK]' along with a JSON block in this exact format:\n"
        f"```json\n"
        f'{{"patient_name": "...", "patient_phone": "...", "doctor_id": "...", '
        f'"date": "YYYY-MM-DD", "time_slot": "...", "reason": "..."}}\n'
        f"```\n"
        f"When the user wants to CANCEL an appointment, after confirming, respond with "
        f"'[ACTION: CANCEL]' and the appointment ID like:\n"
        f"[ACTION: CANCEL] APT001\n"
        f"Do NOT include these action tags until the user has confirmed all details."
    )
    return context


def get_chat_response(messages):
    """Send messages to Groq and return the assistant response."""
    client = get_groq_client()

    context = build_context_message()
    system_message = {"role": "system", "content": SYSTEM_PROMPT + context}

    full_messages = [system_message] + messages

    chat_completion = client.chat.completions.create(
        messages=full_messages,
        model=GROQ_MODEL,
        temperature=0.6,
        max_tokens=1024,
        top_p=0.9
    )

    return chat_completion.choices[0].message.content