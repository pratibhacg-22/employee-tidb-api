from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import pymysql
import os

# Load .env
load_dotenv()

app = FastAPI(
    title="Employee CRUD API",
    description="FastAPI + TiDB CRUD Operations",
    version="1.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Database Connection
def get_connection():
    return pymysql.connect(
        host=os.getenv("HOST"),
        port=int(os.getenv("PORT")),
        user=os.getenv("USER"),
        password=os.getenv("PASSWORD"),
        database=os.getenv("DATABASE")
    )

# Pydantic Model
class Employee(BaseModel):
    emp_id: int
    emp_name: str
    department: str
    salary: float


# Home API
@app.get("/")
def home():
    return {"message": "Employee API Connected to TiDB"}


# Get All Employees
@app.get("/employees")
def get_all_employees():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employee")

    data = cursor.fetchall()

    conn.close()

    return data


# Get Single Employee
@app.get("/employee/{emp_id}")
def get_employee(emp_id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM employee WHERE emp_id=%s",
        (emp_id,)
    )

    employee = cursor.fetchone()

    conn.close()

    if employee:
        return employee

    raise HTTPException(
        status_code=404,
        detail="Employee Not Found"
    )


# Insert Employee
@app.post("/employee")
def add_employee(emp: Employee):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO employee
        (emp_id, emp_name, department, salary)
        VALUES (%s,%s,%s,%s)
        """,
        (
            emp.emp_id,
            emp.emp_name,
            emp.department,
            emp.salary
        )
    )

    conn.commit()
    conn.close()

    return {"message": "Employee Added Successfully"}


# Update Employee
@app.put("/employee/{emp_id}")
def update_employee(emp_id: int, emp: Employee):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE employee
        SET emp_name=%s,
            department=%s,
            salary=%s
        WHERE emp_id=%s
        """,
        (
            emp.emp_name,
            emp.department,
            emp.salary,
            emp_id
        )
    )

    conn.commit()

    count = cursor.rowcount

    conn.close()

    if count == 0:
        raise HTTPException(
            status_code=404,
            detail="Employee Not Found"
        )

    return {"message": "Employee Updated"}


# Delete Employee
@app.delete("/employee/{emp_id}")
def delete_employee(emp_id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM employee WHERE emp_id=%s",
        (emp_id,)
    )

    conn.commit()

    count = cursor.rowcount

    conn.close()

    if count == 0:
        raise HTTPException(
            status_code=404,
            detail="Employee Not Found"
        )

    return {"message": "Employee Deleted"}
