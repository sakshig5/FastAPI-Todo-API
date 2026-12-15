# pydantic blueprint for the Todo application. It defines the data models and validation rules for the application using Pydantic, which is a data validation and settings management library for Python. The schemas defined here will be used to validate incoming data and ensure that it adheres to the expected structure and types.

from pydantic import BaseModel, ConfigDict, Field


class TodoCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str = ""


class TodoReplace(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str = ""
    completed: bool = False


class TodoUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
    completed: bool | None = None


class TodoResponse(BaseModel):
    id: int
    title: str
    description: str
    completed: bool

    model_config = ConfigDict(from_attributes=True)


class TodoStatistics(BaseModel):
    total: int
    completed: int
    pending: int
    completion_percentage: float


class MessageResponse(BaseModel):
    message: str
