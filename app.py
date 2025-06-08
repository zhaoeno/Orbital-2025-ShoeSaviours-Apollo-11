import os
from flask import Flask, render_template, request 
from flask_session import Session
from flask_migrate import Migrate
from models import db

def create_app():
    app = Flask(__name__)

    # Configure session
    app.config["SESSION_PERMANENT"] = False
    app.config["SESSION_TYPE"] = "filesystem"
    Session(app)

    # Configure database
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///shoeSaviours.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Initialise extensions
    db.init_app(app)
    Migrate(app, db)

    @app.after_request
    def after_request(response):
        response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
        response.headers["Expires"] = 0
        response.headers["Pragma"] = "no-cache"
        return response

    #create for shoe marketplace route
    @app.route("/shoe_marketplace")
    #will have to subsequently implement how to allow ppl to post their listings here 
    def shoe_marketplace():
        shoes = [
            {"type": "Sneakers", "price": 100, "image": "sneakers.jpg"},
            {"type": "Professional", "price": 500, "image": "professional.jpg"},
            {"type": "Sandals", "price": 50, "image": "sandals.jpeg"}
        ]
        return render_template("shoe_marketplace.html", shoes=shoes)

        


    # Register blueprints
    from routes.auth import auth_bp
    from routes.main import main_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)


    