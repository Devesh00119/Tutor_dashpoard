from  flask import Blueprint,request,redirect,render_template,session,url_for,flash
from databases import db,Tutor, Student
from werkzeug.security import generate_password_hash,check_password_hash

login_bp = Blueprint("login_bp",__name__)

@login_bp.route("/",methods=["POST","GET"])
def login():
    if request.method == "POST":
        user = request.form["user_id"].strip()
        password= request.form['password'].strip()
        tutor = Tutor.query.filter_by(tutor_id = user).first()
        student = Student.query.filter_by(student_id=user).first()
        if tutor:
            if not tutor.password==password:
                flash("Password does not match","error")
                return redirect(url_for("login_bp.login"))
            session['user_id'] = user
            session['role'] = "Tutor"
            return redirect(url_for("tutor_home_bp.tutor_home"))
        elif student:
            if not student.student_password==password:
                flash("Password does not match","error")
                return redirect(url_for("login_bp.login"))
            session['user_id'] =user
            session['role'] = "Student"
            return redirect(url_for("student_bp.s_home"))
        else:
            return redirect(url_for("login_bp.login"))

    else:
        return render_template("login.html")
    
@login_bp.route("/sign_up",methods=["GET","POST"])
def sign_in():
    if request.method =="POST":
        name = request.form['name'].strip().capitalize()
        tutor_id = request.form['tutor_id'].strip()
        password = request.form['password'].strip()
        class_name  = request.form['class_name'].strip().capitalize()

        tutor = Tutor.query.filter_by(tutor_id=tutor_id).first()
        if tutor:
            flash("Tutor id already exist","error")
            return redirect(url_for("login_bp.sign_in"))
        tutor = Tutor(name=name,
                      tutor_id=tutor_id,
                      password=password,
                      name_of_class=class_name)
        db.session.add(tutor)
        db.session.commit()
        flash("You are registered successfully","success")
        return redirect(url_for("login_bp.login"))
    else:
        return render_template("sign_in.html")


