import pytest
from project.models import User, Post, Like, Comment

#Integration testing (test like and unlike post)
def test_like_unlike(client, session, login_user):
    user = User(username="user", email="user@test.com", password_hash="test")
    session.add(user)
    session.flush()
    session.commit()

    login_user(user)
    
    post = Post(image_filename="test.jpg", caption="test", author=user)
    session.add(post)
    session.commit()

    response = client.post(f"/like/{post.id}", follow_redirects=True)

    #test successful load and like created 
    assert response.status_code == 200
    assert session.query(Like).filter_by(user_id=user.id, post_id=post.id).count()==1

    #test that can unlike
    response = client.post(f"/like/{post.id}", follow_redirects=True)
    assert session.query(Like).filter_by(user_id=user.id, post_id=post.id).count()==0




