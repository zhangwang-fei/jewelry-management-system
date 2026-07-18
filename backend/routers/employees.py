from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from models.employee import Employee
from models.coaching import Coaching
from middleware.auth import get_current_user
from services.ai_service import generate_employee_coaching

router = APIRouter(prefix="/api/employees", tags=["人效管理"])


@router.get("")
def list_employees(store_id: int = Query(None), user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    sid = store_id or user.store_id or 1
    employees = db.query(Employee).filter(Employee.store_id == sid).all()
    return [
        {
            "id": e.id, "store_id": e.store_id, "name": e.name,
            "position": e.position, "grade": e.grade, "avatar": e.avatar,
            "color": e.color, "monthly_sales": e.monthly_sales,
            "conversion_rate": e.conversion_rate, "attach_rate": e.attach_rate,
            "service_score": e.service_score,
            "product_knowledge": e.product_knowledge,
            "sales_script": e.sales_script,
            "customer_maint": e.customer_maint,
            "cross_sell": e.cross_sell, "avg_ticket": e.avg_ticket,
        }
        for e in employees
    ]


@router.get("/{emp_id}")
def get_employee(emp_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    e = db.query(Employee).filter(Employee.id == emp_id).first()
    if not e:
        raise HTTPException(status_code=404, detail="员工不存在")
    return {
        "id": e.id, "store_id": e.store_id, "name": e.name,
        "position": e.position, "grade": e.grade, "avatar": e.avatar,
        "color": e.color, "monthly_sales": e.monthly_sales,
        "conversion_rate": e.conversion_rate, "attach_rate": e.attach_rate,
        "service_score": e.service_score,
        "product_knowledge": e.product_knowledge,
        "sales_script": e.sales_script,
        "customer_maint": e.customer_maint,
        "cross_sell": e.cross_sell, "avg_ticket": e.avg_ticket,
        "radar": {
            "product_knowledge": e.product_knowledge,
            "sales_script": e.sales_script,
            "customer_maint": e.customer_maint,
            "cross_sell": e.cross_sell,
            "avg_ticket": e.avg_ticket,
            "service_score": e.service_score,
        },
    }


@router.get("/{emp_id}/sales")
def get_employee_sales(emp_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    import math
    e = db.query(Employee).filter(Employee.id == emp_id).first()
    if not e:
        raise HTTPException(status_code=404, detail="员工不存在")
    base = e.monthly_sales / 25
    seed = ord(e.name[0]) if e.name else 65
    days = [f"6/{i+1}" for i in range(30)]
    vals = [
        round(base + math.sin(i * 0.5 + seed) * base * 0.4 + ((i % 7 in (5, 6)) and base * 0.3 or 0) + math.cos(i * 0.3 + seed) * base * 0.15)
        for i in range(30)
    ]
    return {"labels": days, "values": vals}


@router.get("/{emp_id}/coachings")
def get_coachings(emp_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    import json
    coachings = db.query(Coaching).filter(Coaching.employee_id == emp_id).order_by(Coaching.created_at.desc()).all()
    return [
        {
            "id": c.id, "employee_id": c.employee_id,
            "topic": c.topic, "date": c.date, "notes": c.notes,
            "actions": json.loads(c.actions_json) if c.actions_json else [],
        }
        for c in coachings
    ]


@router.post("/{emp_id}/coachings")
def create_coaching(emp_id: int, data: dict, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    import json
    c = Coaching(
        employee_id=emp_id, coach_id=user.id,
        topic=data.get("topic", ""), date=data.get("date", ""),
        notes=data.get("notes", ""),
        actions_json=json.dumps(data.get("actions", []), ensure_ascii=False),
    )
    db.add(c)
    db.commit()
    db.refresh(c)
    return {"id": c.id, "message": "辅导记录已保存"}


@router.post("/{emp_id}/ai-coach")
async def ai_coach(emp_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    e = db.query(Employee).filter(Employee.id == emp_id).first()
    if not e:
        raise HTTPException(status_code=404, detail="员工不存在")
    employee_data = {
        "name": e.name, "position": e.position, "grade": e.grade,
        "monthly_sales": e.monthly_sales, "conversion_rate": round(e.conversion_rate * 100),
        "attach_rate": e.attach_rate, "service_score": e.service_score,
        "product_knowledge": e.product_knowledge, "sales_script": e.sales_script,
        "customer_maint": e.customer_maint, "cross_sell": e.cross_sell, "avg_ticket": e.avg_ticket,
    }
    result = await generate_employee_coaching(employee_data)
    return {"suggestion": result}
