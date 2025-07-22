import io
import pytest
from project.models import Shoe, User

# Sample user fixture
@pytest.fixture
def sample_user(session):
    user = User(username="tester", email="tester@example.com", password_hash="hash")
    session.add(user)
    session.flush()
    session.commit()
    return user

def test_upload_shoe(client, login_user, sample_user):
    login_user(sample_user)

    dummy_image = (io.BytesIO(b"fake image bytes"), "test.jpg")
    data = {
        'name': 'Test Shoe',
        'brand': 'Nike',
        'price': '100',
        'size': '9',
        'size_system': 'US',
        'condition': 'New',
        'shoe_type': 'Sneaker',
        'audience': 'Men',
        'image': dummy_image,
    }

    response = client.post(
        '/upload_shoe',
        data=data,
        content_type='multipart/form-data',
        follow_redirects=False
    )

    print(response.status_code)
    print(response.data)
    assert response.status_code == 302

def test_upload_shoe_missing_fields(client, login_user, sample_user):
    login_user(sample_user)

    # Missing size and audience
    data = {
        'name': 'Test Shoe',
        'brand': 'Nike',
        'price': '100',
        'size_system': 'US',
        'condition': 'New',
        'shoe_type': 'Sneaker',
        'image': (io.BytesIO(b'test image data'), 'test.jpg'),
    }

    response = client.post('/upload_shoe', data=data, content_type='multipart/form-data', follow_redirects=True)
    assert response.status_code == 200
    assert b"Please fill all fields." in response.data

def test_upload_shoe_no_image(client, login_user, sample_user):
    login_user(sample_user)

    data = {
        'name': 'Test Shoe',
        'brand': 'Nike',
        'price': '100',
        'size': '9',
        'size_system': 'US',
        'condition': 'New',
        'shoe_type': 'Sneaker',
        'audience': 'Men',
        # no image
    }

    response = client.post('/upload_shoe', data=data, content_type='multipart/form-data', follow_redirects=True)
    assert response.status_code == 200
    assert b"Please upload an image." in response.data

def test_upload_shoe_invalid_file_type(client, login_user, sample_user):
    login_user(sample_user)

    data = {
        'name': 'Test Shoe',
        'brand': 'Nike',
        'price': '100',
        'size': '9',
        'size_system': 'US',
        'condition': 'New',
        'shoe_type': 'Sneaker',
        'audience': 'Men',
        'image': (io.BytesIO(b'test image data'), 'test.pdf'),
    }

    response = client.post('/upload_shoe', data=data, content_type='multipart/form-data', follow_redirects=True)
    assert response.status_code == 200
    assert b"File type not allowed" in response.data
