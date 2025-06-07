from flask import Blueprint, render_template, request, redirect, session, current_app
from werkzeug.security import generate_password_hash, check_password_hash
from helpers import apology, login_required

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["GET", "POST"])

#First route for register function
def register():
    #Check data user sent in
    if request.method == "POST":
        db = current_app.get_db()
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        #Check if all things fill in 
        if not username or not password or not confirmation:
            return apology("PLEASE FILL UP ALL BOXES!")
        
        #Check if the username is already taken
        if db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone():
            return apology("Username taken :(")
        
        #Password verification 
        if len(password) < 8 or len(password) > 20:
            return apology("Password must have between 8 to 20 characters")
        if not any(c.isdigit() for c in password):
            return apology("Password must have at least one number")
        if not any(c in "!@#$%^&*" for c in password):
            return apology("Password must have a special character")
        
        #Check if password and confirmation is same 
        if password != confirmation: 
            return apology("Password does not match confirmation")
        
        hash = generate_password_hash(password)
        db.execute("INSERT INTO users (username, hash) VALUES (?, ?)", (username, hash))
        db.commit()
        db.close()

        #Redirect to login page
        return redirect("/login")
    
    #GET request
    else: 
        return render_template("register.html")
    
#Login route
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    #Clear any old running sessions 
    session.clear()
    #POST
    if request.method == "POST":
        db = current_app.get_db()
        username = request.form.get("username")
        password = request.form.get("password")

        #Check if all fields filled 
        if not username or not password:
            return apology("PLEASE FILL IN ALL BOXES!")
        
        #Check if username exists 
        user = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if not user:
            return apology("Account does not exist")
        
        if not check_password_hash(user["hash"], password):
            return apology("Wrong password")

        session["user_id"] = user["id"]
        return redirect("/")
    
    #GET
    else:
        return render_template("login.html")
    

@auth_bp.route("/logout")
@login_required
def logout():
    session.clear()
    return redirect("/")

@auth_bp.route("/change", methods=["GET", "POST"])
def change():
    if request.method == "POST":
        db = current_app.get_db()
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")
        
        #Check if all fields filled in 
        if not username or not password or not confirmation:
            return apology("PLEASE FILL IN ALL BOXES")
        
        user = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if not user:
            return apology("Account does not exist")

        #Password verification 
        if len(password) < 8 or len(password) > 20:
            return apology("Password must have between 8 to 20 characters")
        if not any(c.isdigit() for c in password):
            return apology("Password must have at least one number")
        if not any(c in "!@#$%^&*" for c in password):
            return apology("Password must have a special character")
        
        #Ensure password and confirmation are the same
        if password != confirmation:
            return apology("Password does not match confirmation")
        
        #Do all of the updating 
        hash = generate_password_hash(password)
        db.execute("UPDATE users SET hash = ? WHERE username = ?", (hash, username))
        db.commit()
        db.close()

        #Return login
        return render_template("login.html")
    
    else:
        return render_template("change.html")


            
        


