from fastapi import FastAPI

from app.api.v1.status import status_router


app = FastAPI()


@app.get("/")
def hello():
    return {
        "status": True,
        "message": "Hello from FastAPI app!",
        "data": None
    }


app.include_router(status_router)
