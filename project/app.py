import sqlite3

from flask import Flask, redirect, render_template, url_for, flash, jsonify, request, session
from flask_session import Session
from datetime import datetime
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required

# Configure the app
app = Flask(__name__)

#Configure session to use filesystem
app.config["SESSION_PERNAMENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

#Configure session to use SQLITE
DATABASE = "shoesaviours.db"
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response

#These functions are publicly available, even non-users
@app.route("/")
def homepage():
    return render_template("homepage.html")

#Create a register page for new users
@app.route("/register", methods=["GET", "POST"])
def register():
    # If request method by GET
    if request.method == "GET":
        return render_template("register.html")
    
    #Else by Post
    else:
        #Retrieve data
        db = get_db()

        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        #Check if all boxes are actually filled
        if not username or not password or not confirmation:
            return apology("Please fill up all boxes")

        #Check if username is not taken
        try:
            ans = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        except Exception as e:
            print(e)
            return apology("Sorry username taken")
        else:
            if ans is not None:
                return apology("Username taken") 

        #Check if password is ok
        #Check if password has correct length
        if len(password)< 8 or len(password)>20:
            return apology("Password must have between 8 to 20 characters")
        #Check if password has at least one number
        if not any(c.isdigit() for c in password):
            return apology("Password must have at least one number")
        #Check if password has a special symbol
        special = ['!','@','#','$','%','^','&','*']
        if not any(c in special for c in password):
            return apology("Password must have at least one of these special characters '!','@','#','$','%','^','&','*'")
        
        #Check if password is equal to confirmation
        if password != confirmation:
            return apology("Password is not equal to confirmation")
        
        #Hash password for security
        hash = generate_password_hash(password)

        #Enter username and password into the database 
        try:
            #Enter this username and the hased password in the database
            db.execute("INSERT INTO users (username, hash) VALUES(?,?)", (username, hash))
            db.commit()
            db.close()
        except Exception as e:
            print(e)
            return apology("Registration failed")  
        return render_template("login.html")

#Create a login page
@app.route("/login", methods= ["GET", "POST"])
def login():
    #Clear previous sessions
    session.clear()

    #If request method is GET
    if request.method == "GET":
        return render_template("login.html")   

    #If request method is by POST
    else:
        #Set up database
        db = get_db()

        #Get username and password
        username = request.form.get("username")
        password = request.form.get("password")

        if not username or not password:
            return apology("Please fill in all boxes")

        #Try to find username in database
        try:
            ans = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()

        except Exception as e:
            print(e)
            return apology("Login failed")
        else:
            if check_password_hash(ans["hash"], password) == False:
                return apology("Invalid password")

        #Run session for the user
        session["user_id"] = ans["id"]

        return redirect("/")
    
@app.route("/change", methods=["GET", "POST"])
def change():
    #If request method is by GET:
    if request.method == "GET":
        return render_template("change.html")
    
    #If request method is by POST
    else:
        #Set up the database
        db = get_db()

        #Get username, password and confirmation
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        #Check if box actually exist
        if not username or not password:
            return apology("Please fill in all boxes")

        # Check if username actually exists
        ans = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if len(ans) is None:
            return apology("Invalid username")
        
        #Check if the password is actually valid
        #Check if password has correct length
        if len(password)< 8 or len(password)>20:
            return apology("Password must have between 8 to 20 characters")
        #Check if password has at least one number
        if not any(c.isdigit() for c in password):
            return apology("Password must have at least one number")
        #Check if password has a special symbol
        special = ['!','@','#','$','%','^','&','*']
        if not any(c in special for c in password):
            return apology("Password must have at least one of these special characters '!','@','#','$','%','^','&','*'")
        
        #Check if password is equal to confirmation
        if password != confirmation:
            return apology("Password is not equal to confirmation")
        
        #Hash password for security
        hash = generate_password_hash(password)

        #Update the database
        try:
            # Enter this username and hashed password into database
            db.execute("UPDATE users SET hash = ? WHERE username = ?", (hash, username))
            db.commit()
            db.close()
        except Exception as e:
            print(e)
            return apology("Registration failed")
        return render_template("login.html")
    
#All these functions must be logged in first one

@app.route("/logout")
@login_required
def logout():
    #Clear session
    session.clear()
    #Return back to default homepage
    return redirect("/")

@app.route("/shoe_marketplace")
@login_required
def shoemarketplace():
    return render_template("placeholder.html")

@app.route("/shoe_makeover")
@login_required
def shoemakeover():
    return render_template("placeholder.html")

@app.route("/profile")
@login_required
def profile():
    return render_template("placeholder.html")

@login_required
@login_required
@app.route("/community_feature")
def community_feature():
    return render_template("placeholder.html")
