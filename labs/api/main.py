from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()
class Task(BaseModel):
    title:str
tasks=[]
@app.get("/tasks")
def list_tasks(): return tasks
@app.post("/tasks",status_code=201)
def create_task(task:Task):
    item={"id":len(tasks)+1,"title":task.title}
    tasks.append(item)
    return item
