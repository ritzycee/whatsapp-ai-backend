import requests
from app.config import META_BASE_URL

def send_text_message(tenant, to_phone, text):
    """
    Send a text message via the WhatsApp Cloud API on behalf of the tenant.
    Requires tenant.access_token and tenant.phone_number_id.
    """
    url = f"{META_BASE_URL}/{tenant.phone_number_id}/messages"
    headers = {
        "Authorization": f"Bearer {tenant.access_token}",
        "Content-Type": "application/json"
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": to_phone,
        "type": "text",
        "text": {"body": text}
    }
    try:
        r = requests.post(url, headers=headers, json=payload, timeout=10)
        if r.status_code >= 400:
            print("Send error:", r.status_code, r.text)
        return r.json()
    except Exception as e:
        print("Send exception:", e)
        return None
