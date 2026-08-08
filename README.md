# AI Customer Support Chatbot

A simple AI-powered customer support chatbot built with FastAPI and Ollama.

The chatbot uses a local knowledge base to answer customer questions about shipping, returns, payments, order tracking, refunds, and other store-related topics.

It also keeps short conversation history so it can understand follow-up questions.

## Features

- AI-powered customer support chat
- Local AI through Ollama
- FastAPI backend
- Custom business knowledge base
- Conversation memory
- Follow-up question handling
- Quick reply buttons
- Clear chat function
- Responsive web interface
- No paid AI API required

## Demo Business

The chatbot is built around a fictional electronics store called:

```text
NovaTech Store
```

The business information is stored in:

```text
knowledge.json
```

This includes information such as:

- Shipping times
- Express delivery
- Free shipping
- Returns
- Refunds
- Order tracking
- Order cancellation
- Payment methods
- Product availability
- Warranty information
- Support contact details

The knowledge base can be replaced or expanded for a different business.

## How It Works

The user sends a message through the web chat interface.

The FastAPI backend:

```text
Customer Message
      ↓
FastAPI Backend
      ↓
Business Knowledge
      ↓
Conversation History
      ↓
Ollama / Llama 3.2 3B
      ↓
AI Response
      ↓
Chat Interface
```

The chatbot uses the business information together with recent conversation history to create a relevant response.

## Screenshots

### Chatbot Home

![Chatbot Home](screenshots/chatbot-home.png)

### Customer Support Conversation

![Chatbot Conversation](screenshots/chatbot-conversation.png)

### Shipping Information

![Shipping Answer](screenshots/shipping-answer.png)

### Additional Customer Question

![Fallback Response](screenshots/fallback-response.png)

## Built With

- Python
- FastAPI
- Uvicorn
- Ollama
- Llama 3.2 3B
- HTML
- CSS
- JavaScript
- JSON

## Project Structure

```text
AI-Customer-Support-Chatbot
├── main.py
├── knowledge.json
├── requirements.txt
├── README.md
├── .gitignore
├── screenshots
│   ├── chatbot-home.png
│   ├── chatbot-conversation.png
│   ├── shipping-answer.png
│   └── fallback-response.png
├── static
│   └── style.css
└── templates
    └── index.html
```

## Setup

Install the Python requirements:

```bash
pip install -r requirements.txt
```

Install Ollama and download the local model:

```bash
ollama pull llama3.2:3b
```

Make sure Ollama is running.

Then start the FastAPI server:

```bash
python -m uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

## Customization

The chatbot can be adapted for different businesses by changing the information inside:

```text
knowledge.json
```

The business name, policies, shipping information, support details, product information, and other knowledge can all be replaced.

The local AI model can also be replaced with another Ollama model or an external AI API depending on the client's needs.

## Notes

This is a small portfolio demo designed to show how an AI customer support chatbot can be connected to business information and conversation history.

The current version runs locally using Llama 3.2 3B through Ollama, so it does not require paid AI API credits.

For a real client project, the chatbot could be expanded with website integration, a larger knowledge base, databases, CRM systems, live order information, authentication, ticket creation, email support, or a stronger AI model.