from fastapi import FastAPI
from app.database.db import engine
from app.database.base import Base
from app.controllers import employee_controller, auth_controller

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee Management API")

app.include_router(employee_controller.router)

app.include_router(auth_controller.router)