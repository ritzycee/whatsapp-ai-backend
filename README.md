# 🤖 WhatsApp AI Bot Platform — Backend (FastAPI + Docker)

A scalable backend that lets multiple users connect their **WhatsApp Business numbers** and use **AI-powered chatbots** (powered by ChatGPT).

---

## 🚀 Features
- Multi-tenant support (each user has their own bot + credentials)
- WhatsApp webhook handling (Meta API)
- AI/ChatGPT-powered automated replies
- PostgreSQL database (SQLAlchemy ORM)
- Redis + Celery for async tasks
- Dockerized setup for easy deployment

---

## 🧩 Tech Stack
- **FastAPI** — web framework  
- **PostgreSQL** — database  
- **Redis** — message broker  
- **SQLAlchemy** — ORM  
- **Alembic** — migrations  
- **Celery** — background job queue  
- **Docker + Compose** — deployment  
- **OpenAI API** — chatbot engine  

---

## 🏗️ Project Structure
whatsapp-platform/
├── app/
│ ├── init.py
│ ├── main.py
│ ├── config.py
│ ├── db.py
│ ├── models.py
│ ├── schemas.py
│ ├── webhook.py
│ ├── dispatcher.py
│ ├── sender.py
│ ├── ai.py
│ ├── tasks.py
│ └── utils.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
└── README.md
---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/whatsapp-platform.git
cd whatsapp-platform
```

2️⃣ Create your .env file

Copy .env.example → .env and fill in:

```env
OPENAI_API_KEY=sk-xxxx
DATABASE_URL=postgresql+psycopg2://user:password@db:5432/whatsappdb
REDIS_URL=redis://redis:6379/0
WHATSAPP_API_TOKEN=your_meta_token_here
WHATSAPP_PHONE_ID=your_phone_number_id
WHATSAPP_BUSINESS_ID=your_business_id
```

3️⃣ Build and run with Docker
```env
docker-compose up --build
```
4️⃣ Access the API
```env

Docs: http://localhost:8000/docs

Health check: http://localhost:8000/health
```

## 🧠 AI Chat Integration

Each tenant (user) can connect their OpenAI API key for intelligent auto-responses.

In ai.py, you can customize the personality or behavior of the bot:
```env
from openai import OpenAI

client = OpenAI(api_key="YOUR_KEY")

def generate_reply(user_message: str) -> str:
    prompt = f"You are a helpful WhatsApp assistant. Reply conversationally.\nUser: {user_message}\nBot:"
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a friendly assistant."},
            {"role": "user", "content": user_message}
        ]
    )
    return response.choices[0].message.content
```
## 👥 Multi-User Design

This platform supports multi-tenant architecture.
Each user (“tenant”) connects their WhatsApp Business account and OpenAI API key independently.
Requests, message logs, and settings are isolated per tenant.

In later versions:

Tenants will have admin dashboards

Role-based access control (RBAC) for teams

Usage-based billing and analytics

## 🔒 Security Notes

Never commit .env or API keys to GitHub.

Use environment variables in deployment (Docker handles this automatically).

Rotate your WhatsApp and OpenAI tokens regularly.

## 🚧 Future Improvements

🌐 Web dashboard (React/Vue frontend)

📊 Message analytics and conversation stats

💳 Billing & subscription management

📱 Multi-channel bots (Telegram, Instagram, etc.)

🧠 Custom personality templates per tenant

## 👤 Author

Clinton Edozie

GitHub
 · LinkedIn

## 📄 License

MIT License — free for personal and commercial use.

⭐ If you like this project, give it a star on GitHub and contribute!

