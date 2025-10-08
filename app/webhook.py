from fastapi import APIRouter, Request, HTTPException, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models import Tenant, Message
from app.tasks import enqueue_handle_message
from app.config import PLATFORM_VERIFY_TOKEN

router = APIRouter()

@router.get("/webhook")
async def verify_token(request: Request):
    params = dict(request.query_params)
    token = params.get("hub.verify_token")
    challenge = params.get("hub.challenge")
    if token == PLATFORM_VERIFY_TOKEN:
        # Webhook verification handshake
        return int(challenge)
    raise HTTPException(status_code=403, detail="Invalid verify token")

@router.post("/webhook")
async def incoming(request: Request, db: Session = Depends(get_db)):
    """
    Receive webhook events from Meta/WhatsApp Cloud API.
    Stores incoming messages and enqueues processing.
    """
    payload = await request.json()
    # Meta typically sends payload['entry'][...]['changes'][...]['value']
    for entry in payload.get("entry", []):
        for change in entry.get("changes", []):
            value = change.get("value", {}) or {}
            metadata = value.get("metadata", {}) or {}
            phone_id = metadata.get("phone_number_id")
            if not phone_id:
                # nothing to do
                continue
            tenant = db.query(Tenant).filter_by(phone_number_id=phone_id).first()
            if not tenant:
                # unknown tenant — ignore or log
                continue
            messages = value.get("messages", []) or []
            for m in messages:
                wa_id = m.get("id")
                from_num = m.get("from")
                body = None
                if isinstance(m.get("text"), dict):
                    body = m.get("text", {}).get("body")
                # persist
                msg = Message(
                    tenant_id=tenant.id,
                    wa_message_id=wa_id,
                    from_number=from_num,
                    to_number=tenant.phone_number,
                    direction="in",
                    body=body,
                    metadata=m
                )
                db.add(msg)
                db.commit()
                db.refresh(msg)
                # enqueue processing in background worker
                enqueue_handle_message(tenant.id, msg.id)
    return {"status": "ok"}
