from fastapi import FastAPI

app = FastAPI(
    title="VAC Task 1 API",
    description="API for Value Added Course Task 1",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Everything is fine",
        "status": "Running successfully"
    }


