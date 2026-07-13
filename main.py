from fastapi import FastAPI,status,Response,Depends
from pydantic import BaseModel,Field
from database import engine,get_db
from sqlalchemy.orm import Session
import models 


app=FastAPI()

models.Base.metadata.create_all(bind=engine)


class CreatSections(BaseModel):
    subject_name:str |None=None
    class_code:str|None=None
    teacher_name:str|None=None
    student_count:int=Field(...,gt=1)
    
    
def make_respone(
    statusCode:int,
    error:str,
    message:str,
    data=None
):
    return{
        "statusCode":statusCode,
        "error":error,
        "message":message,
        "data":data
        
        
    }
    
    
@app.get("/",status_code=status.HTTP_200_OK)
def test_sv():
    return make_respone(200,None,"API đang chạy",None)


@app.get("/class-sections",status_code=status.HTTP_200_OK)
def get_class_sections(db:Session=Depends(get_db)):
    class_sections=db.query(models.ClassSections).all()
    return make_respone(200,None,"Lấy danh sách lớp học thành công!",class_sections)

@app.get("/class-sections",status_code=status.HTTP_200_OK)
def get_class_section_by_subject(response:Response,subject_name:str|None=None,db:Session=Depends(get_db)):
    query=db.query(models.ClassSections)
    if query is not None:
        query=query.filter(models.ClassSections.subject_name.like(f"%{subject_name}%"))
    
    class_sections=query.all()
    return make_respone(200,None,"Lấy danh sách lớp học thành công",class_sections)


@app.get("/class-sections/{section_id}",status_code=status.HTTP_200_OK)
def get_class_section_by_id(section_id:int,response:Response,db:Session=Depends(get_db)):
    class_section=db.query(models.ClassSections).filter(models.ClassSections.id==section_id).first()
    if class_section is None:
        response.status_code=status.HTTP_404_NOT_FOUND
        return make_respone(404,"NOT FOUND","Không tìm thấy mã học phần trong hệ thống",None)
    return make_respone(200,None,"Lấy thông tin lớp học thành công!",class_section)


@app.post("/class-sections",status_code=status.HTTP_201_CREATED)
def create_class(payload:CreatSections,response:Response,db:Session=Depends(get_db)):
    class_section=payload.model_dump(exclude_unset=True,exclude_none=True)
    try:
        new_class=models.ClassSections(**class_section)
        db.add(new_class)
        db.commit()
        db.refresh(new_class)
        return make_respone (201,None,"Thêm dữ liệu thành công",new_class)
    except Exception as e:
        db.rollback()
        response.status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        return make_respone(500,str(e),"Lỗi hệ thống!",None)
    
@app.put("/class-sections/{section_id}",status_code=status.HTTP_200_OK)
def update_class(section_id:int,response:Response,payload:CreatSections,db:Session=Depends(get_db)):
    class_section=db.query(models.ClassSections).filter(models.ClassSections.id==section_id).first()
    if class_section is None:
        response.status_code=status.HTTP_404_NOT_FOUND
        return make_respone(404,"NOT FOUND","Không tìm thấy mã học phần trong hệ thống!",None)
    try:
        pass
    except Exception as e:
        db.rollback()
        response.status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        return make_respone(500,str(e),"Lỗi hệ thống!",None)
    

@app.delete("/class-sections/{section_id}",status_code=status.HTTP_200_OK)
def delete_class(section_id:int,response:Response,db:Session=Depends(get_db)):
    class_data=db.query(models.ClassSections).filter(models.ClassSections.id==section_id).first()
    if class_data is None:
        response.status_code=status.HTTP_404_NOT_FOUND
        return make_respone(404,"NOT FOUND","Không tìm thấy mã học phần trong hệ thống!",None)
    try:
        db.delete(class_data)
        db.commit()
        return make_respone(200,None,"Xóa lớp thành công",None)
    except Exception as e:
        db.rollback()
        response.status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        return make_respone(500,str(e),"Lỗi hệ thống!",None)
    
