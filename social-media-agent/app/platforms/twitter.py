import httpx
from app.config import settings
from app.platforms.base import BasePlatform
from typing import Optional
import base64
import hmac
import hashlib
import time


class TwitterPlatform(BasePlatform):
    name = "twitter"

    def _get_oauth_headers(self, method: str, url: str, params: dict = None) -> dict:
        timestamp = str(int(time.time()))
        nonce = "abc123"

        oauth_params = {
            "oauth_consumer_key": settings.TWITTER_API_KEY,
            "oauth_nonce": nonce,
            "oauth_signature_method": "HMAC-SHA1",
            "oauth_timestamp": timestamp,
            "oauth_token": settings.TWITTER_ACCESS_TOKEN,
            "oauth_version": "1.0"
        }

        base_string = f"{method}&{httpx.URL(url)}&"
        signing_key = f"{settings.TWITTER_API_SECRET}&{settings.TWITTER_ACCESS_SECRET}"
        signature = base64.b64encode(hmac.new(signing_key.encode(), base_string.encode(), hashlib.sha1).digest()).decode()

        return {
            "Authorization": f"Bearer {settings.TWITTER_BEARER_TOKEN}",
            "Content-Type": "application/json"
        }

    async def post(self, content: str, image_url: Optional[str] = None) -> dict:
        headers = {
            "Authorization": f"Bearer {settings.TWITTER_BEARER_TOKEN}",
            "Content-Type": "application/json"
        }

        payload = {"text": content}
        if len(content) > 280:
            raise ValueError("Tweet content exceeds 280 character limit")

        async with httpx.AsyncClient() as client:
            response = await client.post(
                "https://api.twitter.com/2/tweets",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            data = response.json()
            return {"post_id": data["data"]["id"], "url": f"https://twitter.com/user/status/{data['data']['id']}"}

    async def schedule_post(self, content: str, scheduled_time: str, image_url: Optional[str] = None) -> dict:
        return {"message": "Scheduling requires Twitter's native scheduler", "status": "pending"}
