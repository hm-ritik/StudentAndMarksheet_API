from pydantic import BaseModel

class Create_Student(BaseModel):
    name:str
    course:str
    mentor:str

class Responsestudent(BaseModel):
    id:int
    name:str
    course:str
    mentor:str
    

class CreateMarksheet(BaseModel):
    student_id:int
    Maths_marks:int
    DBMS_marks:int
    OS_marks:int
    OOP_marks:int

class ResponseMarksheet(BaseModel):
    name:str
    Maths_marks:int
    DBMS_marks:int
    OS_marks:int
    OOP_marks:int
    Average_marks:float
    Grade:str

    class Config:
        orm_mode = True

    


