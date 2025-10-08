from sqlalchemy import Column, Integer, Text, DateTime, JSON, BigInteger, ForeignKey
from sqlalchemy.sql import func
from .db import Base

class Tenant(Base):
    __tablename__ = "tenants"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(Text, nullable=False)
    phone_number_id = Column(Text, unique=True, nullable=False)
    phone_number = Column(Text)
    access_token = Column(Text, nullable=False)
    verify_token = Column(Text)
    settings = Column(JSON, default={})
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Message(Base):
    __tablename__ = "messages"
    id = Column(BigInteger, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey("tenants.id"))
    wa_message_id = Column(Text)
    from_number = Column(Text)
    to_number = Column(Text)
    direction = Column(Text)  # 'in' or 'out'
    body = Column(Text)
    metadata = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
