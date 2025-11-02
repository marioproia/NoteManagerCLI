from fastapi import FastAPI, HTTPException
from src.models import Task

app = FastAPI()


task_list = [
    '{"text": "item 0", "is_done": false}',
    '{"text": "item 1", "is_done": false}',
    '{"text": "item 2", "is_done": false}',
]

@app.get("/")
def root():
    return "Welcome to your TaskManagerCLI!"

#Create
@app.post("/task")
def create_task(item: Task):
    task_list.append(item)
    return {"message": "Task added", "task": item}

#Read
@app.get("/tasks")
def get_tasks_list():
    return task_list

@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int) -> Task:
    if task_id > len(task_list):
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found.")
    item = task_list[task_id]
    return item

#Update
@app.post("/edit/{task_id}")
def update_task(item: Task):
    task_list['task_id'] = item
    return  {"message": "Task updated", "task": task_list['task_id']}

#Delete
@app.delete("/delete/{task_id}")
def delete_task(task_id: int):
    item = task_list.pop('task_id')
    return {"message": "Task deleted", "task": item}

@app.delete("/clear")
def clear_all_tasks():
    task_list.clear()
    return {"message": "Task list cleared", "list": task_list}

