import io
import pytest
from project.models import Shoe, User

#pytest fixtures
@pytest.fixture
def sample_user(session):
    user = User(username="tester", email="tester@example.com", password_hash="hash")
    session.add(user)
    session.flush()
    session.commit()
    return user


##Uploading shoe test 
def test_upload_shoe(client, login_user, sample_user, session):
    login_user(sample_user)
    dummy_image = (io.BytesIO(b"fake image bytes"), "test.jpg")
    data = {
        'name': 'Air Jordan',
        'brand': 'Nike',
        'price': '100',
        'size': '9',
        'size_system': 'US',
        'condition': 'New',
        'shoe_type': 'Sneaker',
        'audience': 'Men',
        'image': dummy_image,
    }
    response = client.post('/upload_shoe', data=data, content_type='multipart/form-data', follow_redirects=False)
    assert response.status_code == 302
    shoe = session.query(Shoe).filter_by(name="Air Jordan", brand="Nike").first()
    assert shoe is not None
    assert shoe.user_id == sample_user.id

#Edge Case: Missing fields 
def test_upload_shoe_missing_fields(client, login_user, sample_user):
    login_user(sample_user)
    dummy_image = (io.BytesIO(b"fake image bytes"), "test.jpg")
    data = {
        'name': 'Air Jordan',
        'brand': 'Nike',
        'price': '100',
        'size_system': 'US',
        'condition': 'New',
        'shoe_type': 'Sneaker',
        'image': dummy_image,
    }
    response = client.post('/upload_shoe', data=data, content_type='multipart/form-data', follow_redirects=True)
    assert response.status_code == 200
    assert b"Please fill all fields." in response.data

#Edge case no image 
def test_upload_shoe_no_image(client, login_user, sample_user):
    login_user(sample_user)
    data = {
        'name': 'Air Jordan',
        'brand': 'Nike',
        'price': '100',
        'size': '9',
        'size_system': 'US',
        'condition': 'New',
        'shoe_type': 'Sneaker',
        'audience': 'Men',
    }
    response = client.post('/upload_shoe', data=data, content_type='multipart/form-data', follow_redirects=True)
    assert response.status_code == 200
    assert b"Please upload an image." in response.data

#Edge Case: Invalid file type 
def test_upload_shoe_invalid_file_type(client, login_user, sample_user):
    login_user(sample_user)
    data = {
        'name': 'Air Jordan',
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


#Edit Listing 
def test_edit_listings(client, login_user, sample_user, session):
    login_user(sample_user)
    shoe = Shoe(
        name="Old Camel Boots",
        brand="Clarks",
        price=50,
        size=8.5,
        size_system="US",
        condition="Used",
        shoe_type="Boot",
        audience="Women",
        image_filename='old_image.jpg',
        user_id=sample_user.id
    )
    session.add(shoe)
    session.commit()
    dummy_image = (io.BytesIO(b"new fake image bytes"), "new_image.jpg")
    data = {
        'name': 'Nice New Boots',
        'brand': 'Adidas',
        'price': '75',
        'size': '9',
        'size_system': 'US',
        'condition': 'New',
        'shoe_type': 'Boot',
        'audience': 'Women',
        'image': dummy_image,
    }
    response = client.post(f'/edit_listings/{shoe.id}', data=data, content_type='multipart/form-data', follow_redirects=False)
    assert response.status_code == 302
    updated_shoe = session.get(Shoe, shoe.id)
    assert updated_shoe.name == 'Nice New Boots'
    assert updated_shoe.price == 75.0
    assert updated_shoe.size == 9.0
    assert updated_shoe.condition == 'New'

def test_delete_listings(client, login_user, sample_user, session):
    login_user(sample_user)
    shoe = Shoe(
        name="Deleted Puma",
        brand="Puma",
        price=60,
        size=10,
        size_system="US",
        condition="New",
        shoe_type="Sneaker",
        audience="Men",
        image_filename='delete_image.jpg',
        user_id=sample_user.id
    )
    session.add(shoe)
    session.commit()
    response = client.post(f'/delete_listings/{shoe.id}')
    assert response.status_code == 302
    deleted_shoe = session.get(Shoe, shoe.id)
    assert deleted_shoe is None

