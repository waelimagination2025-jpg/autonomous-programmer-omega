from pydantic import BaseModel, Field
class ProjectIn(BaseModel):
    name: str = Field(min_length=1,max_length=120)
    root: str = Field(min_length=1,max_length=1000)
class TaskIn(BaseModel):
    project_id: int
    title: str = Field(min_length=1,max_length=200)
    description: str = Field(min_length=1,max_length=12000)
class CommandIn(BaseModel):
    command: str
    args: list[str] = []
