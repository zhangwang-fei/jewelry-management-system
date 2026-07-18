from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, Query
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from models.task import Task
from middleware.auth import get_current_user
from schemas.task import TaskCreate, TaskUpdate, TaskResponse
import os
from config import UPLOAD_DIR

router = APIRouter(prefix="/api/tasks", tags=["任务中心"])


@router.get("")
def list_tasks(
    period: str = Query(None),
    status: str = Query(None),
    page: int = Query(1, ge=1),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    query = db.query(Task).filter(Task.store_id == (user.store_id or 1))
    if period:
        query = query.filter(Task.period == period)
    if status:
        query = query.filter(Task.status == status)
    query = query.order_by(
        Task.status == "overdue",
        Task.status == "pending",
        Task.status == "in_progress",
        Task.status == "completed",
        Task.deadline,
    )
    tasks = query.all()
    periods = {"daily": "每日", "weekly": "每周", "monthly": "每月", "quarterly": "季度"}
    result = []
    for t in tasks:
        d = {
            "id": t.id, "store_id": t.store_id, "title": t.title,
            "description": t.description, "category": t.category,
            "period": periods.get(t.period, t.period),
            "deadline": t.deadline, "status": t.status,
            "requires_photo": t.requires_photo,
            "category_icon": t.category_icon,
            "assigned_to": t.assigned_to,
            "completed_at": t.completed_at.isoformat() if t.completed_at else None,
            "photo_url": t.photo_url, "ai_score": t.ai_score,
        }
        result.append(d)
    return {"tasks": result, "total": len(result)}


@router.post("")
def create_task(req: TaskCreate, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    task = Task(
        store_id=user.store_id or req.store_id,
        title=req.title, description=req.description,
        category=req.category, period=req.period,
        deadline=req.deadline, requires_photo=req.requires_photo,
        category_icon=req.category_icon, assigned_to=req.assigned_to,
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return {"id": task.id, "message": "任务创建成功"}


@router.put("/{task_id}")
def update_task(task_id: int, req: TaskUpdate, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")
    if req.status:
        task.status = req.status
        if req.status == "completed":
            task.completed_at = datetime.utcnow()
    if req.title is not None:
        task.title = req.title
    if req.description is not None:
        task.description = req.description
    db.commit()
    return {"message": "任务更新成功"}


@router.post("/{task_id}/execute")
async def execute_task(
    task_id: int,
    photo: UploadFile = File(None),
    note: str = Form(""),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")
    task.status = "in_progress"
    if photo:
        os.makedirs(UPLOAD_DIR, exist_ok=True)
        ext = os.path.splitext(photo.filename or "img.jpg")[1] or ".jpg"
        filename = f"task_{task_id}_{datetime.utcnow().timestamp()}{ext}"
        filepath = os.path.join(UPLOAD_DIR, filename)
        with open(filepath, "wb") as f:
            f.write(await photo.read())
        task.photo_url = f"/uploads/{filename}"
    db.commit()
    return {"message": "任务已开始执行", "photo_url": task.photo_url}


@router.post("/{task_id}/complete")
def complete_task(task_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")
    task.status = "completed"
    task.completed_at = datetime.utcnow()
    db.commit()
    return {"message": "任务已完成"}
