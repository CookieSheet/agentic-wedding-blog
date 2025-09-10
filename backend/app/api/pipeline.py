from app.services.pipeline import run_pipeline
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class TopicIn(BaseModel):
    topic: str

@router.post("/pipeline/run")
def pipeline_run(payload: TopicIn):
    return run_pipeline(payload.topic)
