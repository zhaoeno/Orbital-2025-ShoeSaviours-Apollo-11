import os
from flask import Flask
from flask_session import Session
from flask_migrate import Migrate
from flask_login import LoginManager
from models import db, User

def create_app():
    app = Flask(__name__)

    # Secret key for sessions
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")

    # Configure session
    app.config["SESSION_PERMANENT"] = False
    app.config["SESSION_TYPE"] = "filesystem"
    Session(app)

    # Configure database
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///shoeSaviours.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static/profile_pics')

    # Initialise extensions
    db.init_app(app)
    Migrate(app, db)

    # Initialize Flask-Login
    login_manager = LoginManager()
    login_manager.login_view = "auth.login"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    @app.after_request
    def after_request(response):
        response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
        response.headers["Expires"] = 0
        response.headers["Pragma"] = "no-cache"
        return response

    # Register blueprints
    from routes.auth import auth_bp
    from routes.main import main_bp
    from routes.listings import listings_bp
    from routes.marketplace import marketplace_bp
    from routes.services import service_bp
    from routes.chat import chat_bp
    from routes.community import community_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(listings_bp)
    app.register_blueprint(marketplace_bp)
    app.register_blueprint(service_bp)
    app.register_blueprint(chat_bp)
    app.register_blueprint(community_bp)

    return app