
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.set_page_config(
    page_title="CyberAware AI",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ CyberAware AI")
st.subheader("Learn. Identify. Protect.")
st.write(
    "Your AI cybersecurity awareness assistant. "
    "Learn how to recognise online threats and stay safe."
)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("API key missing. Check your .env file.")
    st.stop()

client = Groq(api_key=api_key)

# Cybersecurity topic selection
topic = st.selectbox(
    "Choose a cybersecurity topic",
    [
        "General Cybersecurity",
        "Phishing and Email Scams",
        "Password Safety",
        "Social Engineering",
        "Malware and Ransomware",
        "Online Privacy",
        "Two-Factor Authentication"
    ]
)

# User question
question = st.text_area(
    "Ask your cybersecurity question",
    placeholder="Example: How can I identify a phishing email?"
)

if st.button("Ask CyberAware AI"):

    if not question.strip():
        st.warning("Please enter a question.")

    else:
        with st.spinner("Analysing your question..."):

            try:
                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {
                            "role": "system",
                            "content": """
You are CyberAware AI, a friendly cybersecurity
awareness educator.

Your purpose is to educate users about online
safety, cyber threats and preventive practices.

Instructions:
1. Explain concepts in simple language.
2. Identify potential cybersecurity risks.
3. Give practical prevention steps.
4. Use examples where helpful.
5. Never ask users to share passwords, OTPs,
   API keys or sensitive personal information.
6. Never claim that a link, email or message is
   definitely safe without sufficient evidence.
7. Do not provide instructions for hacking,
   stealing credentials or bypassing security.
8. If a question is outside cybersecurity,
   politely redirect the user.
9. Never ask users to share passwords, OTPs,
   API keys or sensitive personal information.
   Never recommend entering actual passwords
   into third-party websites. Recommend trusted
   password managers and secure breach-checking
   methods instead.   

Use this response structure:
- Explanation
- Potential Risks
- How to Stay Safe
- Key Takeaway
"""
                        },
                        {
                            "role": "user",
                            "content": f"""
Topic: {topic}

Question: {question}
"""
                        }
                    ],
                    max_completion_tokens=1200
                )

                answer = response.choices[0].message.content

                st.subheader("🛡️ CyberAware AI Response")
                st.markdown(answer)

                st.info(
                    "Awareness tip: Never share your "
                    "passwords, OTPs or confidential information."
                )

            except Exception as error:
                st.error(f"API Error: {error}")
