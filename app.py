import os
from dotenv import load_dotenv
from flask import Flask
from extensions import db


def create_app():
    load_dotenv()

    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev_secret")
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///portfolio.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["UPLOAD_FOLDER"] = os.path.join(app.root_path, "static", "uploads")

    db.init_app(app)

    # garante pasta uploads
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    # importa modelos e cria tabelas
    with app.app_context():
        from models import Project, ProjectImage, SiteSettings
        db.create_all()

    # regista blueprints
    from routes.public import public_bp
    from routes.auth import auth_bp
    from routes.admin import admin_bp

    app.register_blueprint(public_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
