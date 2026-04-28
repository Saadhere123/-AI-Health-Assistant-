🏥 AI Health Assistant

A Streamlit-based AI Health Chatbot built using OpenRouter API + LLaMA 3 model, designed with a ChatGPT-like dark UI, conversation memory, and clean user experience.

🚀 Live Features
💬 ChatGPT-style UI (dark theme)
🧑 Blue user chat bubbles
🤖 Dark AI response bubbles
🧠 Conversation memory (session-based)
⚡ Fast AI responses using OpenRouter API
🏥 Health-focused assistant (educational only)
📱 Clean, responsive Streamlit interface
🖼️ UI Preview
🧑 You: What causes sore throat?
🤖 AI: Sore throat is usually caused by viral infections, bacteria, or irritation...
🛠️ Tech Stack
Python 🐍
Streamlit 🎈
OpenRouter API 🤖
LLaMA 3 Model 🧠
HTML/CSS (for UI styling)
📦 Installation Guide
1️⃣ Clone Repository
git clone https://github.com/your-username/ai-health-assistant.git
cd ai-health-assistant
2️⃣ Install Dependencies
pip install -r requirements.txt
3️⃣ Setup Environment Variables

Create a .env file in root directory:

OPENROUTER_API_KEY=your_api_key_here
4️⃣ Run the App
streamlit run main.py
🔑 API Setup (OpenRouter)
Go to 👉 https://openrouter.ai/
Create account
Generate API Key
Add key in .env file
📁 Project Structure
ai-health-assistant/
│
├── main.py
├── .env
├── requirements.txt
└── README.md
💡 Features Explained
🧠 AI Chatbot

Uses LLaMA 3 model via OpenRouter API to generate intelligent health-related responses.

🎨 ChatGPT UI Clone

Custom CSS-based dark theme UI with:

User bubbles (blue)
AI bubbles (dark gray)
Centered title
💾 Memory System

Stores conversation in st.session_state for continuous chat flow.

⚠️ Disclaimer

This chatbot is for educational purposes only.
It is not a medical professional and should not be used for diagnosis or treatment.

🚀 Future Improvements
🎤 Voice assistant (speech-to-text)
🔊 AI voice responses (text-to-speech)
💾 Save chat history in database
🌐 Deploy on Streamlit Cloud / HuggingFace
🔐 User login system
👨‍💻 Author

Saad Khan
AI / ML & Data Analytics Enthusiast
Python | Power BI | Machine Learning
