from fastapi import FastAPI

from backend_fastapi.api.v1.employees import router as employees_router

app = FastAPI(
    title="Enterprise Workforce Management API",
    description="API for managing employees, projects and tasks.",
    version="1.0.0",
)

app.include_router(employees_router)


@app.get("/")
async def root():
    return {"message": "Welcome to Workforce Management API", "status": "success"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
