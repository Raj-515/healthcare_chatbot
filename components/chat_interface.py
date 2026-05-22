import streamlit as st
import json
import re
from utils.groq_client import get_chat_response
from utils.data_manager import book_appointment, cancel_appointment


def process_actions(response_text):
    """
    Parse the LLM response for action tags and execute data operations.
    Returns the cleaned response text and any action result message.
    """
    action_result = None

    # Check for BOOK action
    if "[ACTION: BOOK]" in response_text:
        json_match = re.search(r'```json\s*(\{.*?\})\s*```', response_text, re.DOTALL)
        if json_match:
            try:
                booking_data = json.loads(json_match.group(1))
                appointment, message = book_appointment(
                    patient_name=booking_data["patient_name"],
                    patient_phone=booking_data["patient_phone"],
                    doctor_id=booking_data["doctor_id"],
                    date=booking_data["date"],
                    time_slot=booking_data["time_slot"],
                    reason=booking_data["reason"]
                )
                if appointment:
                    action_result = (
                        f"✅ **Appointment Booked Successfully!**\n\n"
                        f"- **Appointment ID:** {appointment['appointment_id']}\n"
                        f"- **Patient:** {appointment['patient_name']}\n"
                        f"- **Doctor:** {appointment['doctor_name']} ({appointment['specialization']})\n"
                        f"- **Date:** {appointment['date']}\n"
                        f"- **Time:** {appointment['time_slot']}\n"
                        f"- **Reason:** {appointment['reason']}\n\n"
                        f"Please save your Appointment ID for future reference."
                    )
                else:
                    action_result = f"❌ **Booking Failed:** {message}"
            except (json.JSONDecodeError, KeyError) as e:
                action_result = f"❌ **Error processing booking:** {str(e)}"

        # Clean the action tags and JSON from the display response
        response_text = response_text.replace("[ACTION: BOOK]", "").strip()
        response_text = re.sub(r'```json\s*\{.*?\}\s*```', '', response_text, flags=re.DOTALL).strip()

    # Check for CANCEL action
    cancel_match = re.search(r'\[ACTION: CANCEL\]\s*(APT\w+)', response_text)
    if cancel_match:
        appointment_id = cancel_match.group(1)
        success, message = cancel_appointment(appointment_id)
        if success:
            action_result = f"✅ **{message}** (ID: {appointment_id})"
        else:
            action_result = f"❌ **{message}**"
        response_text = re.sub(r'\[ACTION: CANCEL\]\s*APT\w+', '', response_text).strip()

    return response_text, action_result


def render_chat():
    """Render the chat interface and handle message flow."""

    # Initialize session state for messages
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"], avatar="🧑" if message["role"] == "user" else "🤖"):
            st.markdown(message["content"])

    # Welcome message
    if not st.session_state.messages:
        with st.chat_message("assistant", avatar="🤖"):
            welcome = (
                "Hello! 👋 Welcome to **MedCare Health Clinic**.\n\n"
                "I'm your appointment assistant. I can help you with:\n\n"
                "- 📅 **Book** a new appointment\n"
                "- 👨‍⚕️ **View** available doctors and their schedules\n"
                "- 🔍 **Check** your appointment status\n"
                "- ❌ **Cancel** an existing appointment\n"
                "- ℹ️ **Clinic** information and directions\n\n"
                "How can I help you today?"
            )
            st.markdown(welcome)
            st.session_state.messages.append({"role": "assistant", "content": welcome})

    # Chat input
    if prompt := st.chat_input("Type your message here..."):
        # Display user message
        with st.chat_message("user", avatar="🧑"):
            st.markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Build message list for the API (only role and content)
        api_messages = [
            {"role": m["role"], "content": m["content"]}
            for m in st.session_state.messages
        ]

        # Get LLM response
        with st.chat_message("assistant", avatar="🤖"):
            with st.spinner("Thinking..."):
                raw_response = get_chat_response(api_messages)
                cleaned_response, action_result = process_actions(raw_response)

                # Display the conversational response
                if cleaned_response:
                    st.markdown(cleaned_response)

                # Display action result if any operation was performed
                if action_result:
                    st.markdown("---")
                    st.markdown(action_result)

        # Store the final displayed content
        final_content = cleaned_response
        if action_result:
            final_content += f"\n\n---\n\n{action_result}"
        st.session_state.messages.append({"role": "assistant", "content": final_content})