from sqlalchemy import create_engine, String, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    pass

class Course(Base):
    __tablename__ = 'course'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    students: Mapped[list['Student']] = relationship(back_populates='course')
    
    def __repr__(self):
        return self.name
    
class Student(Base):
    __tablename__ = 'student'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    course_id: Mapped[int] = mapped_column(ForeignKey('course.id'))
    course: Mapped["Course"] = relationship(back_populates="students")
    
    def __repr__(self):
        return self.name
    
class Company(Base):
    __tablename__ = "company"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))
    employees: Mapped[list["Employee"]] = relationship(back_populates="company")
    
    def __repr__(self):
        return self.name


class Employee(Base):
    __tablename__ = "employees"
    id: Mapped[int] = mapped_column(primary_key=True)
    fullname: Mapped[str] = mapped_column(String(120))
    company_id: Mapped[int] = mapped_column(ForeignKey("company.id"))
    company: Mapped["Company"] = relationship(back_populates="employees")  
    
    def __repr__(self):
        return self.fullname   
    
engine = create_engine("sqlite:///database.db")
Base.metadata.create_all(engine)

