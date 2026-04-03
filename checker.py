from flask import redirect,session,url_for
from functools import wraps
from datetime import datetime,date
import pytz

def login_required(f):
    @wraps(f)
    def wrapper(*args,**kwargs):
        if 'role' not in session:
            return redirect(url_for("login_bp.login"))
        return f(*args,**kwargs)
    return wrapper

def role_required(required_role):
    def decorator(f):
        @wraps(f)
        def wrapper(*args,**kwargs):
            if session['role'] != required_role:
                return redirect(url_for("login_bp.login"))
            return f(*args,**kwargs)
        return wrapper
    return decorator

def current_datetime():
    ist = pytz.timezone("Asia/Kolkata")
    now_ist = datetime.now(ist)
    return now_ist



