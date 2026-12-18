
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

# Create FastAPI application
app = FastAPI(
    title="Task Management API",
    description="API for managing daily tasks",
    version="1.0"
)

# Temporary storage
tasks = []
task_id_counter = 1


# Pydantic model for creating a task
class TaskCreate(BaseModel):
    title: str = Field(
        ...,
        min_length=3,
        max_length=100
    )
    description: str = Field(
        ...,
        min_length=3,
        max_length=500
    )
    completed: bool = False


# Pydantic model for updating a task
class TaskUpdate(BaseModel):
    title: Optional[str] = Field(
        default=None,
        min_length=3,
        max_length=100
    )
    description: Optional[str] = Field(
        default=None,
        min_length=3,
        max_length=500
    )
    completed: Optional[bool] = None


# 1. CREATE TASK
@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):

    global task_id_counter

    new_task = {
        "id": task_id_counter,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
        "created_at": datetime.now().isoformat()
    }

    tasks.append(new_task)
    task_id_counter += 1

    return {
        "message": "Task created successfully",
        "task": new_task
    }


# 2. GET ALL TASKS
@app.get("/tasks")
def get_all_tasks():

    return {
        "message": "All tasks retrieved successfully",
        "total_tasks": len(tasks),
        "tasks": tasks
    }


# 3. GET TASK BY ID
@app.get("/tasks/{task_id}")
def get_task_by_id(task_id: int):

    for task in tasks:
        if task["id"] == task_id:
            return {
                "message": "Task found",
                "task": task
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# 4. UPDATE TASK
@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_data: TaskUpdate):

    for task in tasks:
        if task["id"] == task_id:

            update_values = updated_data.model_dump(
                exclude_unset=True
            )

            for key, value in update_values.items():
                if value is not None:
                    task[key] = value

            return {
                "message": "Task updated successfully",
                "task": task
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# 5. DELETE TASK
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    for index, task in enumerate(tasks):
        if task["id"] == task_id:

            deleted_task = tasks.pop(index)

            return {
                "message": "Task deleted successfully",
                "deleted_task": deleted_task
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# Home route
@app.get("/")
def home():
    return {
        "message": "Welcome to Task Management API",
        "docs": "/docs"
    }
