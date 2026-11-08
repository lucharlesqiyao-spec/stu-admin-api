from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


@app.get("/")
def read_root():
    return {
        "message": "Welcome to FastAPI application!"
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


class Student(BaseModel):
    id: int
    name: str
    age: int
    gender: str
    fav: str | None = None  # Optional field

@app.post("/student/")
async def create_student(student: Student):
    print(student)
    return {
        "message": "Student created successfully!",
        "data": student
    }












