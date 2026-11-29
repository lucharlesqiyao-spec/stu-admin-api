from database import Base, engine, get_db
from contextlib import asynccontextmanager
from typing import Annotated
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas import StudentCreate, StudentUpdate, StudentResponse
from models import Student
from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import select

from schemas import StudentResponse

app = FastAPI()


@app.get("/")
def read_root():
    return {
        "message": "My service is running!"
    }


@app.get("/greeting/{name}")
def read_greeting(name: str):
    return {
        "Hello, how are u ": name
    }

@app.get("/greeting")
def read_greeting(name: str):
    return {"Hello, hello ": name}

@app.post("/greet")
def greeting(name: str):
    return {"post, hello ": name}


# 1. Define your data schema using a Pydantic model
class Item(BaseModel):
    name: str
    description: str | None = None  # Optional field
    price: float
    tax: float | None = None  # Optional field

# 3. Create the POST endpoint using the @app.post decorator
@app.post("/items/")
async def create_item(item: Item):
    # 'item' is automatically parsed and validated as an Item object

    # Example processing: calculate a total price
    total_price = item.price
    if item.tax:
        total_price += item.tax
    print(item.name)
    return {
        "message": "Item created successfully",
        "data": item,
        "total_calculated_price": total_price
    }


# class Student(BaseModel):
#     id: int
#     name: str
#     age: int
#     gender: str
#     fav: str | None = None  # Optional field

# @app.post("/student/add")
# async def create_student(student: Student):
#     """
#     TODO: Insert the student data into database.
#     :param student:
#     :return:
#     """
#     print(student)
#     return {
#         "message": "Student created successfully!",
#         "data": student
#     }
#
# @app.post("/student/update")
# async def update_student(student: Student):
#     """
#     TODO: update the student data by id.
#     :param student:
#     :return:
#     """
#     print(student)
#
#     return {
#         "message": "Student update successfully!",
#         "data": student
#     }
#
#
# @app.get("/student/{id}")
# async def get_student(id: int):
#     print("input id: ", id)
#     if id == 1001:
#         return {
#             "message": "ok",
#             "data": {
#                 "id":"1001",
#                 "name" : "Grace",
#                 "age" : 14,
#                 "gender": "female",
#                 "fav": "singing, dancing"
#             },
#             "any": {
#                 "say something" : "everything",
#             }
#         }
#     else:
#         return {
#             "message": "student not found",
#             "data": {}
#         }
#
#
# @app.delete("/student/{id}")
# async def delete_student(id: int):
#     print("input id: ", id)
#     return{
#         "message": "Student deleted successfully",
#         "data": {}
#     }
#
#
# @app.get("/student-list")
# async def get_student_list():
#     """
#     TODO: query by name or age
#     :return:
#     """
#     return {
#         "message": "Student retrieved successfully",
#         "data": [
#             {
#                 "id": "1001",
#                 "name": "Grace",
#                 "age": 14,
#                 "gender": "female",
#                 "fav": "singing, dancing"
#             },
#             {
#                 "id": "1002",
#                 "name": "Samuel",
#                 "age": 15,
#                 "gender": "female",
#                 "fav": "singing, dancing"
#             },{
#                 "id":"1003",
#                 "name" : "Alex",
#                 "age" : 14,
#                 "gender": "male",
#                 "fav": "singing, dancing"
#             }
#
#         ]
#     }


class Classroom(BaseModel):
    id: int
    name: str

@app.post("/class/add")
async def create_class(classroom: Classroom):
    return {
        "message": "class created successfully",
        "data": classroom
    }

@app.post("/class/update")
async def update_class(classroom: Classroom):
    return {
        "message": "class update successfully",
        "data": classroom
    }

@app.get("/class/{id}")
async def get_class_list(id: int):
    if id == 1001:
        return {
            "message": "Class retrieved successfully",
            "data": {
                "id":"1001",
                "name" : "chuer1ban",
            }

        }
    else:
        return {
            "message": "Class not found",
            "data": {}
        }

@app.get("/class-list")
async def get_class_list():
    return {
        "message": "Class retrieved successfully",
        "data": [
            {
                "id": "1001",
                "name" : "chuer1ban",
            },
            {
                "id": "1002",
                "name" : "chuer2ban",
            },
            {
                "id": "1003",
                "name" : "chuer3ban",
            }
        ]
    }
@app.delete("/class/{id}")
async def delete_class(id: int):
    return {
        "message": "Class deleted successfully",
        "data": {}
    }


DB = Annotated[Session, Depends(get_db)]
@app.get("/students", response_model=list[StudentResponse])
def get_students(db: DB):
    return db.scalars(select(Student)).all()