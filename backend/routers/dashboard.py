from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from database import get_db
from models.user import User
from models.task import Task
from models.store import Store
from models.employee import Employee
from middleware.auth import get_current_user
from schemas.dashboard import DashboardOverview, DashboardCharts

router = APIRouter(prefix="/api/dashboard", tags=["首页概览"])


@router.get("/overview", response_model=DashboardOverview)
def overview(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    store_id = user.store_id or 1
    tasks = db.query(Task).filter(Task.store_id == store_id).all()
    total = len(tasks)
    completed = sum(1 for t in tasks if t.status == "completed")
    completion_rate = round(completed / total * 100, 1) if total else 0

    store = db.query(Store).filter(Store.id == store_id).first()
    store_score = store.score if store else 0
    store_rank = store.rank if store else 0
    total_stores = db.query(Store).count()

    employees = db.query(Employee).filter(Employee.store_id == store_id).all()
    today_sales = sum(e.monthly_sales for e in employees) / 30

    alerts = sum(1 for t in tasks if t.status == "overdue")

    return DashboardOverview(
        task_completion_rate=completion_rate,
        store_score=store_score,
        today_sales=round(today_sales, 2),
        pending_alerts=alerts,
        store_rank=store_rank,
        total_stores=total_stores,
    )


@router.get("/chart-data", response_model=DashboardCharts)
def chart_data(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    store_id = user.store_id or 1
    employees = db.query(Employee).filter(Employee.store_id == store_id).order_by(Employee.monthly_sales.desc()).limit(5).all()

    return DashboardCharts(
        trend_labels=["06/24", "06/25", "06/26", "06/27", "06/28", "06/29", "06/30"],
        trend_people=[95, 90, 92, 88, 93, 91, 96],
        trend_goods=[88, 85, 90, 82, 87, 89, 92],
        trend_scene=[92, 90, 88, 91, 94, 90, 93],
        staff_labels=[e.name for e in employees],
        staff_sales=[e.monthly_sales for e in employees],
    )
