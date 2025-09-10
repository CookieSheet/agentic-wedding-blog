from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
def health():
    return {"ok": True, "service": "agentic-blog", "version": "0.1.0"}
