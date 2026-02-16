from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import date

app = FastAPI()

# In-memory database
employees_db = []

# Employee Model
class Employee(BaseModel):
    id: int
    first_name: str
    last_name: str
    dob: date
    gender: str

@app.get("/")
def home():
    return {"message": "Employee API running 🚀"}

# POST - Add Employee
@app.post("/employees/", response_model=Employee)
def create_employee(employee: Employee):
    # Check if employee ID already exists
    for emp in employees_db:
        if emp.id == employee.id:
            raise HTTPException(status_code=400, detail="Employee ID already exists")
    
    employees_db.append(employee)
    return employee

# GET - All Employees
@app.get("/employees/", response_model=List[Employee])
def get_employees():
    return employees_db

# GET - Employee by ID
@app.get("/employees/{employee_id}", response_model=Employee)
def get_employee(employee_id: int):
    for emp in employees_db:
        if emp.id == employee_id:
            return emp
    raise HTTPException(status_code=404, detail="Employee not found")
