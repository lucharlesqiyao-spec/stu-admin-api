你现在的项目是 `stu-admin-api`，我建议使用 **FastAPI + SQLAlchemy + PyMySQL + MySQL**。

这套组合适合学生管理系统（Student Management System），以后你想添加学生、修改学生信息、删除学生，都可以直接操作 MySQL 数据库。

我给你一个可以运行的完整示例，包括：

1. 安装 MySQL 连接依赖
2. 配置 FastAPI 与 MySQL 的连接
3. 创建一个 `students` 数据表
4. 编写添加、查询、修改和删除学生的 API
5. 使用 Swagger UI 测试 API

## **一、项目结构**

建议把项目整理成这样：

```
stu-admin-api/
│
├── .venv/
├── main.py
├── database.py
├── models.py
├── schemas.py
├── .env
└── requirements.txt
```

各文件的作用：

| 文件                 | 作用           |
| ------------------ | ------------ |
| `main.py`          | FastAPI 接口   |
| `database.py`      | MySQL 连接配置   |
| `models.py`        | 定义数据库表       |
| `schemas.py`       | 定义请求与响应的数据格式 |
| `.env`             | 保存数据库连接信息    |
| `requirements.txt` | Python 项目依赖  |

## **二、安装依赖**

你已经进入了虚拟环境 `(.venv)`，直接在 PyCharm Terminal 里执行：

```
pip install fastapi uvicorn sqlalchemy pymysql cryptography python-dotenv
```

这里最重要的是：

- **SQLAlchemy**：Python ORM，用 Python 类操作数据库。
- **PyMySQL**：MySQL 数据库驱动。
- **python-dotenv**：从 `.env` 文件读取数据库配置。

然后保存依赖：

```
pip freeze > requirements.txt
```

## **三、创建 MySQL 数据库**

先确保你的 MySQL Server 已经安装并启动。

在 MySQL Workbench 或 MySQL 命令行执行：

