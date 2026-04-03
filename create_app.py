from flask import Flask
from werkzeug.security import generate_password_hash
from databases import db
from login import login_bp
from tutor.tutor_home import tutor_home_bp
from tutor.tutor_student import tutor_student_bp
from students.student import student_bp
def generate_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///database.db"
    app.config['UPLOAD_FOLDER']='uploads'
    app.config['SUBMIT_FOLDER']='submits'
    secret_key = "helloguys123"
    app.secret_key =  generate_password_hash(secret_key)
    db.init_app(app)
    app.register_blueprint(login_bp,url_prefix="/login")
    app.register_blueprint(tutor_home_bp,url_prefix="/home")
    app.register_blueprint(student_bp,url_prefix="/s_home")
    app.register_blueprint(tutor_student_bp,url_prefix="/t_s_home")

    return app

