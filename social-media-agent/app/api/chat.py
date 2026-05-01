from fastapi import APIRouter
from app.models.schemas import ChatRequest, ChatResponse
from app.agent.reactive_agent import ReactiveAgent

router = APIRouter(prefix="/chat", tags=["chatbot"])
agent = ReactiveAgent()


@router.post("/", response_model=ChatResponse)
async def chat_with_agent(request: ChatRequest):
    history = [
        {"role": msg.role, "content": msg.content}
        for msg in request.conversation_history
    ]

    response, suggestions = await agent.chat(request.message, history)

    return ChatResponse(response=response, suggestions=suggestions)


@router.get("/suggestions")
async def get_suggestions(context: str = "general"):
    suggestions_map = {
        "general": [
            "Generate content for my latest post",
            "What's the best time to post today?",
            "Help me create a content strategy"
        ],
        "content": [
            "Make my content more engaging",
            "Add trending hashtags",
            "Rewrite for a different platform"
        ],
        "analytics": [
            "How to track post performance",
            "Best metrics to monitor",
            "Engagement rate optimization"
        ]
    }
    return {"suggestions": suggestions_map.get(context, suggestions_map["general"])}
