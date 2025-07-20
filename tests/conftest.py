import pytest
from sqlalchemy.orm import scoped_session, sessionmaker
from project.app import create_app
from project.models import db as _db

@pytest.fixture(scope='session')
def app():
    test_config = {
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",  # in-memory DB for tests
        "SQLALCHEMY_TRACK_MODIFICATIONS": False,
    }
    app = create_app(test_config)

    with app.app_context():
        _db.create_all()
        yield app
        _db.drop_all()

@pytest.fixture(scope='function', autouse=True)
def session(app):
    connection = _db.engine.connect()
    transaction = connection.begin()

    session_factory = sessionmaker(bind=connection)
    session = scoped_session(session_factory)

    _db.session = session

    yield session

    session.remove()
    transaction.rollback()
    connection.close()

@pytest.fixture
def client(app):
    return app.test_client()

#simulate login (function)
@pytest.fixture
def login_user(client):
    def simulate_login(user):
        with client.session_transaction() as flask_session:
            flask_session["_user_id"] = str(user.id)
    return simulate_login