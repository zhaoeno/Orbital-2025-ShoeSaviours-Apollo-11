import os
from flask import Flask
from flask_session import Session
from flask_migrate import Migrate
from flask_login import LoginManager
from project.models import db, User

def create_app(test_config=None):
    app = Flask(__name__)

    # Base directory of the project
    basedir = os.path.abspath(os.path.dirname(__file__))
    db_path = os.path.join(basedir, 'instance', 'shoeSaviours.db')

    # Default config
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev")  # fallback for dev
    app.config["SESSION_PERMANENT"] = False
    app.config["SESSION_TYPE"] = "filesystem"
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static/profile_pics')

    # Override config if test_config is provided
    if test_config:
        app.config.update(test_config)

    # Initialize extensions
    Session(app)
    db.init_app(app)
    Migrate(app, db)

    # Initialize Flask-Login
    login_manager = LoginManager()
    login_manager.login_view = "auth.login"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    @app.after_request
    def after_request(response):
        response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
        response.headers["Expires"] = 0
        response.headers["Pragma"] = "no-cache"
        return response

    # Register blueprints
    from project.routes.auth import auth_bp
    from project.routes.main import main_bp
    from project.routes.listings import listings_bp
    from project.routes.marketplace import marketplace_bp
    from project.routes.services import service_bp
    from project.routes.chat import chat_bp
    from project.routes.community import community_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(listings_bp)
    app.register_blueprint(marketplace_bp)
    app.register_blueprint(service_bp)
    app.register_blueprint(chat_bp)
    app.register_blueprint(community_bp)

    return app
