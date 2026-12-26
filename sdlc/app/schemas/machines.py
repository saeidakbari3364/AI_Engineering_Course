from pydantic import BaseModel
from pydantic import Field
from datetime import datetime


class Machine(BaseModel):
    id: int
    name: str
    owner_id: int
    created_at: datetime


class MachineCreate(BaseModel):
    name: str = Field(
        min_length=2,
        max_length=100
    )


class MachineUpdate(BaseModel):
    name: str = Field(
        min_length=2,
        max_length=100
    )
