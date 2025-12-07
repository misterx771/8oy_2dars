from models import engine
from models import Course, Student
from sqlalchemy.orm import Session


def create_course(name: str):
    session = Session(bind=engine)
    course = Course(name=name)
    session.add(course)
    session.commit()

    return course


def get_courses():
    session = Session(bind=engine)
    courses = session.query(Course).all()

    return courses


def update_course(course_id: int, name: str = None):
    session = Session(bind=engine)
    course = session.query(Course).filter(Course.id == course_id).first()

    if course is not None:

        if name is not None:
            course.name = name

        session.commit()


def delete_course(course_id: int):
    session = Session(bind=engine)
    course = session.query(Course).filter(Course.id == course_id).first()

    if course is not None:
        session.delete(course)
        session.commit()


def add_student(course_id: int, name: str):
    session = Session(bind=engine)
    student = Student(name=name, course_id=course_id)

    session.add(student)
    session.commit()

    return student


def get_students(course_id: int):
    session = Session(bind=engine)
    students = session.query(Student).filter(Student.course_id == course_id).all()

    return students


def update_student(student_id: int, name: str = None, course_id: int = None):
    session = Session(bind=engine)
    student = session.query(Student).filter(Student.id == student_id).first()

    if student is not None:

        if name is not None:
            student.name = name

        if course_id is not None:
            student.course_id = course_id

        session.commit()