```
CREATE DATABASE stu_admin
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

我们将创建一张 `students` 表：

| id | name  | age | gender |
| -- | ----- | --- | ------ |
| 1  | Tom   | 15  | Male   |
| 2  | Alice | 16  | Female |

其中 `id` 是主键（Primary Key），会自动递增。

接下来用 SQLAlchemy 自动创建这张表，不需要手动写 `CREATE TABLE`。

## **四、配置数据库连接**

1\. 创建 `.env`

```
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=stu_admin
```

把 `your_password` 改成你的 MySQL 密码。

注意：`.env` 里面有密码，不要上传到 GitHub。在 `.gitignore` 中加入：

```
.env
.venv/
__pycache__/
```

2\. 创建 `database.py`

```
import osfrom dotenv import load_dotenvfrom sqlalchemy import create_engine, URLfrom sqlalchemy.orm import sessionmaker, DeclarativeBaseload_dotenv()DATABASE_URL = URL.create(    drivername="mysql+pymysql",    username=os.getenv("DB_USER"),    password=os.getenv("DB_PASSWORD"),    host=os.getenv("DB_HOST", "localhost"),    port=int(os.getenv("DB_PORT", "3306")),    database=os.getenv("DB_NAME"),    query={"charset": "utf8mb4"},)engine = create_engine(    DATABASE_URL,    pool_pre_ping=True)SessionLocal = sessionmaker(bind=engine)class Base(DeclarativeBase):    passdef get_db():    with SessionLocal() as db:        yield db
```

这里最重要的是 `get_db()`。

它是 FastAPI 的一个 **Dependency（依赖）**。每次 API 请求需要访问数据库时，FastAPI 会提供一个数据库 Session，并在使用结束后关闭它。这也是官方推荐的数据库依赖模式。

[image](https://www.google.com/s2/favicons?domain=https://fastapi.tiangolo.com\&sz=32)

FastAPI+1



## **五、定义 Students 表**

创建 `models.py`：

```
from sqlalchemy import Integer, Stringfrom sqlalchemy.orm import Mapped, mapped_columnfrom database import Baseclass Student(Base):    __tablename__ = "students"    id: Mapped[int] = mapped_column(        Integer, primary_key=True, autoincrement=True    )    name: Mapped[str] = mapped_column(String(100))    age: Mapped[int] = mapped_column(Integer)    gender: Mapped[str] = mapped_column(String(20))
```

这相当于 MySQL 中的：

```
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    gender VARCHAR(20) NOT NULL
);
```

## **六、定义数据格式**

创建 `schemas.py`：

```
from pydantic import BaseModel, ConfigDict, Fieldclass StudentCreate(BaseModel):    name: str    age: int = Field(ge=0)    gender: strclass StudentUpdate(StudentCreate):    passclass StudentResponse(StudentCreate):    id: int    model_config = ConfigDict(from_attributes=True)
```

这里区分了三种数据结构：

- `StudentCreate`：添加学生时，用户提交的数据。
- `StudentUpdate`：更新学生时，用户提交的数据。
- `StudentResponse`：返回给前端的数据，包含数据库生成的 `id`。

## **七、编写 FastAPI 接口**

打开你的 `main.py`，先备份原有代码，再加入下面的示例：

```
DB = Annotated[Session, Depends(get_db)]# 添加学生@app.post("/students", response_model=StudentResponse)def add_student(student: StudentCreate, db: DB):    new_student = Student(**student.model_dump())    db.add(new_student)    db.commit()    db.refresh(new_student)    return new_student# 查询所有学生@app.get("/students", response_model=list[StudentResponse])def get_students(db: DB):    return db.scalars(select(Student)).all()# 根据 ID 查询学生@app.get("/students/{student_id}", response_model=StudentResponse)def get_student(student_id: int, db: DB):    student = db.get(Student, student_id)    if student is None:        raise HTTPException(status_code=404, detail="Student not found")    return student# 修改学生@app.put("/students/{student_id}", response_model=StudentResponse)def update_student(    student_id: int,    data: StudentUpdate,    db: DB):    student = db.get(Student, student_id)    if student is None:        raise HTTPException(status_code=404, detail="Student not found")    for key, value in data.model_dump().items():        setattr(student, key, value)    db.commit()    db.refresh(student)    return student# 删除学生@app.delete("/students/{student_id}")def delete_student(student_id: int, db: DB):    student = db.get(Student, student_id)    if student is None:        raise HTTPException(status_code=404, detail="Student not found")    db.delete(student)    db.commit()    return {"message": "Student deleted successfully"}
```

这个示例使用同步 SQLAlchemy Session，因此接口使用普通的 `def`，而不是 `async def`。

## **八、运行并测试**

在项目目录执行：

```
uvicorn main:app --reload
```

然后打开：

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs?utm_source=chatgpt.com)

你会看到 FastAPI 自动生成的 Swagger UI。

可以测试以下五个 API：

**POST**

/students

添加学生

**GET**

/students

查询所有学生

**GET**

/students/{student_id}

按 ID 查询

**PUT**

/students/{student_id}

修改学生

**DELETE**

/students/{student_id}

删除学生

例如，测试 `POST /students`，输入：

```
{
  "name": "Tom",
  "age": 15,
  "gender": "Male"
}
```

成功后会返回类似：

```
{
  "id": 1,
  "name": "Tom",
  "age": 15,
  "gender": "Male"
}
```

这时再进入 MySQL Workbench，执行：

```
USE stu_admin;
SELECT * FROM students;
```

就可以看到刚才添加的学生。

## **九、理解整个工作流程**

**Swagger UI / 前端**

发送 HTTP 请求

**FastAPI**

main.py — 处理 API 请求

**SQLAlchemy**

database.py + models.py通过 PyMySQL 与数据库通信

**MySQL**

stu_admin → students

还有两点需要注意：

**第一，**`Base.metadata.create_all()`**&#x20;适合学习和初始建表。** 它不会自动修改已经存在的表结构。以后项目变大，建议使用 Alembic 管理数据库迁移。

**第二，生产环境不要长期使用 MySQL 的&#x20;**`root`**&#x20;账号。** 应该创建一个只拥有所需数据库权限的独立用户。

我还想确认一个问题：**你现在的&#x20;**`stu-admin-api`**&#x20;是已经写好了学生管理 API，还是刚刚创建的 FastAPI 项目？**

如果你已经写好了 `main.py`，我更建议保留你现有的接口结构，只把 MySQL 数据库连接加进去，而不是直接替换整个文件。