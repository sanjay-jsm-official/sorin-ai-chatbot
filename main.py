import os

from dotenv import load_dotenv
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from pydantic import BaseModel

from app.database.connection import SessionLocal
from app.database.models import User, Conversation, Message
from app.services.auth_service import hash_password, verify_password
from app.services.gemini_client import ask_gemini

load_dotenv()

app = FastAPI(title="Sorin AI Chatbot")

session_secret = os.getenv("SESSION_SECRET")

if not session_secret:
    raise ValueError("SESSION_SECRET is missing from .env")

app.add_middleware(
    SessionMiddleware,
    secret_key=session_secret,
    same_site="lax",
    https_only=False
)

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

templates = Jinja2Templates(directory="templates")


# -------------------------
# Request Models
# -------------------------

class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str


class LoginRequest(BaseModel):
    email: str
    password: str


class ChatRequest(BaseModel):
    messages: list[dict]
    conversation_id: int | None = None


# -------------------------
# Authentication Helper
# -------------------------

def get_user_id(request: Request):

    user_id = request.session.get("user_id")

    if not user_id:
        raise HTTPException(
            status_code=401,
            detail="Please log in first"
        )

    return user_id


# -------------------------
# Home Page
# -------------------------

@app.get("/")
def home(request: Request):

    user_id = request.session.get("user_id")

    # Redirect to login if not logged in
    if not user_id:
        return RedirectResponse(
            url="/login",
            status_code=303
        )

    # Check whether the user still exists
    with SessionLocal() as db:

        user = db.get(User, user_id)

        if not user:
            request.session.clear()

            return RedirectResponse(
                url="/login",
                status_code=303
            )

        return templates.TemplateResponse(
            request=request,
            name="chat.html",
            context={
                "request": request,
                "user": user
            }
        )


# -------------------------
# Login Page
# -------------------------

@app.get("/login")
def login_page(request: Request):

    user_id = request.session.get("user_id")

    if user_id:

        with SessionLocal() as db:

            user = db.get(User, user_id)

            if user:
                return RedirectResponse(
                    url="/",
                    status_code=303
                )

        request.session.clear()

    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={"request": request}
    )


# -------------------------
# User Registration
# -------------------------

@app.post("/register")
def register(data: RegisterRequest):

    email = data.email.strip().lower()

    if not data.name.strip() or "@" not in email:
        raise HTTPException(
            status_code=400,
            detail="Enter a valid name and email"
        )

    if len(data.password) < 8:
        raise HTTPException(
            status_code=400,
            detail="Password must contain at least 8 characters"
        )

    with SessionLocal() as db:

        existing_user = db.query(User).filter(
            User.email == email
        ).first()

        if existing_user:
            raise HTTPException(
                status_code=400,
                detail="Email already registered"
            )

        user = User(
            name=data.name.strip(),
            email=email,
            password_hash=hash_password(data.password)
        )

        db.add(user)
        db.commit()

        return {
            "success": True,
            "message": "Registration successful"
        }


# -------------------------
# User Login
# -------------------------

@app.post("/login")
def login(request: Request, data: LoginRequest):

    with SessionLocal() as db:

        user = db.query(User).filter(
            User.email == data.email.strip().lower()
        ).first()

        if not user or not verify_password(
            data.password,
            user.password_hash
        ):
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password"
            )

        request.session.clear()
        request.session["user_id"] = user.id

        return {
            "success": True,
            "name": user.name,
            "redirect": "/"
        }


# -------------------------
# User Logout
# -------------------------

@app.post("/logout")
def logout(request: Request):

    request.session.clear()

    return {
        "success": True,
        "redirect": "/login"
    }


# -------------------------
# Current User
# -------------------------

@app.get("/me")
def current_user(request: Request):

    user_id = get_user_id(request)

    with SessionLocal() as db:

        user = db.get(User, user_id)

        if not user:
            raise HTTPException(
                status_code=401,
                detail="User not found"
            )

        return {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }


# -------------------------
# AI Chat
# -------------------------

@app.post("/chat")
def chat_with_gemini(request: Request, data: ChatRequest):

    user_id = get_user_id(request)

    if not data.messages:
        raise HTTPException(
            status_code=400,
            detail="Message is required"
        )

    try:

        with SessionLocal() as db:

            if data.conversation_id:

                conversation = db.query(Conversation).filter(
                    Conversation.id == data.conversation_id,
                    Conversation.user_id == user_id
                ).first()

                if not conversation:
                    raise HTTPException(
                        status_code=404,
                        detail="Conversation not found"
                    )

            else:
                conversation = None

            last_message = data.messages[-1]

            parts = last_message.get("parts", [])

            user_text = " ".join(
                part.get("text", "")
                for part in parts
                if isinstance(part, dict)
            )

            if last_message.get("role") != "user" or not user_text.strip():
                raise HTTPException(
                    status_code=400,
                    detail="Invalid user message"
                )

            response = ask_gemini(data.messages[-20:])

            if conversation is None:

                conversation = Conversation(
                    user_id=user_id,
                    title=user_text[:60]
                )

                db.add(conversation)
                db.flush()

            db.add(Message(
                conversation_id=conversation.id,
                role="user",
                content=user_text
            ))

            db.add(Message(
                conversation_id=conversation.id,
                role="model",
                content=response or ""
            ))

            db.commit()

            return {
                "success": True,
                "reply": response,
                "conversation_id": conversation.id
            }

    except HTTPException:
        raise

    except Exception as e:

        print("Chat Error:", str(e))

        raise HTTPException(
            status_code=500,
            detail="Unable to generate AI response"
        )


# -------------------------
# Conversation List
# -------------------------

@app.get("/conversations")
def get_conversations(request: Request):

    user_id = get_user_id(request)

    with SessionLocal() as db:

        conversations = db.query(Conversation).filter(
            Conversation.user_id == user_id
        ).order_by(Conversation.id.desc()).all()

        return [
            {
                "id": chat.id,
                "title": chat.title
            }
            for chat in conversations
        ]


# -------------------------
# Load Conversation
# -------------------------

@app.get("/conversations/{conversation_id}")
def load_conversation(
    conversation_id: int,
    request: Request
):

    user_id = get_user_id(request)

    with SessionLocal() as db:

        conversation = db.query(Conversation).filter(
            Conversation.id == conversation_id,
            Conversation.user_id == user_id
        ).first()

        if not conversation:
            raise HTTPException(
                status_code=404,
                detail="Conversation not found"
            )

        return {
            "id": conversation.id,
            "title": conversation.title,
            "messages": [
                {
                    "role": msg.role,
                    "content": msg.content
                }
                for msg in conversation.messages
            ]
        }


# -------------------------
# Delete Conversation
# -------------------------

@app.delete("/conversations/{conversation_id}")
def delete_conversation(
    conversation_id: int,
    request: Request
):

    user_id = get_user_id(request)

    with SessionLocal() as db:

        conversation = db.query(Conversation).filter(
            Conversation.id == conversation_id,
            Conversation.user_id == user_id
        ).first()

        if not conversation:
            raise HTTPException(
                status_code=404,
                detail="Conversation not found"
            )

        db.delete(conversation)
        db.commit()

        return {"success": True}
