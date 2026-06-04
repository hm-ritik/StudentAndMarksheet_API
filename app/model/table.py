from app.core.database import Base , engine
from sqlalchemy import Integer , String , Column   , ForeignKey


class  Student(Base):
    __tablename__="students"
    id=Column(Integer , primary_key=True, index=True , autoincrement=True)
    name=Column(String , nullable=False )
    course=Column(String , nullable=False)
    mentor=Column(String , nullable=False)

class Marksheet(Base):
    __tablename__="marksheet"
    id=Column(Integer , primary_key=True, index=True , autoincrement=True)
    student_id=Column(Integer , ForeignKey("students.id") , nullable=False)
    Maths_marks=Column(Integer)
    DBMS_marks=Column(Integer)
    OS_marks=Column(Integer)
    OOP_marks=Column(Integer)



