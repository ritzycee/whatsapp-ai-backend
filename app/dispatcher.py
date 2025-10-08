from app.ai import generate_reply
from app.sender import send_text_message
from app.db import SessionLocal
from app.models import Tenant, Message

def handle_message_sync(tenant_id: int, message_id: int):
    """
    Synchronous handler used by the Celery worker.
    - loads tenant & message
    - generates AI reply
    - stores outgoing message and sends via Meta
    """
    db = SessionLocal()
    try:
        tenant = db.query(Tenant).filter_by(id=tenant_id).first()
        msg = db.query(Message).filter_by(id=message_id).first()
        if not tenant or not msg:
            return
        # Generate AI reply
        reply = generate_reply(tenant, msg)
        # store outgoing message
        out = Message(
            tenant_id=tenant.id,
            wa_message_id=None,
            from_number=tenant.phone_number,
            to_number=msg.from_number,
            direction="out",
            body=reply,
            metadata={}
        )
        db.add(out)
        db.commit()
        db.refresh(out)
        # send message via Meta
        send_text_message(tenant, msg.from_number, reply)
    finally:
        db.close()
