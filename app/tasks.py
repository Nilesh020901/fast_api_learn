from fastapi import APIRouter

task_router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

@task_router.get("/")
def get_tasks():
    return {"message": "Tasks route working"}
