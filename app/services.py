from app import models

def create_todo(todo_data):
    new_id = len(models.todos_db) + 1
    todo = {"id": new_id, **todo_data.dict()}
    models.todos_db.append(todo)
    return todo

def list_todos():
    return models.todos_db
