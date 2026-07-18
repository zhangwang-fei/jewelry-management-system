from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from database import engine, Base
from config import CORS_ORIGINS, UPLOAD_DIR

from routers import auth, dashboard, tasks, employees, products, inspections, ai, review

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="珠宝通 · 门店主动式管理系统 API",
    description="珠宝零售连锁门店主动式管理系统后端API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(dashboard.router)
app.include_router(tasks.router)
app.include_router(employees.router)
app.include_router(products.router)
app.include_router(inspections.router)
app.include_router(ai.router)
app.include_router(review.router)

app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")


@app.get("/")
def root():
    return {
        "name": "珠宝通 · 门店主动式管理系统 API",
        "version": "1.0.0",
        "docs": "/docs",
    }


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
