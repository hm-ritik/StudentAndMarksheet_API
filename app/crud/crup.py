from app.schemas.design import Create_Student , CreateMarksheet , ResponseMarksheet,TeacherResponse , TeacherCreate
from sqlalchemy.orm import Session 
from app.model.table import Student , Marksheet , Teachers
from app.core.security import password_verifying , password_hashing



def createstudent(post:Create_Student , db:Session):
        hashed_password=password_hashing(post.password)
        new_student=Student(
                name=post.name,
                course=post.course,
                role="student",
                mentor=post.mentor,
                password=hashed_password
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

def createteacher(post:TeacherCreate , db:Session):
        hashed_password=password_hashing(post.password)
        newuser=Teachers(
                name=post.name,
                role=post.role,
                section=post.section,
                password=hashed_password
        )
        db.add(newuser)
        db.commit()
        db.refresh(newuser)
        return newuser



        


