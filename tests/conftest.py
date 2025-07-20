import pytest
from sqlalchemy.orm import scoped_session, sessionmaker
from sqlalchemy import event
from project.app import create_app
from project.models import db as _db
from flask_login import login_user as flask_login_user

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
    # Connect to the database and start outer transaction
    connection = _db.engine.connect()
    transaction = connection.begin()

    # Use the connection with a scoped session
    session_factory = sessionmaker(bind=connection)
    session = scoped_session(session_factory)
    _db.session = session

    # Begin a nested transaction (savepoint) for test isolation
    nested = connection.begin_nested()

    # This event listener restarts nested transaction after flushes so that
    # savepoint is available for further ORM operations
    @event.listens_for(session(), "after_transaction_end")
    def restart_savepoint(session_, transaction_):
        # If the nested transaction ended, restart it
        if transaction_.nested and not transaction_.parent.nested:
            nonlocal nested
            nested = connection.begin_nested()

    yield session

    session.remove()
    # Rollback the outer transaction after the test ends, cleaning all changes
    transaction.rollback()
    connection.close()

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def login_user(app):
    def _login(user):
        with app.test_request_context():
            flask_login_user(user)
    return _login
