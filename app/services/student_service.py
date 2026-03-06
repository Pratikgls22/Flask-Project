from werkzeug.security import generate_password_hash, check_password_hash

from app import db
from app.models.student_model import Student


def create_student(student):
    student.password = generate_password_hash(student.password)
    print("student : ", student)
    db.session.add(student)
    db.session.commit()
    return student

def authenticate_student(email, password):
    student =  Student.query.filter_by(email=email).first()
    print("service student :: ",student)
    if student and check_password_hash(student.password, password):
        return student

    return None

def get_all_students():
    return Student.query.all()

def get_student_by_id(student_id):
    return Student.query.get(student_id)

def update_student(student, data):
    for key, value in data.items():
        setattr(student, key, value)
    db.session.commit()
    return student

def delete_student(student_id):
    db.session.delete(student_id)
    db.session.commit()