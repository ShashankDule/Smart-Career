import os
from dotenv import load_dotenv
from flask import Flask
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()

def create_app(test_config=None):
    load_dotenv()
    app = Flask(__name__, instance_relative_config=True)
    app.config.update(SECRET_KEY=os.getenv("SECRET_KEY", "dev-only-change-me"), SQLALCHEMY_DATABASE_URI=os.getenv("DATABASE_URL", "sqlite:///smart-career.sqlite"), SQLALCHEMY_TRACK_MODIFICATIONS=False, MAX_CONTENT_LENGTH=5*1024*1024, DEBUG=os.getenv("FLASK_DEBUG", "0") == "1")
    if test_config: app.config.update(test_config)
    if app.config["SQLALCHEMY_DATABASE_URI"].startswith("postgres://"):
        app.config["SQLALCHEMY_DATABASE_URI"] = app.config["SQLALCHEMY_DATABASE_URI"].replace("postgres://", "postgresql://", 1)
    os.makedirs(app.instance_path, exist_ok=True)
    db.init_app(app); login_manager.init_app(app); csrf.init_app(app)
    login_manager.login_view = "auth.login"
    from . import models
    from .auth import bp as auth_bp
    from .main import bp as main_bp
    from .resume import bp as resume_bp
    from .jobs import bp as jobs_bp
    from .career import bp as career_bp
    from .account import bp as account_bp
    from .admin import bp as admin_bp
    app.register_blueprint(auth_bp); app.register_blueprint(main_bp)
    app.register_blueprint(resume_bp, url_prefix="/resume"); app.register_blueprint(jobs_bp, url_prefix="/jobs")
    app.register_blueprint(career_bp, url_prefix="/career"); app.register_blueprint(account_bp, url_prefix="/account")
    app.register_blueprint(admin_bp, url_prefix="/admin")
    with app.app_context():
        db.create_all()
        if not models.Job.query.first():
            for title, company, loc, skills in [("Junior Python Developer","Example Labs","Bengaluru","Python, Flask, SQL, REST API"),("Entry Level Data Analyst","Sample Analytics","Remote","Excel, SQL, Python, Power BI"),("Frontend Developer Intern","Demo Studio","Pune","HTML, CSS, JavaScript, React")]:
                db.session.add(models.Job(title=title, company=company, location=loc, required_skills=skills, description="Fictional demonstration listing. Verify vacancies with the employer.", source="Local demo data", url="https://example.com/careers"))
            db.session.commit()
    return app
