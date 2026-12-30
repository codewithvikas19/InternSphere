from fastapi import FastAPI

# Create the InternSphere application
app = FastAPI(
    title="InternSphere",
    description="Internship Management & Workspace Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to InternSphere!",
        "status": "Application is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
