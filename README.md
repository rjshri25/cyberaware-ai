# 🛡️ CyberAware AI

**Learn. Identify. Protect.**

CyberAware AI is an LLM-powered cybersecurity awareness chatbot that helps users understand common cyber threats and learn practical ways to stay safe online.

It uses the Groq API to generate easy-to-understand cybersecurity explanations based on user questions and selected topics.

## ✨ Features

- **Cybersecurity Q&A:** Ask questions about online safety and cybersecurity.
- **Phishing Awareness:** Learn how to recognise suspicious emails and messages.
- **Password Security:** Understand password protection, hashing, salting and MFA.
- **Social Engineering Awareness:** Learn about common manipulation techniques used by attackers.
- **Online Safety Guidance:** Get practical recommendations for protecting personal information.
- **Structured AI Responses:** Answers are organised into explanations, potential risks, safety recommendations and key takeaways.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web interface |
| Groq API | LLM integration |
| GPT-OSS 20B | Language model |
| python-dotenv | Environment variable management |

## 🧠 How It Works

1. The user selects a cybersecurity topic.
2. The user enters a question.
3. The application sends the topic and question to the Groq API.
4. A system prompt guides the LLM to respond as a cybersecurity awareness educator.
5. The chatbot displays a structured explanation with practical safety recommendations.

### Prompt Engineering

The system prompt defines the chatbot's role and response guidelines.

It instructs the model to:
- Explain cybersecurity concepts in simple language.
- Identify potential security risks.
- Recommend practical preventive measures.
- Avoid requesting sensitive information such as passwords and OTPs.
- Communicate uncertainty instead of making unsupported security claims.
- Avoid providing instructions for credential theft or unauthorised access.

## 📂 Project Structure

```text
cyberaware-ai/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env  (not committed)
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/rjshri25/cyberaware-ai.git
cd cyberaware-ai
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get an API key from [Groq Console](https://console.groq.com/).

Never commit your API key to GitHub.

### 5. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🚀 Future Improvements

- Interactive cybersecurity awareness quizzes.
- More scenario-based phishing awareness exercises.
- Response quality and consistency evaluation.
- Conversation history.

## 👩‍💻 Author

**Rajashri Savata Mali**

- LinkedIn: [Rajashri Mali](https://www.linkedin.com/in/rajashri-mali-7ab7132a3/)

---

*Built to make cybersecurity awareness more accessible through Generative AI.*
