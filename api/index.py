from fastapi import FastAPI
from utils.add import add as add_function

app = FastAPI(title="Vercel FastAPI 测试", version="1.0.0")

@app.get("/")
def root():
    return {"message": "FastAPI 服务运行中", "status": "success"}

@app.get("/add/{a}/{b}")
def add_endpoint(a: int, b: int):
    result = add_function(a, b)
    return {
        "result": result,
        "message": f"add({a}, {b}) = {result}",
        "status": "success"
    }

