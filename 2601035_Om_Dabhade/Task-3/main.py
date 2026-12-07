from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI(
    title="Arithmetic Operations",
    description="API for basic arithmetic operations",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="frontend"), name="static")


class Numbers(BaseModel):
    num1: float
    num2: float


@app.get("/")
def serve_home():
    return FileResponse("frontend/index.html")


@app.post("/add")
def add_numbers(data: Numbers):
    return {"result": data.num1 + data.num2}


@app.post("/subtract")
def subtract_numbers(data: Numbers):
    return {"result": data.num1 - data.num2}


@app.post("/multiply")
def multiply_numbers(data: Numbers):
    return {"result": data.num1 * data.num2}


@app.post("/divide")
def divide_numbers(data: Numbers):
    if data.num2 == 0:
        raise HTTPException(status_code=400, detail="Division by zero is not allowed")

    return {"result": data.num1 / data.num2}