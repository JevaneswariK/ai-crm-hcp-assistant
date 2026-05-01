# 🤖 AI CRM HCP Assistant

## 🚀 Overview

The **AI CRM HCP Assistant** is an intelligent web application that enables pharma sales representatives to log and manage Healthcare Professional (HCP) interactions using natural language.

Instead of manually filling forms, users can simply type interaction details, and the AI automatically extracts and fills structured data fields in real time.

---

## 🎥 Demo Video

👉 https://drive.google.com/file/d/1q8bzAfwdN_OXxOFW9w3HMkpVF7Rlb50R/view?usp=sharing

---

## 🎯 Features

### ✅ AI-Based Interaction Logging

* Enter interaction in plain English
* Example:

```
I met Dr John and discussed insulin. He was very positive.
```

* Automatically fills:

  * HCP Name
  * Interaction Type (Meeting / Call / Visit)
  * Product
  * Sentiment 😊 😐 😞
  * Materials
  * Date & Time

---

### ✅ Smart Form Auto-Fill

* Real-time AI-based field population
* No manual typing required

---

### ✅ Sentiment Detection (Emoji UI)

* Positive → 😊
* Neutral → 😐
* Negative → 😞

---

### ✅ Missing Field Detection

* Identifies incomplete fields

Example:

```
⚠️ Missing fields: materials
```

---

### ✅ AI Suggestions

* Suggests next best follow-up action

Example:

```
💡 Follow up with the doctor next week
```

---

### ✅ Interaction Summary

* Generates concise summaries of interactions

---

### ✅ Interaction History

* Stores previous interactions
* Toggle-based UI (click to view history)
* Displays:

  * HCP Name
  * Interaction Type
  * Product
  * Sentiment
  * Date

---

## 🛠 Tech Stack

### Frontend

* React (Vite)
* Redux Toolkit
* Axios

### Backend

* FastAPI
* Python

### AI Integration

* Groq API (LLaMA 3 Model)

---

## 📂 Project Structure

```
ai-crm-hcp-assistant/
│
├── backend/
│   ├── agent/
│   │   ├── graph.py
│   │   ├── llm.py
│   │   ├── memory.py
│   │   ├── tools.py
│   │
│   ├── main.py
│   ├── requirements.txt
│   ├── .env
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── chat/
│   │   │   ├── form/
│   │   │   ├── history/
│   │   │
│   │   ├── pages/
│   │   ├── redux/
│   │   ├── services/
│   │   ├── styles/
│   │
│   ├── index.html
│   ├── package.json
│
└── README.md
```

---

## ⚙️ Setup Instructions

### 🔹 1. Clone Repository

```
git clone https://github.com/JevaneswariK/ai-crm-hcp-assistant.git
cd ai-crm-hcp-assistant
```

---

### 🔹 2. Backend Setup (FastAPI)

```
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

👉 Backend runs at:
http://127.0.0.1:8000

---

### 🔹 3. Frontend Setup (React)

```
cd frontend
npm install
npm run dev
```

👉 Frontend runs at:
http://localhost:5173

---

## 🔑 Environment Variables

Create a `.env` file inside **backend/**:

```
GROQ_API_KEY=your_api_key_here
```

---

## 🧪 How to Use

1. Open the application
2. Enter:

```
I met Dr John and discussed insulin. He was very positive.
```

3. The AI will:

* Auto-fill form fields
* Detect sentiment 😊
* Set date & time

---

### 🧠 Try These Commands

* Change product to vaccine
* What is missing?
* What should I do next?
* Summarize this interaction

---

## 🌟 Highlights

* AI-powered CRM automation
* Natural language → structured data
* Real-time UI updates
* Emoji-based sentiment system
* Toggle-based history view

---

## 🚧 Future Improvements

* Edit/Delete history
* Search & filters
* Export to CSV/PDF
* User authentication
* Cloud deployment

---

## ✅ Status

✔ Completed
✔ Fully Working
✔ Assignment Ready

---

## 🙌 Acknowledgement

This project demonstrates:

* AI + Web integration
* Natural Language Processing
* Real-world CRM automation

---

## 📬 Contact

For queries or feedback, feel free to connect via GitHub.

