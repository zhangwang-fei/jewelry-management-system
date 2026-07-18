from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from models.store import Store
from models.score_history import ScoreHistory
from middleware.auth import get_current_user

router = APIRouter(prefix="/api/review", tags=["数据复盘"])


@router.get("/store-score")
def store_score(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    store = db.query(Store).filter(Store.id == (user.store_id or 1)).first()
    if not store:
        return {"score": 0, "rank": 0, "total_stores": 0}
    total = db.query(Store).count()
    return {
        "score": store.score,
        "rank": store.rank,
        "total_stores": total,
        "store_name": store.name,
    }


@router.get("/monthly-trend")
def monthly_trend(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    history = db.query(ScoreHistory).filter(
        ScoreHistory.store_id == (user.store_id or 1)
    ).order_by(ScoreHistory.created_at).all()
    return {
        "labels": [h.month for h in history],
        "values": [h.total_score for h in history],
    }


@router.get("/chain-ranking")
def chain_ranking(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    stores = db.query(Store).order_by(Store.score.desc()).all()
    result = []
    for idx, s in enumerate(stores):
        change = "+0.5" if idx < 2 else ("+0.3" if idx < 5 else "-0.2")
        result.append({
            "rank": idx + 1,
            "name": s.name,
            "score": s.score,
            "change": change,
            "is_current": s.id == (user.store_id or 1),
        })
    return result


@router.get("/compare-radar")
def compare_radar(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return {
        "labels": ["任务完成率", "人效达成", "货品周转", "场景合格率", "客户满意度", "AI采纳率", "培训完成率", "合规性"],
        "current": [96, 91, 94, 93, 90, 88, 100, 92],
        "chain_avg": [89, 85, 87, 86, 84, 72, 82, 85],
    }
