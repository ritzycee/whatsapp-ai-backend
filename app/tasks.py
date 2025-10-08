import os
from celery import Celery
from celery.utils.log import get_task_logger
from sqlalchemy import create_engine
from sqlalchemy.orm import scoped_session, sessionmaker
from app.config import REDIS_URL, DATABASE_URL
from app.dispatcher import handle_message_sync

logger = get_task_logger(__name__)

celery_app = Celery("tasks", broker=REDIS_URL, backend=REDIS_URL)

# Worker DB session (synchronous)
engine = create_engine(DATABASE_URL)
SessionLocal = scoped_session(sessionmaker(autocommit=False, autoflush=False, bind=engine))

@celery_app.task(name="process_message")
def process_message(tenant_id: int, message_id: int):
    try:
        handle_message_sync(tenant_id, message_id)
    except Exception as e:
        logger.exception("process_message error: %s", e)

def enqueue_handle_message(tenant_id: int, message_id: int):
    # Enqueue asynchronously
    process_message.delay(tenant_id, message_id)
