from fastapi import FastAPI, Depends, status
from pydantic import BaseModel, Field
from dependencies import get_db, get_current_user

app = FastAPI()

class Todo(BaseModel):
    id: int
    title: str = Field(min_length=1, max_length=100)
    completed: bool = False

@app.post("/todos/", status_code=status.HTTP_201_CREATED)
def create_todo(
    todo: Todo,
    db: list = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Protected endpoint - requires authentication"""
    db.append(todo.model_dump())
    return {"message": "Todo created", "user": current_user["username"]}

@app.get("/todos/")
def get_todos(db: list = Depends(get_db)):
    """Public endpoint - no authentication needed"""
    return db

