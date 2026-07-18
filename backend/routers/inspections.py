import json
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from models.inspection import Inspection
from models.device import Device
from middleware.auth import get_current_user
from config import UPLOAD_DIR
import os

router = APIRouter(prefix="/api/inspections", tags=["场景运营"])


@router.get("")
def list_inspections(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    inspections = db.query(Inspection).filter(
        Inspection.store_id == (user.store_id or 1)
    ).order_by(Inspection.created_at.desc()).all()
    return [
        {
            "id": i.id, "type": i.type, "score": i.score,
            "photo_url": i.photo_url,
            "issues": json.loads(i.issues_json) if i.issues_json else [],
            "created_at": i.created_at.isoformat() if i.created_at else None,
        }
        for i in inspections
    ]


@router.get("/latest")
def latest_inspection(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    i = db.query(Inspection).filter(
        Inspection.store_id == (user.store_id or 1)
    ).order_by(Inspection.created_at.desc()).first()
    if not i:
        return {"id": 0, "type": "无", "score": 0, "issues": []}
    return {
        "id": i.id, "type": i.type, "score": i.score,
        "photo_url": i.photo_url,
        "issues": json.loads(i.issues_json) if i.issues_json else [],
        "created_at": i.created_at.isoformat() if i.created_at else None,
    }


@router.post("")
async def create_inspection(
    type: str = Form(...),
    photo: UploadFile = File(None),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    score = 96  # Simulated AI scoring
    issues = []
    if photo:
        os.makedirs(UPLOAD_DIR, exist_ok=True)
        ext = os.path.splitext(photo.filename or "img.jpg")[1] or ".jpg"
        filename = f"inspect_{datetime.utcnow().timestamp()}{ext}"
        filepath = os.path.join(UPLOAD_DIR, filename)
        with open(filepath, "wb") as f:
            f.write(await photo.read())

    inspection = Inspection(
        store_id=user.store_id or 1, type=type, score=score,
        photo_url=f"/uploads/{filename}" if photo else None,
        issues_json=json.dumps(issues, ensure_ascii=False),
        inspected_by=user.id,
    )
    db.add(inspection)
    db.commit()
    db.refresh(inspection)
    return {"id": inspection.id, "score": score, "issues": issues, "message": "巡检完成"}


@router.get("/devices")
def list_devices(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    devices = db.query(Device).filter(Device.store_id == (user.store_id or 1)).all()
    return [
        {"id": d.id, "name": d.name, "icon": d.icon, "status": d.status, "status_text": d.status_text}
        for d in devices
    ]


@router.post("/devices/{device_id}/report")
def report_device(device_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    d = db.query(Device).filter(Device.id == device_id).first()
    if not d:
        raise HTTPException(status_code=404, detail="设备不存在")
    d.status = "fault"
    d.status_text = "已报修"
    db.commit()
    return {"message": f"{d.name} 已报修"}
