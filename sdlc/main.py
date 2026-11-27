from fastapi import FastAPI
from fastapi import Query
from typing import Annotated

app = FastAPI(title="CMAPPS RUL API")


@app.get("/")
def health():
    return {'status': 'ok'}

# Path Parameter


@app.get("/search")
def machine_search(limit: Annotated[int, Query(ge=0, le=100)] = 20,
                   offset: Annotated[int, Query(ge=0)] = 0):
    return {'limit': limit, 'offset': offset}

# Query Parameter


@app.get("/machines/{machine_id}")
def get_machine(machine_id: int):
    return {'machine_id': machine_id}

