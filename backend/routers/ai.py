from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from models.ai_suggestion import AISuggestion
from middleware.auth import get_current_user
from services.ai_service import chat_with_deepseek
import json

router = APIRouter(prefix="/api/ai", tags=["AI智能辅助"])


@router.get("/quick-questions")
def quick_questions():
    return [
        "今日重点任务",
        "人效异常预警",
        "货品优化建议",
        "场景检查问题",
    ]


@router.post("/chat")
async def ai_chat(data: dict, user: User = Depends(get_current_user)):
    """AI chat with streaming support. Falls back to rule engine."""
    question = data.get("question", "")
    messages = [
        {
            "role": "system",
            "content": "你是珠宝零售连锁门店管理系统的AI助手，为珠宝通公司工作。你擅长分析门店运营数据，给出人效提升、货品优化、场景管理的专业建议。回答简洁、结构化、可执行。",
        },
        {"role": "user", "content": question},
    ]
    result = await chat_with_deepseek(messages)
    return {"answer": result}


@router.post("/chat/stream")
async def ai_chat_stream(data: dict, user: User = Depends(get_current_user)):
    """Streaming AI chat endpoint."""
    question = data.get("question", "")

    async def generate():
        messages = [
            {
                "role": "system",
                "content": "你是珠宝零售连锁门店管理系统的AI助手。回答简洁、结构化、可执行。",
            },
            {"role": "user", "content": question},
        ]
        result = await chat_with_deepseek(messages)
        # Simulate streaming by chunking the response
        chunk_size = 20
        for i in range(0, len(result), chunk_size):
            chunk = result[i:i + chunk_size]
            yield f"data: {json.dumps({'chunk': chunk})}\n\n"

    return StreamingResponse(generate(), media_type="text/event-stream")


@router.get("/suggestions")
def get_suggestions(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    suggestions = db.query(AISuggestion).filter(
        AISuggestion.store_id == (user.store_id or 1)
    ).order_by(AISuggestion.confidence.desc()).all()
    return [
        {
            "id": s.id, "category": s.category, "title": s.title,
            "evidence": s.evidence, "recommendation": s.recommendation,
            "impact": s.impact, "confidence": s.confidence,
            "status": s.status, "adopted_by": s.adopted_by,
        }
        for s in suggestions
    ]


@router.post("/suggestions/{suggestion_id}/adopt")
def adopt_suggestion(suggestion_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    s = db.query(AISuggestion).filter(AISuggestion.id == suggestion_id).first()
    if not s:
        return {"message": "建议不存在"}
    s.status = "已采纳"
    s.adopted_by += 1
    db.commit()
    return {"message": "建议已采纳"}
