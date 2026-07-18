from pydantic import BaseModel


class EmployeeBase(BaseModel):
    name: str
    position: str = "导购"
    grade: str = "达标"
    avatar: str = "👤"
    color: str = "#3b82f6"


class EmployeeResponse(EmployeeBase):
    id: int
    store_id: int
    monthly_sales: float
    conversion_rate: float
    attach_rate: float
    service_score: int
    product_knowledge: int
    sales_script: int
    customer_maint: int
    cross_sell: int
    avg_ticket: int

    class Config:
        from_attributes = True


class CoachingBase(BaseModel):
    topic: str
    date: str
    notes: str
    actions_json: str = "[]"


class CoachingResponse(CoachingBase):
    id: int
    employee_id: int

    class Config:
        from_attributes = True
