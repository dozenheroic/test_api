from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

@app.get("/ping")
async def ping():
    return {"message": "pong"}


@app.get("/sum")
async def sum_numbers(a: int, b: int):
    return {"result": a + b}


class DivRequest(BaseModel):
    a: int
    b: int


@app.post("/divide")
async def divide_numbers(data: DivRequest):
    if data.b == 0:
        raise HTTPException(status_code=400, detail="Division by zero")
    return {"result": data.a / data.b}
