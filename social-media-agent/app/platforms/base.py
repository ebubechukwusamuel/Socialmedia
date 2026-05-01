import httpx
from app.config import settings
from typing import Optional


class BasePlatform:
    name: str = "base"

    async def post(self, content: str, image_url: Optional[str] = None) -> dict:
        raise NotImplementedError

    async def schedule_post(self, content: str, scheduled_time: str, image_url: Optional[str] = None) -> dict:
        raise NotImplementedError
