from fastapi import APIRouter


status_router = APIRouter(
    prefix='/status'
)


@status_router.get("/")
def get_health():
    return {
        "success": True,
        "message": "The app is healthy",
        "data": None
    }
