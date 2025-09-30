from fastapi import APIRouter
from app.schemas import TodoCreate, TodoResponse
from app import services, utils

router = APIRouter()

@router.post("/todos", response_model=TodoResponse)
def create_todo(todo: TodoCreate):
    new_todo = services.create_todo(todo)
    return new_todo

@router.get("/todos", response_model=list[TodoResponse])
def get_todos():
    todos = services.list_todos()
    return todos
