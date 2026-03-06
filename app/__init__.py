from flask import Flask
from flask_jwt_extended import JWTManager
from flask_marshmallow import Marshmallow
from flask_migrate import Migrate
from flask_smorest import Api
from flask_sqlalchemy import SQLAlchemy
from app.config import Config

jwt = JWTManager()

db= SQLAlchemy()
ma = Marshmallow()
migrate = Migrate()
api = Api()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    ma.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    api.init_app(app)

    api.spec.components.security_scheme(
        "BearerAuth",
        {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT"
        }
    )

    # api.spec.options["security"] = [{"BearerAuth": []}]

    # from app.models.student_model import Student
    # with app.app_context():
    #     db.create_all()

    from app.controllers.student_controller import student_blp
    api.register_blueprint(student_blp)

    return app