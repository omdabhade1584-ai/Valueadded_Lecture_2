
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Arithmetic Operations",
    description="API for basic arithmetic operations",
    version="1.0.0"
)

# Taking input from user
class Numbers(BaseModel):
    num1: float
    num2: float

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],

)


@app.post("/add")
def add_numbers(data: Numbers):
    result = data.num1 + data.num2
    return {"result": result}


@app.post("/subtract")
def subtract_numbers(data: Numbers):
    result = data.num1 - data.num2
    return {"result": result}


@app.post("/multiply")
def multiply_numbers(data: Numbers):
    result = data.num1 * data.num2
    return {"result": result}


@app.post("/divide")
def divide_numbers(data: Numbers):
    if data.num2 == 0:
        raise HTTPException(
            status_code=400,
            detail="Division by zero is not allowed."
        )


    result = data.num1 / data.num2
    return {"result": result}
