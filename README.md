# 🧠 AI-Driven Mental Health Chatbot

## 🤖 By Avinash R

### 📌 Overview
Mental health support is often inaccessible due to stigma and lack of resources. My AI-Driven Mental Health Chatbot provides a **safe, private, and intelligent conversational AI** to help users express their emotions and receive **empathetic** and **culturally appropriate** responses. If urgent, the chatbot also provides **Indian mental health helpline numbers**.

---

## 🚀 Features

✅ **Conversational AI** – Understands and responds with compassionate messages.
✅ **Real-Time Chat** – Users can chat freely, just like messaging a friend.
✅ **Smart Response Retrieval** – AI fetches the most relevant responses using **ChromaDB**.
✅ **Privacy-Focused** – No personal data is stored.
✅ **Culturally Adapted** – Provides helpline numbers relevant to India.
✅ **Beautiful & Responsive UI** – Works seamlessly on both **desktop & mobile**.

---

## 🛠️ Tech Stack

🔹 **Backend:** Python, Flask  
🔹 **AI & NLP:** LangChain, Hugging Face Transformers, ChromaDB  
🔹 **Frontend:** HTML, CSS, JavaScript  
🔹 **Database:** Vector database (**ChromaDB**) for storing embeddings

---

## 📂 Project Structure

```
📦 AI-Driven Mental Health Chatbot
│── 📂 static/             # Contains CSS and JavaScript files
│── 📂 templates/          # HTML files
│── 📂 data/               # Folder for PDFs (used for knowledge base)
│── 📂 chroma_db/          # Vector database for responses
│── chatbot.py             # AI chatbot logic (LangChain, embeddings, vector search)
│── app.py                 # Flask backend for API and chatbot interaction
│── requirements.txt       # Python dependencies
│── README.md              # Project documentation
```

---

## ⚡ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/AvinashCoder31/AI_ML_DS_PYTHON.git
cd mental-health-chatbot
```

### 2️⃣ Install Dependencies
Make sure you have **Python 3.8+** installed. Then, install the required packages:
```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Application
```bash
python app.py
```
The chatbot will be accessible at: **http://127.0.0.1:5000**

---

## 🎮 Usage

1️⃣ Open the Web App in your browser.  
2️⃣ **Start a Conversation** – Type your message and press "Send".  
3️⃣ **Receive AI Responses** – The chatbot will respond based on your input.  

---

## 🎨 Frontend UI Design

✅ **Modern, soothing UI** for a comfortable chatting experience.  
✅ **Gradient background** for a relaxing effect.  
✅ **Clean chat bubbles** for easy readability.  
✅ **Optimized for Mobile & Desktop.**

---

## 🧩 How It Works (AI & Backend)

🔹 **Embeddings Generation:** AI converts input text into numerical vectors using Hugging Face Transformers.  
🔹 **Response Retrieval:** ChromaDB stores embeddings and finds the most relevant response.  
🔹 **Flask Backend:** Routes messages between frontend & AI model.  
🔹 **Predefined Context & Prompt Engineering** ensures meaningful responses.  
🔹 **Cultural Adaptation:** The chatbot provides **Indian-specific helpline numbers** if distress is detected.

---

## 🌍 Future Enhancements

🔹 **Multilingual Support** – Expand accessibility to regional languages.  
🔹 **Sentiment Analysis** – Detect high-stress messages.  
🔹 **Voice Support** – Allow users to speak instead of typing.  
🔹 **Personalized Responses** – Improve engagement over time.

---

## ⭐ Show Some Love!
If you like this project, **give it a star ⭐ on GitHub!** ❤️
