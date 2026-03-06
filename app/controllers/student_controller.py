from flask import request, jsonify, current_app
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from flask_smorest import Blueprint
from app.dto.auth_dto import auth_response_schema, auth_request_schema
from app.dto.student_dto import student_schema, students_schema, student_update_schema
from app.services import student_service
from app.utils.role_decorator import role_required

# student_bp = Blueprint('student_bp', __name__, url_prefix='/student ')
student_blp = Blueprint("Students", "students", url_prefix='/student', description="Student CRUD Operations")

# CREATE
# @student_bp.route('/', methods=['POST'])
@student_blp.route('/', methods=['POST'])
@student_blp.arguments(student_schema)
def create_student(data):
    # data = request.get_json()
    print("data : ", data)
    student = student_service.create_student(data)
    return student_schema.jsonify(student), 201

# LOGIN
@student_blp.route('/login', methods=['POST'])
@student_blp.arguments(auth_request_schema)
def login(data):
    # data = request.get_json()
    # if not data:
    #     return jsonify({'message': 'Invalid request'}), 400

    email = data.get("email")
    password = data.get("password")
    if not email or not password:
        return jsonify({'message': 'Email and Password are required'}), 400

    print("email : ", email)
    print("password : ", password)
    student = student_service.authenticate_student(email, password)

    if not student:
        return jsonify({'message': 'Invalid credentials'}), 401

    access_token = create_access_token(
        identity=str(student.id),
        additional_claims={"role": student.role}
    )

    response_data = {
        'access_token': access_token,
        'expires_in': int(current_app.config['JWT_ACCESS_TOKEN_EXPIRES'].total_seconds()),
        'user': {
            'id': student.id,
            'name': student.name,
            'role': student.role
        }
    }
    return auth_response_schema.jsonify(response_data), 200

# PROFILE
@student_blp.route('/profile', methods=['GET'])
@student_blp.doc(security=[{"BearerAuth": []}])
@jwt_required()
def profile():
    user_id = get_jwt_identity()
    student = student_service.get_student_by_id(user_id)

    return student_schema.jsonify(student)

# READ ALL
@student_blp.route('/', methods=['GET'])
@student_blp.doc(security=[{"BearerAuth": []}])
@jwt_required()
@role_required("admin")
def get_all_students():
    students = student_service.get_all_students()
    return students_schema.jsonify(students)

# READ ONE
@student_blp.route('/<int:student_id>', methods=['GET'])
@student_blp.doc(security=[{"BearerAuth": []}])
@jwt_required()
def get_student(student_id):
    student = student_service.get_student_by_id(student_id)
    if not student:
        return jsonify({'message': 'student not found'}), 404
    return student_schema.jsonify(student)

# UPDATE
@student_blp.route('/<int:student_id>', methods=['PUT'])
@student_blp.arguments(student_update_schema)
@student_blp.doc(security=[{"BearerAuth": []}])
@jwt_required()
def update_student(student_id):
    student = student_service.get_student_by_id(student_id)
    if not student:
        return jsonify({'message': 'student not found'}), 404

    data = student_update_schema.load(request.get_json(), partial=True)

    updated_student = student_service.update_student(student, data)
    return student_schema.jsonify(updated_student)

# DELETE
@student_blp.route('/<int:student_id>', methods=['DELETE'])
@student_blp.doc(security=[{"BearerAuth": []}])
@jwt_required()
@role_required("admin")
def delete_student(student_id):
    student = student_service.get_student_by_id(student_id)

    if not student:
        return jsonify({'message': 'student not found'}), 404

    student_service.delete_student(student)
    return jsonify({"message": f"Student with ID {student.id} Deleted Successfully "})