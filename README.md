# 🤖 Smart Bot AI Assistant — Groq + Streamlit Chatbot

An AI-powered chatbot built with **Streamlit** and **Groq**, delivering fast and intelligent responses using the **LLaMA 3.3 70B** large language model.

---

## 📁 Project Structure

```
Smart-Bot-AI-Assistant/
├── app.py               ← Main Streamlit app (UI + Groq API integration)
├── main.py              ← Entry point / utility script
├── requirements.txt     ← Python dependencies
├── pyproject.toml       ← Project metadata & build config
├── .env                 ← Environment variables (API key) — NOT committed
├── .gitignore           ← Ignores .env, __pycache__, etc.
├── .python-version      ← Python version pin (for pyenv)
└── steps.txt            ← Setup notes & reference steps
```

---

## 🚀 HOW TO RUN

### Step 1: Install Python
Make sure Python 3.8+ is installed.
Download from: https://www.python.org/downloads/

### Step 2: Get a Free Groq API Key
Sign up at: https://console.groq.com
Copy your API key from the dashboard.

### Step 3: Set up your `.env` file
Create a `.env` file in the project root and add:
```
GROQ_API_KEY=your_groq_api_key_here
```

### Step 4: Install Dependencies
Open terminal / command prompt in the project folder and run:
```bash
pip install -r requirements.txt
```

### Step 5: Run the app
```bash
streamlit run app.py
```

### Step 6: Open in browser
Streamlit will automatically open the app, or visit:
```
http://localhost:8501
```

---

## 🔑 ENVIRONMENT VARIABLES

| Variable | Description |
|----------|-------------|
| `GROQ_API_KEY` | Your API key from https://console.groq.com |

> ⚠️ Never commit your `.env` file. It is already listed in `.gitignore`.

---

## 💬 CHATBOT FEATURES

| Feature | Description |
|---------|-------------|
| Text Input | Simple text box to type any question or query |
| Instant Response | Powered by Groq's ultra-fast LLM inference |
| LLaMA 3.3 70B | State-of-the-art open model for intelligent answers |
| Temperature Control | Set to `0.7` for balanced creativity & accuracy |
| Token Limit | Up to `1024` tokens per response |
| Clean UI | Minimal Streamlit interface — no clutter |

---

## 🧠 AI MODEL

| Setting | Value |
|---------|-------|
| **Provider** | Groq |
| **Model** | `llama-3.3-70b-versatile` |
| **Temperature** | `0.7` |
| **Max Tokens** | `1024` |

Groq's inference engine delivers **extremely low-latency** responses, making conversations feel near-instant compared to traditional LLM APIs.

---

## 🛠️ Tech Stack

- **Frontend / UI**: Streamlit
- **AI Backend**: Groq Cloud API
- **LLM**: Meta LLaMA 3.3 70B Versatile
- **Environment Management**: python-dotenv
- **Language**: Python 3.8+

No GPU required — all inference runs on Groq's cloud!

---

## 📦 Dependencies

```
streamlit
python-dotenv
groq
```

Install all at once:
```bash
pip install -r requirements.txt
```

---

## 📸 How It Works

```
User types a question
        ↓
Streamlit captures input on button click
        ↓
Query sent to Groq API (llama-3.3-70b-versatile)
        ↓
Response streamed back & displayed in UI
```

---

## ⚡ Why Groq?

Groq offers one of the fastest LLM inference speeds available, powered by their custom **LPU (Language Processing Unit)** hardware. This makes Smart Bot feel snappy and responsive compared to alternatives.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
