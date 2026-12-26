from pydantic import BaseModel
from pydantic import Field


class UserCreate(BaseModel):
    Username: str = Field(
        min_length=3,
        max_length=50,
        pattern=r'^[A-Za-z0-9]+$'
    )
    password: str = Field(min_length=10, max_length=100)


class User(UserCreate):
    pass

# class User(baseModel):
# id:int
# class UserIsAdmin(User):
# is_admin:bool
# class UserQuery(User):
# name:str
# title:str
# address:str
# class UserModify(UserQuery):
#
