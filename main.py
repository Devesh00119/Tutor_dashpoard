from flask import render_template
from create_app import generate_app
from databases import db
app=generate_app()

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return render_template("login.html")


if __name__ =="__main__":
    app.run(debug=True)



