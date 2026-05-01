from fastapi import APIRouter
from app.models.schemas import PostRequest, PostResponse, GeneratedContent
from app.agent.reactive_agent import ReactiveAgent
from typing import Optional

router = APIRouter(prefix="/post", tags=["posting"])
agent = ReactiveAgent()


@router.post("/single", response_model=PostResponse)
async def post_single(request: PostRequest):
    result = await agent.post_content(
        platform=request.platform,
        content=request.content,
        image_url=request.image_url
    )
    return result


@router.post("/bulk")
async def post_bulk(contents: list[GeneratedContent], image_url: Optional[str] = None):
    results = await agent.post_to_all(contents, image_url)
    return {"results": [r.model_dump() for r in results]}
