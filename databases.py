from flask_sqlalchemy import SQLAlchemy 
from checker import current_datetime
now_ist= current_datetime()

db = SQLAlchemy()

class Tutor(db.Model):
    __tablename__ = "tutors"
    id = db.Column(db.Integer,primary_key = True )
    name = db.Column(db.String(20),nullable=False)
    tutor_id= db.Column(db.String(30),nullable=False,unique =True )
    password = db.Column(db.String(20),nullable=False)
    name_of_class =db.Column(db.String(20),nullable = False)

class Subject(db.Model):
    __tablename__  = "subjects"
    id = db.Column(db.Integer,primary_key=True)
    name= db.Column(db.String(20),nullable=False )
    subject_id = db.Column(db.String(20),nullable=False,unique=True)
    tutor = db.Column(db.String(20),nullable=False)
    teacher = db.Column(db.String(20),nullable =False)
    credits= db.relationship("Credit",backref="subjects",lazy=True)

class  Student(db.Model):
    __tablename__ = "students"
    id = db.Column(db.Integer,primary_key = True )
    name= db.Column(db.String(20),nullable=False )
    student_id = db.Column(db.String(20),nullable=False,unique=True)
    student_password = db.Column(db.String(20),nullable=False)
    tutor = db.Column(db.String(20),nullable=False)

class Attendance(db.Model):
    __tablename__ = "attendance"
    id = db.Column(db.Integer,primary_key = True )
    date = db.Column(db.String(12),nullable=False)
    tutor = db.Column(db.String(20),nullable=False)
    subject = db.Column(db.String(20),nullable=False)
    student = db.Column(db.String(20),nullable=False)
    status=db.Column(db.String(20),nullable=False)

class Mark(db.Model):
    __tablename__ ="marks"
    id = db.Column(db.Integer,primary_key = True)
    tutor = db.Column(db.String(20),nullable=False)
    subject = db.Column(db.String(20),nullable =False)
    student_id = db.Column(db.String(20),nullable =False )
    subject_marks = db.Column(db.String(3),nullable=False)
    exam_type = db.Column(db.String(20),nullable=False)

class Credit(db.Model):
    __tablename__ = "credits"
    id =db.Column(db.Integer,primary_key=True)
    hours = db.Column(db.Integer,nullable=False)
    hours_credit_points = db.Column(db.Integer,nullable=False)
    assignments=db.Column(db.Integer,nullable=False)
    ass_credit_points=db.Column(db.Integer,nullable=False)
    related_subject = db.Column(db.Integer,db.ForeignKey("subjects.id"),nullable=False)

class Assignment(db.Model):
    __tablename__ = "assignments"
    id= db.Column(db.Integer,primary_key=True)
    tutor =db.Column(db.String(20),nullable=False)
    subject=db.Column(db.String(20),nullable=False)
    date=db.Column(db.String(13),nullable=False)
    assignment_id=db.Column(db.String(60),nullable=False)
    assignment_path=db.Column(db.String(255),nullable=False)

class Assignment_submit(db.Model):
    __tablename__ = 'assignment_submit'
    id=db.Column(db.Integer,primary_key=True)
    tutor=db.Column(db.String(20),nullable=False)
    student_id=db.Column(db.String(20),nullable=False)
    subject=db.Column(db.String(20),nullable=False)
    assignment_id= db.Column(db.String(60),nullable=False)
    submit_date = db.Column(db.String(20),nullable=False)
    assignment_path=db.Column(db.String(255),nullable=False)
       
class Calendar(db.Model):
    __tablename__ ="calendar"
    id = db.Column(db.Integer, primary_key=True)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    event_name = db.Column(db.String(100), nullable=False)
    is_holiday = db.Column(db.Boolean, default=False)
    description = db.Column(db.String(200))

class Exam_calendar(db.Model):
    __tablename__ = "exam_calendar"
    id = db.Column(db.Integer, primary_key=True)
    tutor = db.Column(db.String(20),nullable=False)
    exam_date = db.Column(db.Date, nullable=False)
    exam_name = db.Column(db.String(100), nullable=False)
    exam_type = db.Column(db.String(20),nullable=False)
    description = db.Column(db.String(200))

class Notice_tutor(db.Model):
    __tablename__ = "notice_tutor"
    id= db.Column(db.Integer,primary_key=True)
    timestamp = db.Column(db.DateTime,nullable=False,default=now_ist)
    notice = db.Column(db.String(255),nullable=False)
    tutor=db.Column(db.String(20),nullable=False)

class Notice_student(db.Model):
    __tablename__= "notice_student"
    id= db.Column(db.Integer,primary_key=True)
    timestamp = db.Column(db.DateTime,nullable=False,default=now_ist)
    notice = db.Column(db.String(255),nullable=False)
    tutor=db.Column(db.String(20),nullable=False)
    student_id = db.Column(db.String(20),nullable=False)




   





