import httpx
from app.config import settings
from app.platforms.base import BasePlatform
from typing import Optional


class LinkedInPlatform(BasePlatform):
    name = "linkedin"

    async def post(self, content: str, image_url: Optional[str] = None) -> dict:
        headers = {
            "Authorization": f"Bearer {settings.LINKEDIN_ACCESS_TOKEN}",
            "Content-Type": "application/json",
            "X-Restli-Protocol-Version": "2.0.0"
        }

        payload = {
            "author": f"urn:li:person:{settings.LINKEDIN_ORGANIZATION_ID}",
            "lifecycleState": "PUBLISHED",
            "specificContent": {
                "com.linkedin.ugc.ShareContent": {
                    "shareCommentary": {"text": content},
                    "shareMediaCategory": "NONE"
                }
            },
            "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"}
        }

        async with httpx.AsyncClient() as client:
            response = await client.post(
                "https://api.linkedin.com/v2/ugcPosts",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            return {"post_id": response.headers.get("x-restli-id"), "url": f"https://linkedin.com/feed/update/{response.headers.get('x-restli-id')}"}

    async def schedule_post(self, content: str, scheduled_time: str, image_url: Optional[str] = None) -> dict:
        return {"message": "Scheduling requires LinkedIn's native scheduler or third-party tools", "status": "pending"}
