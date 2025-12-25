"""
Data models for API request/response validation.
"""

from pydantic import BaseModel, EmailStr


class NLPDataInput(BaseModel):
    """Data model for incoming NLP data input."""

    text: list[str]
    user_id: EmailStr


class NLPDataOutput(BaseModel):
    """Data model for NLP data output."""

    text: list[str]
    label: list[str]
    confidence: list[float]
    prediction_time: int
