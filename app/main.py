from fastapi import FastAPI
app=FastAPI(
    title="Task Management",
    description="Backend Api for managing task.",
    version="1.0.0"
)
@app.get("/")
def home():
    return {
        "title":"A task management api.",
        "status":"Running"
    }

@app.get("/health")
def health_check():
    return {
        "status":"Healthy"
    }
@app.get("/about")
def about():
    return {
        "title":"A task management api",
        "version":"1.0.0",
        "status":"Running"
    }
@app.get("/welcome/{username}")
def welcome(username:str):
    return {
        "message":f"Welcome to the task management api {username}!"
    }
@app.get("/tasks/{count}")
def task_count(count:int):
    return {
        "message":f"Total tasks are {count}"
    }
