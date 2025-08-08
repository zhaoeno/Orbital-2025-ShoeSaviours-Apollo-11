import pytest
from werkzeug.security import generate_password_hash
from project.models import User, Shoe, ShoeFilterHistory

@pytest.fixture
def sample_user(session):
    user = User(
        username='testuser',
        email='test@example.com',
        password_hash=generate_password_hash('password')
    )
    session.add(user)
    session.commit()
    return user

@pytest.fixture
def other_user(session):
    user = User(
        username='otheruser',
        email='other@example.com',
        password_hash=generate_password_hash('password')
    )
    session.add(user)
    session.commit()
    return user

# Shoe posted by other_user
@pytest.fixture
def nike_shoe(session, other_user):
    shoe = Shoe(
        user_id=other_user.id,
        name='Nike Air Zoom Pegasus 39',
        brand='Nike',
        price=120,
        size=9,
        size_system='US',
        condition='New',
        shoe_type='Sneakers',
        audience='Men',
        image_filename='nike_air_zoom_pegasus_39.jpg'
    )
    session.add(shoe)
    session.commit()
    return shoe

# Shoe posted by this user 
@pytest.fixture
def louboutin_shoe(session, sample_user):
    shoe = Shoe(
        user_id=sample_user.id,
        name='Christian Louboutin So Kate 120mm',
        brand='Louboutin',
        price=1200,
        size=38,
        size_system='EU',
        condition='New',
        shoe_type='Heels',
        audience='Women',
        image_filename='louboutin_so_kate.jpg'
    )
    session.add(shoe)
    session.commit()
    return shoe

# Check if can see 
def test_marketplace_filters(client, login_user, sample_user, nike_shoe):
    login_user(sample_user)
    response = client.get('/shoe_marketplace?price=Below 500&size=9&size_system=US')
    assert response.status_code == 200
    assert nike_shoe.name.encode() in response.data

# Check if there is nothing 
def test_marketplace_no_match(client, login_user, sample_user, nike_shoe):
    login_user(sample_user)
    response = client.get('/shoe_marketplace?price=Below 50')
    assert response.status_code == 200
    assert nike_shoe.name.encode() not in response.data

# Check if own shoe posted not here 
def test_excludes_own_shoes(client, login_user, sample_user, louboutin_shoe):
    login_user(sample_user)
    response = client.get('/shoe_marketplace')
    assert response.status_code == 200
    assert louboutin_shoe.name.encode() not in response.data

# Check if POST work 
# Complete filter 
def test_save_filter_history(client, login_user, sample_user, session):
    login_user(sample_user)
    user_filters = {
        "price": "Below 500",
        "size": "9",
        "size_system": "US",
        "condition": "New",
        "shoe_type": "Sneakers",
        "audience": "Men"
    }
    response = client.post('/save_filter_history', json=user_filters)
    assert response.status_code == 200
    assert response.json["status"] == "success"

    history = session.query(ShoeFilterHistory).filter_by(user_id=sample_user.id).first()
    assert history is not None

    assert history.price == user_filters.get("price")
    assert history.size == float(user_filters.get("size"))
    assert history.size_system == user_filters.get("size_system")
    assert history.condition == user_filters.get("condition")
    assert history.shoe_type == user_filters.get("shoe_type")
    assert history.audience == user_filters.get("audience")

# Incomplete filter 
def test_save_filter_history(client, login_user, sample_user, session):
    login_user(sample_user)
    user_filters = {
        "price": "Below 500",
        "size": "9",
        "size_system": "US",
        "condition": "New",
        "shoe_type": "Sneakers",
        "audience": "Men"
    }
    response = client.post('/save_filter_history', json=user_filters)
    assert response.status_code == 200
    assert response.json["status"] == "success"

    history = session.query(ShoeFilterHistory).filter_by(user_id=sample_user.id).first()
    assert history is not None

    assert history.price == user_filters.get("price")
    assert history.size == float(user_filters.get("size"))
    assert history.size_system == user_filters.get("size_system")
    assert history.condition == user_filters.get("condition")
    assert history.shoe_type == user_filters.get("shoe_type")
    assert history.audience == user_filters.get("audience")


def test_save_filter_history_incomplete(client, login_user, sample_user, session):
    login_user(sample_user)
    
    # Missing "size_system" and "audience"
    incomplete_filters = {
        "price": "Below 500",
        "size": "9",
        "condition": "New",
        "shoe_type": "Sneakers"
    }

    response = client.post('/save_filter_history', json=incomplete_filters)
    assert response.status_code == 200
    assert response.json["status"] == "success"

    history = session.query(ShoeFilterHistory).filter_by(user_id=sample_user.id).first()
    assert history is not None

    assert history.price == incomplete_filters.get("price")
    assert history.size == float(incomplete_filters.get("size"))
    assert history.condition == incomplete_filters.get("condition")
    assert history.shoe_type == incomplete_filters.get("shoe_type")

    # Check missing fields 
    assert history.size_system is None or history.size_system == ""
    assert history.audience is None or history.audience == ""
