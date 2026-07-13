from sqlalchemy import Column,String,Integer
from database import Base

class ClassSections(Base):
    __tablename__="class_sections"
    
    id=Column(Integer,primary_key=True,index=True)
    subject_name=Column(String(50),nullable=False,index=True)
    class_code=Column(String(50),nullable=False,index=True)
    teacher_name=Column(String(50),nullable=False)
    student_count=Column(Integer,nullable=False)