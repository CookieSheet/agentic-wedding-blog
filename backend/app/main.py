from app.api.health import router as health_router
from app.api.pipeline import router as pipeline_router
from fastapi import FastAPI

app = FastAPI(title="Agentic Blog API")

# Health check
app.include_router(health_router)

# Agentic pipeline
app.include_router(pipeline_router, prefix="/agent")
