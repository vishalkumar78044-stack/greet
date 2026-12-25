from flask import Flask , render_template , request, url_for
import os




app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret")

@app.route("/")
def home():
    return render_template("intro.html")

@app.route("/con",methods=['GET','POST'])
def confess():
    if request.method == 'POST':
        return render_template("confess.html")


    return render_template("confess.html")

@app.route("/newyear",methods=['GET','POST'])
def newyear():
    if request.method == 'POST':
            return render_template("newyear.html")
    
    
    return render_template("newyear.html")
# @app.route("/form", methods=["GET","POST"])
# def form():
    
#     if request.method == "POST":
#         name = request.form.get("name")
#         clas = request.args.get("class")
#         print(clas)
#         Email = request.form.get("Email")
#         message = request.form.get("message")
#         return render_template("greet.html",name = name,clas = clas,Email=Email,message=message)
#     else:
#         return render_template("form.html")


if __name__ == "__main__":
    app.run(debug = True)