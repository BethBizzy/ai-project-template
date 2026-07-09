"""
Database models and ORM definitions.

This module defines the data models for the application using SQLAlchemy.
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, Float
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
from typing import Optional

Base = declarative_base()


class BaseModel:
    """Base model with common fields."""

    id = Column(Integer, primary_key=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class User(Base, BaseModel):
    """User model."""

    __tablename__ = "users"

    username = Column(String(255), unique=True, nullable=False, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    full_name = Column(String(255))
    password_hash = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    is_admin = Column(Boolean, default=False)

    def __repr__(self) -> str:
        return f"<User(id={self.id}, username={self.username})>"


class Task(Base, BaseModel):
    """Task model for tracking operations."""

    __tablename__ = "tasks"

    title = Column(String(255), nullable=False)
    description = Column(Text)
    status = Column(String(50), default="pending", index=True)
    priority = Column(String(20), default="medium")
    user_id = Column(Integer, nullable=False, index=True)
    assigned_to = Column(String(255))
    due_date = Column(DateTime)
    completed_at = Column(DateTime)

    def __repr__(self) -> str:
        return f"<Task(id={self.id}, title={self.title}, status={self.status})>"


class Document(Base, BaseModel):
    """Document model for storing processed documents."""

    __tablename__ = "documents"

    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    source = Column(String(255))
    document_type = Column(String(50), index=True)
    user_id = Column(Integer, nullable=False, index=True)
    is_processed = Column(Boolean, default=False)
    processing_status = Column(String(50), default="pending")

    def __repr__(self) -> str:
        return f"<Document(id={self.id}, title={self.title})>"


class ProcessingResult(Base, BaseModel):
    """Model for storing processing results."""

    __tablename__ = "processing_results"

    document_id = Column(Integer, nullable=False, index=True)
    processor_name = Column(String(255), nullable=False)
    result_data = Column(Text)
    confidence_score = Column(Float, default=0.0)
    processing_time_ms = Column(Integer)
    status = Column(String(50), default="success")
    error_message = Column(Text)

    def __repr__(self) -> str:
        return f"<ProcessingResult(id={self.id}, document_id={self.document_id})>"


class Agent(Base, BaseModel):
    """Model for storing agent information."""

    __tablename__ = "agents"

    name = Column(String(255), unique=True, nullable=False)
    agent_type = Column(String(100), nullable=False)
    description = Column(Text)
    version = Column(String(50))
    is_active = Column(Boolean, default=True)
    config = Column(Text)

    def __repr__(self) -> str:
        return f"<Agent(id={self.id}, name={self.name})>"


class ConversationHistory(Base, BaseModel):
    """Model for storing conversation history."""

    __tablename__ = "conversation_history"

    user_id = Column(Integer, nullable=False, index=True)
    session_id = Column(String(255), unique=True, nullable=False, index=True)
    role = Column(String(50), nullable=False)  # "user" or "assistant"
    content = Column(Text, nullable=False)
    metadata = Column(Text)

    def __repr__(self) -> str:
        return f"<ConversationHistory(id={self.id}, session_id={self.session_id})>"


class Metrics(Base, BaseModel):
    """Model for storing system metrics."""

    __tablename__ = "metrics"

    metric_name = Column(String(255), nullable=False, index=True)
    metric_value = Column(Float, nullable=False)
    metric_type = Column(String(50))  # "counter", "gauge", "histogram", etc.
    tags = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)

    def __repr__(self) -> str:
        return f"<Metrics(id={self.id}, metric_name={self.metric_name})>"


# ============================================================================
# Example usage and helper functions
# ============================================================================

def create_tables(engine):
    """Create all tables in the database."""
    Base.metadata.create_all(engine)


def drop_tables(engine):
    """Drop all tables from the database."""
    Base.metadata.drop_all(engine)
