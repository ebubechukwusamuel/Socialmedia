import httpx
from app.config import settings
from app.platforms.base import BasePlatform
from typing import Optional


class InstagramPlatform(BasePlatform):
    name = "instagram"

    async def post(self, content: str, image_url: Optional[str] = None) -> dict:
        account_id = settings.INSTAGRAM_ACCOUNT_ID
        access_token = settings.INSTAGRAM_ACCESS_TOKEN

        if not image_url:
            raise ValueError("Instagram posts require an image")

        create_url = f"https://graph.facebook.com/v18.0/{account_id}/media"
        params = {"access_token": access_token}

        media_payload = {
            "image_url": image_url,
            "caption": content
        }

        async with httpx.AsyncClient() as client:
            create_response = await client.post(create_url, params=params, json=media_payload)
            create_response.raise_for_status()
            creation_id = create_response.json()["id"]

            import time
            time.sleep(5)

            publish_url = f"https://graph.facebook.com/v18.0/{account_id}/media_publish"
            publish_payload = {"creation_id": creation_id}
            publish_response = await client.post(publish_url, params=params, json=publish_payload)
            publish_response.raise_for_status()
            data = publish_response.json()
            return {"post_id": data["id"], "url": f"https://instagram.com/p/{data['id']}"}

    async def schedule_post(self, content: str, scheduled_time: str, image_url: Optional[str] = None) -> dict:
        return {"message": "Instagram scheduling requires Meta Business Suite", "status": "pending"}
