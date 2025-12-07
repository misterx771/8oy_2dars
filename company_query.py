from models import engine
from models import Company, Employee
from sqlalchemy.orm import Session


def create_company(name: str):
    session = Session(bind=engine)
    company = Company(name=name)
    session.add(company)
    session.commit()

    return company


def get_companies():
    session = Session(bind=engine)
    companies = session.query(Company).all()

    return companies


def update_company(company_id: int, name: str = None):
    session = Session(bind=engine)
    company = session.query(Company).filter(Company.id == company_id).first()

    if company is not None:

        if name is not None:
            company.name = name

        session.commit()


def delete_company(company_id: int):
    session = Session(bind=engine)
    company = session.query(Company).filter(Company.id == company_id).first()

    if company is not None:
        session.delete(company)
        session.commit()


def add_employee(company_id: int, fullname: str):
    session = Session(bind=engine)
    employee = Employee(fullname=fullname, company_id=company_id)

    session.add(employee)
    session.commit()

    return employee


def get_employees(company_id: int):
    session = Session(bind=engine)
    employees = session.query(Employee).filter(Employee.company_id == company_id).all()

    return employees


def update_employee(id, name=None, age=None, position=None):
    session = Session()
    emp = session.get(Employee, id)
    
    if emp is None:
        session.close()
        return None

    if name is not None:
        emp.name = name

    if age is not None:
        emp.age = age

    if position is not None:
        emp.position = position

    session.commit()
    updated_emp = {
        "id": emp.id,
        "name": emp.name,
        "age": emp.age,
        "position": emp.position
    }
    session.close()
    
    return updated_emp
