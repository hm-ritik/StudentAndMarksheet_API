from pydantic import BaseModel


class Login(BaseModel):
    name:str
    password:str

class TeacherCreate(BaseModel):
    name:str
    role:str
    section:str
    password:str
class TeacherResponse(BaseModel):
    id:int
    name:str
    role:str
    section:str


class Create_Student(BaseModel):
    name:str
    course:str
    mentor:str
    password:str

class Responsestudent(BaseModel):
    id:int
    name:str
    course:str
    role:str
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

    

    


