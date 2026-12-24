from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from fastapi import HTTPException
from pydantic import BaseModel
from app.services.gemini_client import ask_gemini

app = FastAPI(title="Sorin AI Chatbot")

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

templates = Jinja2Templates(directory="templates")

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

@app.get("/")
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="chat.html",
        context={"request": request}
    )

class ChatRequest(BaseModel):
    messages: list[dict]


@app.post("/chat")
def chat_with_gemini(data: ChatRequest):

    try:

        if not data.messages:
            raise HTTPException(
                status_code=400,
                detail="Message is required"
            )

        # Keep the latest 20 messages for conversation context
        messages = data.messages[-20:]

        response = ask_gemini(messages)

        return {
            "success": True,
            "reply": response
        }

    except HTTPException:
        raise

    except Exception as e:

        print("Gemini Error:", str(e))

        raise HTTPException(
            status_code=500,
            detail="Unable to generate AI response. Please try again."
        )
