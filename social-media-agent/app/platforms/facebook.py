import httpx
from app.config import settings
from app.platforms.base import BasePlatform
from typing import Optional


class FacebookPlatform(BasePlatform):
    name = "facebook"

    async def post(self, content: str, image_url: Optional[str] = None) -> dict:
        page_id = settings.FACEBOOK_PAGE_ID
        access_token = settings.FACEBOOK_ACCESS_TOKEN

        url = f"https://graph.facebook.com/v18.0/{page_id}/feed"
        params = {"access_token": access_token}

        payload = {"message": content}
        if image_url:
            payload["link"] = image_url

        async with httpx.AsyncClient() as client:
            response = await client.post(url, params=params, json=payload)
            response.raise_for_status()
            data = response.json()
            return {"post_id": data["id"], "url": f"https://facebook.com/{data['id']}"}

    async def schedule_post(self, content: str, scheduled_time: str, image_url: Optional[str] = None) -> dict:
        page_id = settings.FACEBOOK_PAGE_ID
        access_token = settings.FACEBOOK_ACCESS_TOKEN

        import time
        from datetime import datetime
        dt = datetime.fromisoformat(scheduled_time.replace("Z", "+00:00"))
        timestamp = int(dt.timestamp())

        url = f"https://graph.facebook.com/v18.0/{page_id}/feed"
        params = {"access_token": access_token}
        payload = {"message": content, "published": False, "scheduled_publish_time": timestamp}

        if image_url:
            payload["link"] = image_url

        async with httpx.AsyncClient() as client:
            response = await client.post(url, params=params, json=payload)
            response.raise_for_status()
            data = response.json()
            return {"post_id": data["id"], "status": "scheduled"}
