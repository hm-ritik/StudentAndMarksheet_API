from app.core.database import get_db , Base
from sqlalchemy.orm import Session
from app.schemas.design import ResponseMarksheet , Responsestudent , Create_Student , CreateMarksheet, TeacherResponse,TeacherCreate
from app.crud.crup import createmarksheet , createstudent , showmarksheet , showstudent , showstudents, createteacher
from fastapi import APIRouter , HTTPException , Depends

router=APIRouter()

@router.post("/student", response_model=Responsestudent)
def createpost(post:Create_Student , db:Session=Depends(get_db)):
    return createstudent(post , db)

@router.get("/student", response_model=list[Responsestudent])
def showallstudent(db:Session=Depends(get_db)):
    data= showstudents(db)
    if not data:
        raise HTTPException(status_code=404 , detail="Nothing  in the Database")
    return data

@router.get("/student{id}",response_model=Responsestudent)
def  show1student(id:int , db:Session=Depends(get_db)):
    data=showstudent(id , db)
    if not data:
        raise HTTPException(status_code=404 , detail="Nothing  in the Database")
    return data


@router.post("/marksheet", response_model=CreateMarksheet)
def makemarksheet(post:CreateMarksheet , db:Session=Depends(get_db)):
    return createmarksheet(post , db)

@router.get("/marksheet",response_model=ResponseMarksheet)
def showresults(id:int , db:Session=Depends(get_db)):
    data=showmarksheet(id , db)
    if not data:
        raise HTTPException(status_code=404 , detail="Nothing  in the Database")
    return data

@router.post("/teachers", response_model=TeacherResponse)
def maketeacher(post:TeacherCreate , db:Session=Depends(get_db)):
    user= createteacher(post , db)
    return user
