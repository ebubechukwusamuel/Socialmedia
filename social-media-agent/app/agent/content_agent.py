from app.ai.claude import generate_content
from app.models.schemas import ContentRequest, GeneratedContent, Platform


PLATFORM_PROMPTS = {
    Platform.LINKEDIN: {
        "system": "You are a LinkedIn content expert. Create engaging, professional posts optimized for LinkedIn's algorithm. Focus on thought leadership, industry insights, and professional value. Use line breaks for readability. Keep it conversational but professional.",
        "max_length": 3000,
        "hashtags_limit": 5
    },
    Platform.TWITTER: {
        "system": "You are a Twitter/X content expert. Create concise, engaging tweets optimized for maximum engagement. Use hooks, strong openings, and clear CTAs. Remember the 280 character limit. Threads should be numbered (1/3, 2/3, etc.).",
        "max_length": 280,
        "hashtags_limit": 3
    },
    Platform.FACEBOOK: {
        "system": "You are a Facebook content expert. Create engaging posts for Facebook that encourage interaction and shares. Use storytelling, questions, and emotional hooks. Facebook posts can be longer but should remain scannable.",
        "max_length": 5000,
        "hashtags_limit": 3
    },
    Platform.INSTAGRAM: {
        "system": "You are an Instagram content expert. Create compelling captions that drive engagement. Use storytelling, emojis (sparingly), and strong CTAs. Structure with a hook, body, and CTA. Hashtags are crucial for Instagram.",
        "max_length": 2200,
        "hashtags_limit": 30
    }
}


class ContentAgent:
    async def generate(self, request: ContentRequest) -> list[GeneratedContent]:
        contents = []

        for platform in request.platforms:
            config = PLATFORM_PROMPTS[platform]
            max_len = request.max_length or config["max_length"]

            prompt = self._build_prompt(request, platform, max_len)
            content = generate_content(prompt, config["system"])

            hashtags = self._extract_hashtags(content) if request.include_hashtags else []
            clean_content = self._remove_hashtags(content) if hashtags else content

            contents.append(GeneratedContent(
                platform=platform,
                content=clean_content,
                hashtags=hashtags
            ))

        return contents

    def _build_prompt(self, request: ContentRequest, platform: Platform, max_length: int) -> str:
        prompt = f"Create a social media post about: {request.topic}\n\n"
        prompt += f"Platform: {platform.value}\n"
        prompt += f"Tone: {request.tone}\n"
        prompt += f"Maximum length: {max_length} characters\n"

        if request.target_audience:
            prompt += f"Target audience: {request.target_audience}\n"
        if request.keywords:
            prompt += f"Include these keywords: {', '.join(request.keywords)}\n"

        prompt += "\nMake it engaging, authentic, and optimized for the platform."
        return prompt

    def _extract_hashtags(self, content: str) -> list[str]:
        import re
        return re.findall(r'#\w+', content)

    def _remove_hashtags(self, content: str) -> str:
        import re
        return re.sub(r'#\w+', '', content).strip()
