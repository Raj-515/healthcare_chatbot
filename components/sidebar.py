import streamlit as st
from utils.data_manager import load_doctors, load_appointments
from config import CLINIC_NAME, CLINIC_ADDRESS, CLINIC_PHONE, CLINIC_HOURS


def render_sidebar():
    """Render the sidebar with clinic info, doctor list, and recent appointments."""
    with st.sidebar:

        # ── Clinic Header ──
        st.markdown(
            f"""
            <div style="text-align: center; padding: 8px 0 4px 0;">
                <span style="font-size: 2.2rem;">🏥</span>
                <h2 style="margin: 4px 0 0 0; color: #1E293B; font-weight: 700; font-size: 1.3rem;">
                    {CLINIC_NAME}
                </h2>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.markdown("---")

        # ── Clinic Info Card ──
        st.markdown(
            """
            <div style="background-color: #EFF6FF; padding: 14px 16px; border-radius: 10px;
                        border: 1px solid #BFDBFE; margin-bottom: 10px;">
                <p style="color: #2563EB; font-weight: 600; font-size: 14px; margin-bottom: 10px;">
                    📍 Clinic Information
                </p>
                <p style="color: #334155; font-size: 13px; margin: 5px 0; line-height: 1.5;">
                    <strong style="color: #1E293B;">Address:</strong> {address}
                </p>
                <p style="color: #334155; font-size: 13px; margin: 5px 0; line-height: 1.5;">
                    <strong style="color: #1E293B;">Phone:</strong> {phone}
                </p>
                <p style="color: #334155; font-size: 13px; margin: 5px 0; line-height: 1.5;">
                    <strong style="color: #1E293B;">Hours:</strong> {hours}
                </p>
            </div>
            """.format(address=CLINIC_ADDRESS, phone=CLINIC_PHONE, hours=CLINIC_HOURS),
            unsafe_allow_html=True
        )
        st.markdown("---")

        # ── Doctors Section ──
        st.markdown(
            '<p style="color: #2563EB; font-weight: 600; font-size: 14px; margin-bottom: 6px;">'
            '👨‍⚕️ Our Doctors</p>',
            unsafe_allow_html=True
        )

        doctors = load_doctors()
        for doc in doctors:
            with st.expander(f"🩺 {doc['name']} — {doc['specialization']}"):
                st.markdown(
                    f"""
                    <div style="font-size: 13px; color: #475569; line-height: 1.9;">
                        <p style="margin: 2px 0;"><strong style="color: #1E293B;">🧑‍⚕️ Experience:</strong> {doc['experience_years']} years</p>
                        <p style="margin: 2px 0;"><strong style="color: #1E293B;">📅 Available:</strong> {', '.join(doc['available_days'])}</p>
                        <p style="margin: 2px 0;"><strong style="color: #1E293B;">🕐 Slots:</strong> {', '.join(doc['available_slots'])}</p>
                        <p style="margin: 2px 0;"><strong style="color: #1E293B;">💰 Fee:</strong> £{doc['consultation_fee']}</p>
                        <p style="margin: 2px 0;"><strong style="color: #1E293B;">⭐ Rating:</strong> {doc['rating']} / 5.0</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        st.markdown("---")

        # ── Recent Appointments Section ──
        st.markdown(
            '<p style="color: #2563EB; font-weight: 600; font-size: 14px; margin-bottom: 6px;">'
            '📋 Recent Appointments</p>',
            unsafe_allow_html=True
        )

        appointments = load_appointments()
        confirmed = [a for a in appointments if a["status"] == "Confirmed"]

        if confirmed:
            for apt in confirmed[-5:]:
                doctor_short = apt['doctor_name'].replace('Dr. ', '')
                st.markdown(
                    f"""
                    <div style="background-color: #F0FDF4; padding: 10px 12px; border-radius: 8px;
                                border-left: 3px solid #22C55E; margin-bottom: 8px;">
                        <p style="color: #1E293B; font-weight: 600; font-size: 13px; margin: 0 0 3px 0;">
                            🆔 {apt['appointment_id']} — {apt['patient_name']}
                        </p>
                        <p style="color: #64748B; font-size: 12px; margin: 0;">
                            Dr. {doctor_short} &nbsp;|&nbsp; {apt['date']} at {apt['time_slot']}
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
        else:
            st.markdown(
                """
                <div style="background-color: #F8FAFC; padding: 12px 14px; border-radius: 8px;
                            border: 1px solid #E2E8F0; text-align: center;">
                    <p style="color: #94A3B8; font-size: 13px; margin: 0;">
                        No confirmed appointments yet.
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("---")

        # ── Clear Chat Button ──
        if st.button("🗑️ Clear Chat", use_container_width=True, type="primary"):
            st.session_state.messages = []
            st.rerun()

        # ── Footer ──
        st.markdown(
            """
            <div style="text-align: center; padding-top: 8px;">
                <p style="color: #94A3B8; font-size: 11px; margin: 0;">
                    Powered by Llama 3 via Groq
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )