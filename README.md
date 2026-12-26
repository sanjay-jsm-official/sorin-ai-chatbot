# 🤖 Sorin AI Chatbot

Sorin AI is a modern AI-powered conversational chatbot built using Python, FastAPI, MySQL and Google's Gemini API.

It provides an interactive AI assistant with user authentication, persistent conversation history and a modern responsive chat interface.

---

## ✨ Features

### AI Chatbot
- AI-powered conversations
- Google Gemini API integration
- Modern and responsive chat interface
- Quick action buttons
- Real-time AI responses
- New Chat functionality

### User Authentication
- User registration
- User login
- User logout
- Password hashing using Argon2
- Session-based authentication
- Automatic redirect to login for unauthenticated users
- Dynamic user name and email display

### Conversation Management
- Persistent conversation history using MySQL
- Recent chats in the sidebar
- Open previous conversations
- Continue existing conversations
- Delete conversations through the API
- Separate conversation history for each user

---

## 🛠️ Technology Stack

### Backend
- Python
- FastAPI
- SQLAlchemy
- Uvicorn
- Google Gemini API

### Frontend
- HTML5
- CSS3
- JavaScript
- Jinja2

### Database
- MySQL
- phpMyAdmin (optional)

### Authentication
- SessionMiddleware
- pwdlib
- Argon2
- itsdangerous

---

## 📂 Project Structure

```text
sorin-ai-chatbot/
├── app/
│   ├── database/
│   │   ├── __init__.py
│   │   ├── connection.py
│   │   ├── models.py
│   │   └── create_tables.py
│   │
│   └── services/
│       ├── __init__.py
│       ├── auth_service.py
│       └── gemini_client.py
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── chat.js
│
├── templates/
│   ├── chat.html
│   └── login.html
│
├── screenshots/
│   └── Sorin-AI-Chatbot.png
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

## 🗄️ Database Structure

The application uses three main MySQL tables.

### 1. Users

Stores registered user information.

- id
- name
- email
- password_hash

### 2. Conversations

Stores user conversation information.

- id
- user_id
- title

### 3. Messages

Stores user and AI messages.

- id
- conversation_id
- role
- content

### Database Relationships

- One user can have multiple conversations.
- One conversation can contain multiple messages.
- Each conversation belongs to a specific user.

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/sanjay-jsm-official/sorin-ai-chatbot.git
cd sorin-ai-chatbot
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 3. Activate the Virtual Environment

**Linux / macOS:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Create the MySQL Database

Create a database named `sorin_ai`.

```sql
CREATE DATABASE sorin_ai;
```

You can also create the database using phpMyAdmin.

### 6. Configure Environment Variables

Create a `.env` file in the root directory.

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash

SESSION_SECRET=your_random_session_secret
```

Also configure your MySQL connection settings according
to the environment variables used in
`app/database/connection.py`.

### 7. Create Database Tables

```bash
python -m app.database.create_tables
```

### 8. Start the Application

```bash
python -m uvicorn main:app --reload
```

### 9. Open the Chatbot

Open the following address in your browser:

```text
http://127.0.0.1:8000/
```

---

## 🔐 Authentication Flow

1. User opens the website.
2. FastAPI checks the login session.
3. If not logged in, the user is redirected to the login page.
4. New users can register an account.
5. After successful login, the chatbot opens.
6. The user's name and email appear in the sidebar.
7. Logout clears the session and redirects to the login page.

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Chatbot home page |
| GET | `/login` | Login and registration page |
| POST | `/register` | Register a new user |
| POST | `/login` | Authenticate a user |
| POST | `/logout` | End the user session |
| GET | `/me` | Get logged-in user details |
| POST | `/chat` | Send a message to Gemini |
| GET | `/conversations` | Get recent conversations |
| GET | `/conversations/{id}` | Load a conversation |
| DELETE | `/conversations/{id}` | Delete a conversation |

### Swagger API Documentation

```text
http://127.0.0.1:8000/docs
```

---

## 🔒 Security

- Passwords are stored as Argon2 hashes.
- Session-based user authentication.
- User-specific conversation ownership checks.
- API keys and database credentials are stored in environment variables.
- Never commit the `.env` file to GitHub.
- Use HTTPS and secure session cookies in production.

### Recommended `.gitignore`

```gitignore
.env
venv/
__pycache__/
*.pyc
.idea/
.vscode/
```

---

## 📸 Application Screenshots

### Chatbot Screen

![Sorin AI Chatbot](screenshots/Sorin-AI-Chatbot.png)

---

## 🔮 Future Improvements

- [x] Google Gemini API integration
- [x] User registration and login
- [x] User logout
- [x] Persistent conversation history
- [x] Dynamic user profile
- [x] MySQL database integration
- [ ] Rename conversations
- [ ] Delete conversations from the sidebar
- [ ] Dark mode
- [ ] Voice input
- [ ] File and PDF uploads
- [ ] Multiple AI model support
- [ ] Markdown response rendering
- [ ] Code syntax highlighting
- [ ] AI-generated conversation titles
- [ ] Forgot password functionality
- [ ] Market Radar
- [ ] Portfolio management
- [ ] Project monitoring

---

## 📋 Development Roadmap

### Phase 1: AI Chatbot
- [x] FastAPI backend
- [x] Gemini API integration
- [x] Chat interface
- [x] Quick action buttons

### Phase 2: User Management
- [x] MySQL integration
- [x] User registration
- [x] User login
- [x] Session management
- [x] User logout

### Phase 3: Conversation Management
- [x] Save conversations
- [x] Load conversation history
- [x] Recent chats sidebar
- [x] New Chat functionality
- [ ] Rename Chat UI
- [ ] Delete Chat UI

### Phase 4: Advanced AI Features
- [ ] Voice input
- [ ] PDF and file uploads
- [ ] Multiple AI models
- [ ] Markdown rendering

### Phase 5: Smart AI Dashboard
- [ ] Market Radar
- [ ] My Portfolio
- [ ] My Monitor
- [ ] My Project

---

## 👨‍💻 Developer

**Sanjay Goyal**

Full Stack Developer

---

## 📄 License

This project is available under the MIT License.

---

⭐ If you like this project, consider giving it a star!
