# app/main.py
from app.api.teacher import router as teacher_router
from app.api.admin import router as admin_router
from fastapi import FastAPI
from app.db.database import Base, engine
from app.api.auth import router as auth_router
from app.api.admin import router as admin_router
from app.api.student import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Assessment Platform")

app.include_router(auth_router)
app.include_router(admin_router)
app.include_router(teacher_router)
app.include_router(router)
app.include_router(admin_router)