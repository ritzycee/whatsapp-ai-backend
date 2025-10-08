import os
import requests
from app.config import OPENAI_API_KEY, OPENAI_MODEL

SYSTEM_PROMPT = (
    "You are a concise, helpful customer-support assistant for a small business. "
    "Keep replies short (one or two sentences) unless more detail is requested. "
    "If the user requests personal data or assistance that requires human action, reply: "
    "'I'll forward this to our support team and they will contact you shortly.'"
)

OPENAI_ENDPOINT = "https://api.openai.com/v1/chat/completions"

def generate_reply(tenant, message):
    """
    Generate reply using OpenAI Chat Completions.
    tenant.settings may contain tenant-specific context.
    """
    tenant_ctx = (tenant.settings or {}).get("context", "")
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT + (f"\n\nContext: {tenant_ctx}" if tenant_ctx else "")},
        {"role": "user", "content": message.body or ""}
    ]
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": OPENAI_MODEL,
        "messages": messages,
        "max_tokens": 250,
        "temperature": 0.0
    }
    try:
        r = requests.post(OPENAI_ENDPOINT, headers=headers, json=payload, timeout=25)
        if r.status_code != 200:
            print("OpenAI error:", r.status_code, r.text)
            return "Thanks — our support team will reply shortly."
        js = r.json()
        # safe parsing
        return js["choices"][0]["message"]["content"].strip()
    except Exception as e:
        print("OpenAI exception:", e)
        return "Thanks — our support team will reply shortly."
