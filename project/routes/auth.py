from flask import Blueprint, render_template, request, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from project.helpers import apology
from project.models import db, User
from flask_login import login_user, logout_user, login_required, current_user
from sqlalchemy import select

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["GET", "POST"])

#First route for register function
def register():
    #Check data user sent in
    if request.method == "POST":
        username = request.form.get("username")
        email = request.form.get ("email")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        #Check if all things fill in 
        if not username or not email or not password or not confirmation:
            return apology("PLEASE FILL UP ALL BOXES!")
        
        #Check if the username is already taken
        if db.session.query(User).filter_by(username=username).first():
            return apology("Username taken :(")
        
        #Check if email is already registered
        if db.session.query(User).filter_by(email=email).first():
            return apology("Email already registered!")
        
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
        
        password_hash = generate_password_hash(password)
        new_user = User(username=username, email=email, password_hash=password_hash)
        db.session.add(new_user)
        db.session.commit()

        #Redirect to login page
        return redirect("/login")
    
    #GET request
    else: 
        return render_template("register.html")
    
#Login route
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    #POST
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        #Check if all fields filled 
        if not username or not password:
            return apology("PLEASE FILL IN ALL BOXES!")
        
        #Check if user exists
        user = db.session.query(User).filter_by(username=username).first()

        if not user:
            return apology("Account does not exist")
        
        if not check_password_hash(user.password_hash, password):
            return apology("Wrong password")
        
        login_user(user)
        return redirect("/")
    
    #GET
    else:
        return render_template("login.html")
    
#Logout Route
@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect("/")

@auth_bp.route("/change", methods=["GET", "POST"])
def change_password():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")
        
        #Check if all fields filled in 
        if not username or not password or not confirmation:
            return apology("PLEASE FILL IN ALL BOXES")
        
        #Check if user exists
        user = db.session.query(User).filter_by(username=username).first()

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
        password_hash = generate_password_hash(password)
        user.password_hash = password_hash
        db.session.commit()

        #Return login
        return render_template("login.html")
    
    else:
        return render_template("change.html")



            
        


