import enum

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

from app.calculator import calculate

app = FastAPI()


class Operation(str, enum.Enum):
    ADD = "add"
    SUBTRACT = "subtract"
    MULTIPLY = "multiply"
    DIVIDE = "divide"


class Request(BaseModel):
    operation: Operation
    a: float
    b: float


class Response(BaseModel):
    operation: Operation
    result: float


@app.post("/calculate")
async def calculate_api(request: Request):

    try:
        result = await calculate(request.a, request.b, request.operation)
        return Response(operation=request.operation, result=result)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
