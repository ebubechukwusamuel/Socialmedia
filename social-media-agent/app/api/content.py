from fastapi import APIRouter
from app.models.schemas import ContentRequest, ContentResponse, GeneratedContent
from app.agent.reactive_agent import ReactiveAgent

router = APIRouter(prefix="/content", tags=["content"])
agent = ReactiveAgent()


@router.post("/generate", response_model=ContentResponse)
async def generate_content(request: ContentRequest):
    contents = await agent.create_content(request)

    suggestions = [
        "Add a call-to-action",
        "Include relevant hashtags",
        "Consider adding an image",
        "Schedule for optimal posting time"
    ]

    return ContentResponse(contents=contents, suggestions=suggestions)


@router.post("/generate/single")
async def generate_single_content(platform: str, topic: str, tone: str = "professional"):
    request = ContentRequest(
        topic=topic,
        tone=tone,
        platforms=[platform]
    )
    contents = await agent.create_content(request)
    return contents[0] if contents else None
