from app.schemas.design import Create_Student , CreateMarksheet , ResponseMarksheet
from sqlalchemy.orm import Session 
from app.model.table import Student , Marksheet



def createstudent(post:Create_Student , db:Session):
        new_student=Student(
                name=post.name,
                course=post.course,
                mentor=post.mentor
        )
        db.add(new_student)
        db.commit()
        db.refresh(new_student)
        db.close()
        return new_student

def showstudents(db:Session):
        return db.query(Student).all()

def showstudent(id:int , db:Session):
        return db.query(Student).filter(Student.id==id).first()


def createmarksheet(post:CreateMarksheet , db:Session):
        new_marksheet=Marksheet(
                student_id=post.student_id,
                Maths_marks=post.Maths_marks,
                DBMS_marks=post.DBMS_marks,
                OS_marks=post.OS_marks,
                OOP_marks=post.OOP_marks             
        )
        db.add(new_marksheet)
        db.commit()
        db.refresh(new_marksheet)
        db.close()
        return new_marksheet

def showmarksheet(id:int , db:Session):
        obj=db.query(Marksheet).filter(Marksheet.student_id==id).first()
        Average=(obj.OS_marks+obj.DBMS_marks + obj.OOP_marks + obj.Maths_marks)/4
        if Average >= 8:
                grade= "A"
        elif Average>6 and Average<8:
                grade= "B"
        elif Average<6 and Average>4:
                grade= "C"
        else:
                grade= "F"
        obj2=db.query(Student).filter(Student.id==id).first()        
        return {
        "name":obj2.name,
        "Maths_marks":obj.Maths_marks,
        "DBMS_marks":obj.DBMS_marks,
        "OS_marks":obj.OS_marks,
        "OOP_marks":obj.OOP_marks,
        "Average_marks":Average,
        "Grade":grade
        }


        


