from fastapi import FastAPI
from fastapi import Query
from typing import Annotated
from pydantic import BaseModel, Field
from app.routers import health
from app.routers import machines


app = FastAPI(title="CMAPPS RUL API")
app.include_router(health.router)
app.include_router(machines.router)


class EchoRequest(BaseModel):
    message: str = Field(min_length=1, max_length=100)


# @app.get('/health')
# def health():
#     return {'status': 'ok'}


@app.post("/echo")
def echo(request: EchoRequest) -> dict[str, str]:
    return {'message': request.message}


# @app.get("/")
# def health():
#     return {'status': 'ok'}


# Query Parameter

@app.get("/search")
def machine_search(limit: Annotated[int, Query(ge=0, le=100)] = 20,
                   offset: Annotated[int, Query(ge=0)] = 0):
    return {'limit': limit, 'offset': offset}

# Path Parameter


# @app.get("/machines/{machine_id}")
# def get_machine(machine_id: int):
#     return {'machine_id': machine_id}
