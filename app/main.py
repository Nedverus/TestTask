from fastapi import FastAPI
from app.db import init_db
import app.crud as crud

app = FastAPI()

@app.on_event("startup")
def startup():
    init_db()

@app.post("/users")
def add_user(name: str):
    return {"id": crud.create_user(name)}

@app.get("/users")
def get_users():
    return [dict(r) for r in crud.list_users()]

@app.post("/projects")
def add_project(name: str):
    return {"id": crud.create_project(name)}

@app.post("/tasks")
def add_task(title: str, status: str, user_id: int, project_id: int):
    return {"id": crud.create_task(title, status, user_id, project_id)}

@app.get("/tasks")
def get_tasks():
    return [dict(r) for r in crud.list_tasks_joined()]

@app.get("/analytics/task-counts")
def task_counts():
    return [dict(r) for r in crud.tasks_cte()]
