from app.agent.content_agent import ContentAgent
from app.ai.claude import generate_content, chat
from app.platforms.linkedin import LinkedInPlatform
from app.platforms.twitter import TwitterPlatform
from app.platforms.facebook import FacebookPlatform
from app.platforms.instagram import InstagramPlatform
from app.models.schemas import ContentRequest, GeneratedContent, Platform, PostResponse
from typing import Optional
import json


PLATFORM_MAP = {
    Platform.LINKEDIN: LinkedInPlatform,
    Platform.TWITTER: TwitterPlatform,
    Platform.FACEBOOK: FacebookPlatform,
    Platform.INSTAGRAM: InstagramPlatform
}


class ReactiveAgent:
    def __init__(self):
        self.content_agent = ContentAgent()
        self.platforms = {name: cls() for name, cls in PLATFORM_MAP.items()}
        self.conversation_history = []

    async def create_content(self, request: ContentRequest) -> list[GeneratedContent]:
        return await self.content_agent.generate(request)

    async def post_content(self, platform: Platform, content: str, image_url: Optional[str] = None) -> PostResponse:
        try:
            platform_instance = self.platforms[platform]
            result = await platform_instance.post(content, image_url)
            return PostResponse(success=True, platform=platform, post_id=result.get("post_id"), message="Posted successfully")
        except Exception as e:
            return PostResponse(success=False, platform=platform, message=str(e))

    async def post_to_all(self, contents: list[GeneratedContent], image_url: Optional[str] = None) -> list[PostResponse]:
        results = []
        for content in contents:
            result = await self.post_content(content.platform, content.content, image_url)
            results.append(result)
        return results

    async def chat(self, message: str, conversation_history: list[dict] = None) -> tuple[str, list[str]]:
        system_prompt = """You are a Social Media Manager AI Assistant. You help users with:
1. Content strategy and planning
2. Platform-specific best practices
3. Content optimization tips
4. Posting schedules and timing
5. Engagement strategies
6. Analytics and performance insights

Be helpful, concise, and actionable. Provide specific examples when possible."""

        messages = conversation_history or []
        messages.append({"role": "user", "content": message})

        response = chat(messages, system_prompt)

        suggestions = self._generate_suggestions(message)
        return response, suggestions

    def _generate_suggestions(self, message: str) -> list[str]:
        message_lower = message.lower()
        suggestions = []

        if any(word in message_lower for word in ["post", "publish", "share"]):
            suggestions = ["Generate content for all platforms", "Schedule this post", "Add hashtags"]
        elif any(word in message_lower for word in ["write", "create", "generate", "content"]):
            suggestions = ["Make it more casual", "Add a call-to-action", "Optimize for engagement"]
        elif any(word in message_lower for word in ["strategy", "plan", "schedule"]):
            suggestions = ["Create a content calendar", "Best posting times", "Platform comparison"]
        else:
            suggestions = ["Generate content", "Content strategy tips", "Platform best practices"]

        return suggestions

    async def get_best_time_to_post(self, platform: Platform) -> str:
        prompt = f"What are the best times to post on {platform.value} for maximum engagement? Provide specific days and times."
        return generate_content(prompt, max_tokens=500)
