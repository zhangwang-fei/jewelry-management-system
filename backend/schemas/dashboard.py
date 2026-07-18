from pydantic import BaseModel


class DashboardOverview(BaseModel):
    task_completion_rate: float
    store_score: float
    today_sales: float
    pending_alerts: int
    store_rank: int
    total_stores: int


class DashboardCharts(BaseModel):
    trend_labels: list[str]
    trend_people: list[float]
    trend_goods: list[float]
    trend_scene: list[float]
    staff_labels: list[str]
    staff_sales: list[float]
