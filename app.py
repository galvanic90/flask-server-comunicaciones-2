from flask import Flask, render_template, request, redirect, url_for
from models import db, User

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # Avoids a warning

db.init_app(app)
with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/check")
def check():
    return "<h1>The app is alive! :D</h1>"

@app.route("/survey")
def survey():
    return render_template("survey.html")

@app.route("/submit", methods=["POST"])
def user_info():

    fullname = request.form.get("fullname")
    email = request.form.get("email")
    age = request.form.get("age")
    if fullname != "" and email != "" and age != "":
        new_user = User(fullname=fullname, email=email, age=int(age))
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('results'))

@app.route("/results")
def results():
    users = User.query.all()
    return render_template("results-table.html", users=users)

@app.route('/delete/<int:id>')
def delete_user(id): 
    data = User.query.get(id)
    db.session.delete(data)
    db.session.commit()
    return redirect('/') 

if __name__ == '__main__':    
    app.run(debug=True)