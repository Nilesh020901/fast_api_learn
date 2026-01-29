from fastapi import FastAPI
from app.users import user_router
from app.tasks import task_router

app = FastAPI(title="Task Manager API")

@app.get("/")
def root():
    return {"message": "Task Manager API is running 🚀"}

# connect routes
app.include_router(user_router)
app.include_router(task_router)