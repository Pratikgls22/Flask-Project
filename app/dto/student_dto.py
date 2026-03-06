from app.models.student_model import Student

def get_student_schema():
    from app import ma

    class StudentSchema(ma.SQLAlchemySchema):
        class Meta:
            model = Student
            load_instance = True

        id = ma.auto_field()
        name = ma.auto_field()
        email = ma.auto_field()
        password= ma.auto_field(load_only=True) # password not show in response
        age = ma.auto_field()
        role = ma.auto_field()

    class StudentResponseSchema(ma.SQLAlchemySchema):
        class Meta:
            model = Student
            load_instance = True

        id = ma.auto_field()
        name = ma.auto_field()
        email = ma.auto_field()
        age = ma.auto_field()
        role = ma.auto_field()

    class StudentUpdateSchema(ma.SQLAlchemySchema):
        class Meta:
            model = Student
            load_instance = True

        name = ma.auto_field()
        age = ma.auto_field()

    student_schema = StudentSchema()
    students_schema = StudentSchema(many=True)
    student_update_schema = StudentUpdateSchema()
    student_response_schema = StudentResponseSchema()
    return student_schema, students_schema, student_update_schema, student_response_schema

student_schema, students_schema, student_update_schema, student_response_schema = get_student_schema()