from fastapi import FastAPI


app = FastAPI()


@app.get("/")
def hello():
    return {
        "status": True,
        "message": "Hello from FastAPI app!",
        "data": None
    }
