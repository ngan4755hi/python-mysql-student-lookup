import os
from datetime import date
from dotenv import load_dotenv
from sqlalchemy import create_engine, ForeignKey, String, Date, select
from sqlalchemy.engine import URL
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session
load_dotenv()

class Base(DeclarativeBase): pass
class Grade(Base):
    __tablename__="grades"
    id: Mapped[int]=mapped_column(primary_key=True)
    name: Mapped[str]=mapped_column(String(20))
    code: Mapped[str]=mapped_column(String(5))
class ClassRoom(Base):
    __tablename__="classes"
    id: Mapped[int]=mapped_column(primary_key=True)
    class_name: Mapped[str]=mapped_column(String(20))
    grade_id: Mapped[int]=mapped_column(ForeignKey("grades.id"))
    grade: Mapped[Grade]=relationship()
class Student(Base):
    __tablename__="students"
    id: Mapped[int]=mapped_column(primary_key=True)
    student_code: Mapped[str]=mapped_column(String(20),unique=True)
    full_name: Mapped[str]=mapped_column(String(150))
    date_of_birth: Mapped[date]=mapped_column(Date)
    gender: Mapped[str]=mapped_column(String(10))
    class_id: Mapped[int]=mapped_column(ForeignKey("classes.id"))
    status: Mapped[str]=mapped_column(String(20),default="active")
    classroom: Mapped[ClassRoom]=relationship()

def engine():
    url=URL.create("mysql+pymysql",username=os.environ["DB_USER"],password=os.environ["DB_PASSWORD"],
        host=os.getenv("DB_HOST","127.0.0.1"),port=int(os.getenv("DB_PORT","3306")),
        database=os.getenv("DB_NAME","student_lookup_demo"),query={"charset":"utf8mb4"})
    return create_engine(url,pool_pre_ping=True)

if __name__=="__main__":
    with Session(engine()) as session:
        obj=Student(student_code="DEMO1098",full_name="Hoc sinh ORM",
            date_of_birth=date(2010,5,5),gender="Nam",class_id=1)
        session.add(obj); session.commit()                         # CREATE
        obj=session.scalar(select(Student).where(Student.student_code=="DEMO1098")) # READ
        print(obj.full_name,obj.classroom.class_name,obj.classroom.grade.name)
        obj.full_name="Hoc sinh ORM da sua"; session.commit()      # UPDATE
        session.delete(obj); session.commit()                     # DELETE demo row
