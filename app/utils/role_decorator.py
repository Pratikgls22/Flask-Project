from functools import wraps

from flask import jsonify
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from app.models.student_model import Student


def role_required(required_role):
    def wrapper(fn):
        @wraps(fn)
        def decorator(*args, **kwargs):
            verify_jwt_in_request()

            user_id = get_jwt_identity()
            user = Student.query.get(user_id)

            if not user:
                return jsonify({'message': 'user not exist'}), 404

            if user.role != required_role:
                return jsonify({'message': 'Access forbidden'}), 403

            return fn(*args, **kwargs)
        return decorator
    return wrapper