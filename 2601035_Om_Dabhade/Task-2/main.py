from fastapi import FastAPI


app = FastAPI(title="Airthmetic Operations", description="API for basic arithmetic operations", version="1.0.0")

@app.post("/add")
def add_numbers(num1: float, num2: float):
    result = num1 + num2
    return {"result": result}   



@app.post("/subtract")
def subtract_numbers(num1: float, num2: float):
    result = num1 - num2
    return {"result": result}   


@app.post("/multiply")
def multiply_numbers(num1: float, num2: float):
    result = num1 * num2
    return {"result": result}   


@app.post("/divide")
def divide_numbers(num1: float, num2: float):   
    if num2 == 0:
        return {"error": "Division by zero is not allowed."}
    result = num1 / num2
    return {"result": result}
