from flask import Flask,render_template,redirect,url_for,request
import sqlite3 as sql
app=Flask(__name__)

# # @app.route("/")
# @app.route("/home/name")
# def home():
#     name="guna"
#     # return "<h1>Hello home page</h1>"
#     return render_template("./home.html",name=name)

# @app.route("/contacts")
# def con():
#     # return "<h1>Hello home page</h1>"
#     return render_template("./contacts.html")

# # @app.route("/temple")
# # def helo():
# #     # return "<h1>Hello home page</h1>"
# #     return render_template("./temple.html")

# # if __name__=="__main__":
# #     # app.run()
# #     app.run(debug=True)
    
# @app.route("/login/<name>/<int:age>")
# def login(name,age):
#     if age>18:
#         return redirect("/contacts")
#     else:
#         # return"<h2>login Failed</h2>"
#         return redirect("/")

# # @app.route("/register")
# # def register():
# #     return render_template("register.html")
# # @app.route("/login/<name>/<age>")
# # def login(name,age):
# #     if int(age)>=18:
# #         return redirect(url_for("home"))
# #     else:
# #         return redirect("/register")
        


# # @app.route("/varaiable")
# # def variable():
# #     name='gunasekaran'
# #     return render_template('home.html',name=name)

# @app.route("/admin")
# def admin():
#     return"<h2>welcome to admin page<h2>"
# @app.route("/user")
# def user():
#     return"<h2>welcome to user page<h2>"
# @app.route("/manager/<name>")
# def manager(name):
#     return f"<h2>welcome {name} manager page<h2>"
# @app.route("/Tl")
# def tl():
#     return"<h2>welcome to Team page<h2>"
# @app.route ("/input/<roll>/<name>")
# def input(roll,name):
#     if roll=="admin":
#         return redirect(url_for("admin",name=name))
#     elif roll=="user":
#         return redirect(url_for("user",name=name))
#     elif roll=="manager":
#         return redirect(url_for("manager",name=name))
#     elif roll=="Tl":
#         return redirect(url_for("Tl",name=name))
#     else:
#         return "<h2>Enter valid Name<h2>"

# @ app.route('/variable')
# def varaible():
#     return render_template('flow_control.html',stu=stu)

# stu={ '1':{'name':'guna',
#       'age':25,
#       'mark':95},
#      '2':{'name':'libin',
#           'age':22,
#            'mark':97}
# }


            
        

# # if __name__=='__main__':
# #     app.run(debug=True)
#     #  app.run(host='0.0.0.0',port=9000)


# @app.route("/")
# @app.route("/home2")
# def home2():
#     return render_template("home2.html")

# @app.route("/contact")
# def contact():
#     return render_template("contact.html")

# @app.route("/about")
# def about():
#     return render_tenmplate("about.html")




# @app.route("/")
# def form():
#     return render_template("register.html")

# @app.route("/")
# def loginpage():
#     return render_template("home.html")

# # @app.route("/welcome")
# # def welcome():
# #     return render_template("welcome.html")
# @app.route("/login",methods=["post"])
# def login():
#     name=request.form.get("name")
#     return render_template("Register.html",name=name)
# @app.route("/register")
# def register():
#     name=request.form.get("name") #Error
#     password=request.form.get("pass") #None
#     confirm_password=request.form.get("c_psw")
#     email=request.form.get("email")
    
#     # if not name or not password or not confirm_password or not email:
#     #     return "❌ All Values are Required"
#     # if len(name)<=3:
#     #     return "❌ Your Name must be 3 characters"
#     # if len(password)<=3:
#     #     return "❌ The Password is must be 4 values"
#     # if password!=confirm_password:
#     #     return "❌ The Password is mismatch"
#     # if "@" not in email or "." not in email:
#     #     return "❌ Enter Valid Email"
#     return render_template("home.html",name=name,password=password)
# @app.route("/")
# def ends():
#     return render_template("ends.html")


# @app.route("/home",methods=["post"])
# def home():
#     name=request.form.get("username")
#     password=request.form.get("password")
#     con=sql.connect("student1_db.db")
#     cur=con.cursor()
#     cur.execute("insert into student(name,password)values(?,?)",(name,password))
#     cur.execute('select * from student')
#     rows=cur.fetchall()
#     con.commit()
#     con.close()
#     return render_template("index.html",rows=rows)

# @app.route("/")
# def layout():
#     con=sql.connect("student_db.db")
#     con.row_factory=sql.Row
#     cur=con.cursor()
#     cur.execute("select * from user")
#     data=cur.fetchall()
#     con.commit()
#     return render_template("layout_sql.html",datas=data)


# @app.route("/get")
# def get():
#     return render_template("add_user.html")
    
    
# @app.route("/add",methods=["POST"])
# def add():
#     if request.method=='POST':
#         name=request.form.get("username")
#         email=request.form.get("email")
    
#         con=sql.connect("student_db.db")
#         con.row_factory=sql.Row
#         cur=con.cursor()
#         cur.execute("insert into user(username,email) values(?,?)",(name,email))
#         con.commit()
#     # con.close()
#     # return render_template("layout_sql.html")
#     return redirect("/")


# @app.route("/")
# def layout():
#     con=sql.connect("student_db.db")
#     con.row_factory=sql.Row
#     cur=con.cursor()
#     cur.execute("select * from users")
#     data=cur.fetchall()
#     con.commit()
#     return render_template("layout.html",data=data)


# @app.route("/get")
# def get():
#     return render_template("add_user.html")
    
    
# @app.route("/add",methods=["POST"])
# def add():
#     if request.method=='POST':
#         name=request.form.get("username")
#         email=request.form.get("email")
    
#         con=sql.connect("student_db.db")
#         con.row_factory=sql.Row
#         cur=con.cursor()
#         cur.execute("insert into users(username,email) values(?,?)",(name,email))
#         con.commit()
#     # con.close()
#     # return render_template("layout_sql.html")
#     return redirect("/")


@app.route("/")
def reg():
    return render_template("home.html")

@app.route("/login",methods=["POST"])
def login():
    return render_template("login.html")

@app.route("/home",methods=["POST"])
def home():
    # return "<h1>welcome</h1>"
    return render_template("home.html")

# @app.route("/")
# def home():
#     return "<h2>Welcome!</h2><p><a href='/register'>Go to Register Form</a></p>"

# @app.route("/register",methods=["GET","POST"])
# def register():
#     if request.method == "POST":
#         # Get form data
#         first_name = request.form.get("first_name")
#         last_name = request.form.get("last_name")
#         password = request.form.get("password")
#         confirm_password = request.form.get("confirm_password")
#         gender = request.form.get("gender")

#         # Simple check (add real validation later)
#         if password != confirm_password:
#             return "<h3 style='color:red;'>Passwords do not match!</h3><a href='/register'>Try again</a>"

#         # Print to terminal (or save to DB later)
#         print(f"Registered: {first_name} {last_name} | Gender: {gender}")

#         return f"<h2>Registration Successful!</h2><p>Welcome, {first_name} {last_name}.</p><a href='/'>Back to Home</a>"

#     return render_template("register_1.html")

if __name__ == "__main__":
    app.run(debug=True)




