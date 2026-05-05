import streamlit as st
import google.generativeai as genai
import os
import time
from dotenv import load_dotenv

# 1. INITIAL CONFIGURATION
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

# Page Config
st.set_page_config(
    page_title="Sovereign Bot",
    page_icon="👑",
    layout="centered"
)

# 2. PREMIUM UI STYLING (Custom CSS)
st.markdown("""
    <style>
    /* Main Background */
    .stApp {
        background-color: #050505;
        color: #e0e0e0;
    }
    /* Header Styling */
    .main-title {
        font-size: 3rem;
        font-weight: 800;
        text-align: center;
        background: -webkit-linear-gradient(#fff, #777);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0px;
    }
    .subtitle {
        text-align: center;
        color: #888;
        font-size: 1rem;
        margin-bottom: 2rem;
    }
    /* Chat Message Bubbles */
    .stChatMessage {
        background-color: #111111 !important;
        border: 1px solid #333 !important;
        border-radius: 15px !important;
        padding: 10px !important;
        margin-bottom: 10px !important;
    }
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

# 3. AI ENGINE SETUP
model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction="You are Sovereign Bot, a highly intelligent, empathetic, and sophisticated AI assistant. You remember names and context. If a user says they are sad, be comforting; if happy, be encouraging. Use the user's name often once they provide it."
)

# Initialize Session State
if "chat" not in st.session_state:
    st.session_state.chat = model.start_chat(history=[])
    st.session_state.messages = []

# 4. SIDEBAR (The Control Panel)
with st.sidebar:
    st.title("👑 SOVEREIGN CORE")
    st.markdown("---")
    st.write("**Model:** Gemini 1.5 Flash")
    st.write("**Latency:** Optimized")
    st.write("**Status:** Online")
    st.markdown("---")
    if st.button("Clear Memory & Reset"):
        st.session_state.chat = model.start_chat(history=[])
        st.session_state.messages = []
        st.rerun()

# 5. MAIN INTERFACE
st.markdown('<p class="main-title">SOVEREIGN BOT</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">The Pinnacle of Artificial Intelligence</p>', unsafe_allow_html=True)

# Display Conversation History
for message in st.session_state.messages:
    avatar = "👤" if message["role"] == "user" else "👑"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# 6. CHAT LOGIC (The Action)
if prompt := st.chat_input("Command your AI..."):
    # Add User Message to History
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    # Generate AI Response
    with st.chat_message("assistant", avatar="👑"):
        response_placeholder = st.empty()
        full_response = ""
        
        try:
            # Send message to Gemini with persistent history
            response = st.session_state.chat.send_message(prompt, stream=True)
            
            for chunk in response:
                full_response += chunk.text
                # Create a typewriter/streaming effect
                response_placeholder.markdown(full_response + "▌")
                time.sleep(0.01) # Smooth streaming
                
            response_placeholder.markdown(full_response)
            
        except Exception as e:
            st.error(f"Sovereign Core Error: {e}")
            full_response = "I have encountered an error in my neural pathways. Please check your API connection."

    # Save Assistant Response to History
    st.session_state.messages.append({"role": "assistant", "content": full_response})