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