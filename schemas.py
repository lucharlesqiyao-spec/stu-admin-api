from pydantic import BaseModel, ConfigDict, Field


class StudentCreate(BaseModel):
    name: str
    age: int = Field(ge=0)
    gender: str
    fav: str


class StudentUpdate(StudentCreate):
    pass


class StudentResponse(StudentCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)