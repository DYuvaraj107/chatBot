
import streamlit as st
import google.generativeai as genai

# --- CONFIGURATION ---
st.set_page_config(page_title="My Free Chatbot", page_icon="🤖")
st.title("🤖 My Free Chatbot (Gemini Powered)")

# --- API SETUP ---
GOOGLE_API_KEY = st.secrets["GOOGLE_API_KEY"]

try:
    genai.configure(api_key=GOOGLE_API_KEY)
    model = genai.GenerativeModel('gemini-2.5-flash')
except Exception as e:
    st.error(f"Error configuring API: {e}")

# --- MEMORY ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- DISPLAY HISTORY ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- CHAT LOGIC ---
if prompt := st.chat_input("What's up?"):
    # 1. Show user message
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 2. Build history for Gemini
    chat_history = []
    for msg in st.session_state.messages:
        role = "user" if msg["role"] == "user" else "model"
        chat_history.append({"role": role, "parts": [msg["content"]]})

    # 3. Generate Answer
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        
        try:
            # Send the whole history to maintain context
            response = model.generate_content(chat_history)
            response_text = response.text
            response_placeholder.markdown(response_text)
            
            # 4. Save assistant response
            st.session_state.messages.append({"role": "assistant", "content": response_text})
        except Exception as e:
            st.error(f"Error: {e}")