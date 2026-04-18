from flask import Flask
from flask_jwt_extended import JWTManager

from app.routes.auth import auth_bp
from app.routes.tasks import task
from app.config import Config
from app.database import db
from flask_migrate import Migrate
from app.routes.categories import category


def create_app():


    app= Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate = Migrate(app, db)

    Jwt = JWTManager(app)
    

    
    app.register_blueprint(auth_bp)
    app.register_blueprint(task)
    app.register_blueprint(category)


    with app.app_context():
        db.create_all()

    return app





