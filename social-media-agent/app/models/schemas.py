from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime
from enum import Enum


class Platform(str, Enum):
    LINKEDIN = "linkedin"
    TWITTER = "twitter"
    FACEBOOK = "facebook"
    INSTAGRAM = "instagram"


class ContentRequest(BaseModel):
    topic: str
    tone: str = "professional"
    platforms: list[Platform]
    target_audience: Optional[str] = None
    keywords: Optional[list[str]] = None
    include_hashtags: bool = True
    max_length: Optional[int] = None


class GeneratedContent(BaseModel):
    platform: Platform
    content: str
    hashtags: list[str] = []
    scheduled_time: Optional[datetime] = None


class ContentResponse(BaseModel):
    contents: list[GeneratedContent]
    suggestions: list[str] = []


class PostRequest(BaseModel):
    platform: Platform
    content: str
    image_url: Optional[str] = None
    scheduled_time: Optional[datetime] = None


class PostResponse(BaseModel):
    success: bool
    platform: Platform
    post_id: Optional[str] = None
    message: str


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    message: str
    conversation_history: list[ChatMessage] = []


class ChatResponse(BaseModel):
    response: str
    suggestions: list[str] = []
