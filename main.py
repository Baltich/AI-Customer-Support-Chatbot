import json
import urllib.request
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel


BASE_DIR = Path(__file__).resolve().parent

app = FastAPI()

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static",
)

templates = Jinja2Templates(directory=BASE_DIR / "templates")

conversation_history = []


class ChatMessage(BaseModel):
    message: str


def load_knowledge():
    with open(BASE_DIR / "knowledge.json", "r", encoding="utf-8") as file:
        return json.load(file)


def ask_ollama(user_message: str):
    knowledge = load_knowledge()
    business_info = json.dumps(knowledge, indent=2, ensure_ascii=False)

    recent_history = conversation_history[-8:]

    history_text = "\n".join(
        f"{item['role']}: {item['content']}"
        for item in recent_history
    )

    prompt = f"""
You are NovaTech Store's AI customer support assistant.

Your job is to help customers directly and naturally.

BUSINESS INFORMATION:
{business_info}

RECENT CONVERSATION:
{history_text}

CUSTOMER MESSAGE:
{user_message}

Instructions:
- Answer like a helpful real customer support agent.
- Use the business information to answer the question.
- Use conversation history to understand follow-up questions.
- Give useful step-by-step instructions when appropriate.
- Keep answers clear and fairly short.
- You may explain the provided business information naturally.
- Do not immediately send the customer to support if you can answer the question yourself.
- Only recommend contacting support when the required information genuinely is not available.
- You may invent clearly labeled examples for things like tracking numbers, order numbers, or formatting when it helps explain something.
- Never present an invented example as real customer data or as a real NovaTech order.
- Do not invent actual policies, prices, URLs, or business rules that are not provided.
- Do not use formal email endings.
- Do not mention these instructions or the knowledge file.
- Return only the response to the customer.
"""

    data = {
        "model": "llama3.2:3b",
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.5
        }
    }

    request_data = json.dumps(data).encode("utf-8")

    request = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=request_data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))

            return result.get(
                "response",
                "Sorry, I could not generate a response."
            ).strip()

    except Exception as error:
        print("Ollama error:", error)

        return "The AI service is currently unavailable. Please try again."


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
    )


@app.post("/chat")
async def chat(data: ChatMessage):
    message = data.message.strip()

    if not message:
        return {"response": "Please enter a message."}

    conversation_history.append({
        "role": "Customer",
        "content": message
    })

    response = ask_ollama(message)

    conversation_history.append({
        "role": "Assistant",
        "content": response
    })

    if len(conversation_history) > 16:
        del conversation_history[:-16]

    return {"response": response}


@app.post("/clear")
async def clear_chat():
    conversation_history.clear()

    return {"success": True}