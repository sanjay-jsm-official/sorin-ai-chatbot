# 🤖 Sorin AI Chatbot

Sorin AI is a modern, AI-powered conversational chatbot built using Python, FastAPI, and Google's Gemini API.

It features a responsive, modern chat interface designed to provide an interactive AI assistant experience.

## ✨ Features

- AI-powered conversations
- Google Gemini API integration
- Modern and responsive chat interface
- Conversation history
- Quick action buttons
- Environment-based API key configuration
- FastAPI backend

## 🛠️ Technology Stack

- Python
- FastAPI
- Google Gemini API
- HTML5
- CSS3
- JavaScript
- Jinja2
- Uvicorn

## 📂 Project Structure

```text
sorin-ai-chatbot/
├── app/
│   └── services/
│       └── gemini_client.py
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── chat.js
├── templates/
│   └── chat.html
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/sorin-ai-chatbot.git
cd sorin-ai-chatbot
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

Linux/macOS:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API

Create a `.env` file in the root directory.

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

### 6. Start the application

```bash
python -m uvicorn main:app --reload
```

### 7. Open the chatbot

Visit:

http://127.0.0.1:8000

## 🔒 Security

- Never commit your API key to GitHub.
- Keep your `.env` file private.
- Use environment variables for sensitive configuration.

## 🔮 Future Improvements

- Persistent conversation history
- User authentication
- Dark mode
- Voice input
- File and PDF uploads
- Multiple AI model support
- Markdown response rendering

## 👨‍💻 Developer

Developed by Sanjay Goyal.

## 📄 License

This project is available under the MIT License.

## 📸 Application Screenshots


### Chatbot Screen
![Resume Upload](screenshots/Sorin-AI-Chatbot.png)
---

⭐ If you like this project, consider giving it a star!
