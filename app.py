import streamlit as st
from components.sidebar import render_sidebar
from components.chat_interface import render_chat
from config import CLINIC_NAME


def main():
    st.set_page_config(
        page_title=f"{CLINIC_NAME} - Appointment Assistant",
        page_icon="🏥",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Professional Light Theme CSS
    st.markdown("""
        <style>
        /* ── Global ── */
        .stApp {
            background-color: #FFFFFF;
        }

        /* ── Sidebar ── */
        [data-testid="stSidebar"] {
            background-color: #F8FAFC;
            border-right: 1px solid #E2E8F0;
        }
        [data-testid="stSidebar"] * {
            color: #1E293B !important;
        }
        [data-testid="stSidebar"] .stExpander {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 8px;
        }
        [data-testid="stSidebar"] hr {
            border-color: #E2E8F0;
        }

        /* ── Chat Messages ── */
        [data-testid="stChatMessage"] {
            border-radius: 12px;
            padding: 14px 18px;
            margin-bottom: 10px;
            border: 1px solid #F1F5F9;
        }

        /* ── Chat Input ── */
        .stChatInputContainer {
            border-top: 1px solid #E2E8F0;
        }
        .stChatInputContainer textarea {
            background-color: #F8FAFC !important;
            border: 1px solid #CBD5E1 !important;
            border-radius: 10px !important;
            color: #1E293B !important;
        }

        /* ── Buttons ── */
        .stButton > button {
            border-radius: 8px;
            font-weight: 500;
            transition: all 0.2s ease;
        }
        .stButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 2px 8px rgba(37, 99, 235, 0.2);
        }

        /* ── Expander Fix ── */
        .streamlit-expanderHeader {
            font-size: 14px !important;
            font-weight: 500 !important;
            color: #334155 !important;
        }

        /* ── Header ── */
        .clinic-header {
            text-align: center;
            padding: 10px 0 0 0;
        }
        .clinic-header h1 {
            color: #1E293B;
            font-size: 2.2rem;
            font-weight: 700;
            margin-bottom: 2px;
        }
        .clinic-subtitle {
            text-align: center;
            color: #64748B;
            font-size: 14px;
            margin-bottom: 20px;
            font-weight: 400;
        }

        /* ── Scrollbar ── */
        ::-webkit-scrollbar {
            width: 6px;
        }
        ::-webkit-scrollbar-track {
            background: #F1F5F9;
        }
        ::-webkit-scrollbar-thumb {
            background: #CBD5E1;
            border-radius: 3px;
        }
        </style>
    """, unsafe_allow_html=True)

    # Header
    st.markdown(
        f"""
        <div class="clinic-header">
            <h1>🏥 {CLINIC_NAME}</h1>
        </div>
        <p class="clinic-subtitle">AI-Powered Appointment Assistant — Powered by Llama 3 via Groq</p>
        """,
        unsafe_allow_html=True
    )

    # Render components
    render_sidebar()
    render_chat()


if __name__ == "__main__":
    main()