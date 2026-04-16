%%writefile app.py
import streamlit as st
from groq import Groq

# Sayfa Ayarları
st.set_page_config(page_title="AC DİX AI", page_icon="🤖")
st.title("🤖 AC DİX")
st.caption("Kurucu: Ahmet Can Deli | Powered by Groq")

# API Anahtarı (Buraya kendi anahtarını yazmalısın)
GROQ_API_KEY = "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"
client = Groq(api_key=GROQ_API_KEY)

# Sohbet geçmişini tutmak için
if "messages" not in st.session_state:
    st.session_state.messages = []

# Eski mesajları ekrana bas
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Kullanıcıdan giriş al
if prompt := st.chat_input("AC DİX'e bir şey sor..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Yapay zeka yanıtı
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "Senin adın AC DİX. Kurucun Ahmet Can Deli. Zeki ve yardımsever bir asistansın."},
                *[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages]
            ],
        )
        full_response = completion.choices[0].message.content
        message_placeholder.markdown(full_response)
    
    st.session_state.messages.append({"role": "assistant", "content": full_response})