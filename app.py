# from flask import Flask, render_template, request, redirect, url_for
# from flask_sqlalchemy import SQLAlchemy
# from datetime import datetime, timezone
# import os

# app = Flask(__name__)

# app.config["SECRET_KEY"] = os.environ.get(
#     "SECRET_KEY", "dev-secret"
# )

# # Local: SQLite
# # Render: PostgreSQL
# database_url = os.environ.get("DATABASE_URL")

# if database_url:
#     if database_url.startswith("postgres://"):
#         database_url = database_url.replace(
#             "postgres://", "postgresql://", 1
#         )

#     app.config["SQLALCHEMY_DATABASE_URI"] = database_url

# else:
#     app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///local.db"

# app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# db = SQLAlchemy(app)

from datetime import datetime, timezone
import os
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret")

# Local: SQLite
# Render: PostgreSQL
database_url = os.environ.get("DATABASE_URL")

if database_url:
    if database_url.startswith("postgres://"):
        database_url = database_url.replace("postgres://", "postgresql://", 1)

    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
else:
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///local.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# Phone number table
class PhoneSubmission(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    phone = db.Column(db.String(10), nullable=False)
    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )


# Button click table
class ButtonClick(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    button_name = db.Column(db.String(50), nullable=False)
    clicked_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )


# Create database tables
with app.app_context():
    db.create_all()


# SONG ROUTE: Save phone number
# @app.route('/song', methods=['GET', 'POST'])
# def song():

#     if request.method == 'POST':

#         phone = request.form.get('phone', '').strip()

#         # Validate Indian mobile number format
#         if not (len(phone) == 10 and
#                 phone.isdigit() and
#                 phone[0] in '6789'):

#             return "Invalid phone number! Go back and try again."

#         # Store number in PostgreSQL
#         new_number = PhoneSubmission(phone=phone)

#         db.session.add(new_number)
#         db.session.commit()

#         return redirect(url_for('success'))

#     return render_template('song.html')


# CONFESS ROUTE: Count button clicks
# @app.route('/confess', methods=['GET', 'POST'])
# def confess():

#     if request.method == 'POST':

#         new_click = ButtonClick(button_name='confess')

#         db.session.add(new_click)
#         db.session.commit()

#         return redirect(url_for('j2'))

#     return redirect(url_for('j2'))









@app.route("/")
def home():
    return render_template("intro.html")

@app.route("/con",methods=['GET','POST'])
def confess():
    if request.method == 'POST':
        new_click = ButtonClick(button_name='confess')
        
        db.session.add(new_click)
        db.session.commit()
        return render_template("confess.html")


    return render_template("confess.html")

@app.route("/newyear",methods=['GET','POST'])
def newyear():
    if request.method == 'POST':
            return render_template("newyear.html")
    
    
    return render_template("newyear.html")

@app.route("/num",methods=['GET','POST'])
def num():
     if request.method == 'POST':
          return render_template('num.html')

phone_numbers = []

# @app.route("/song",methods=['GET','POST'])
# def song():
#     if request.method == 'POST':
#         return render_template('song.html')
#         phone = request.form.get('phone', '')

#         # Validate phone number
#         if len(phone) == 10 and phone.isdigit() and phone[0] in '6789':

#             # Store phone number
#             phone_numbers.append(phone)

#             # Redirect to success page
#             return redirect(url_for('success'))

#     else:
#         return "Invalid phone number! <a href='/num'>Try Again</a>"


@app.route('/song', methods=['GET', 'POST'])
def song():

    if request.method == 'POST':

        phone = request.form.get('phone', '').strip()

        # Validate Indian mobile number format
        if not (len(phone) == 10 and
                phone.isdigit() and
                phone[0] in '6789'):

            return "Invalid phone number! Go back and try again."

        # Store number in PostgreSQL
        new_number = PhoneSubmission(phone=phone)

        db.session.add(new_number)
        db.session.commit()

        # return redirect(url_for('success'))

        return render_template('song.html')



@app.route("/pics",methods=['GET','POST'])
def pics():
     if request.method == 'POST':
          return render_template('pics.html')


@app.route('/j1',methods=['GET','POST'])
def j1():
    if request.method == 'POST':
          return render_template('j1.html')
     
@app.route('/w',methods=['GET','POST'])
def w():
    if request.method == 'POST':
          return render_template('w.html')    

@app.route('/j2',methods=['GET','POST'])
def j2():
    if request.method == 'POST':
          return render_template('j2.html')


if __name__ == "__main__":
    app.run(debug = True)