import pytest
from project.models import User, Post, Like, Comment

#unit testing make sure can create post
def test_create_chat(session, app):
    with app.app_context():
        user = User(username="user", email="user@test.com", password_hash="test")
        session.add(user)
        session.commit()

        post = Post(image_filename="test.jpg", caption="test", author=user)
        session.add(post)
        session.commit()

        #test that post is saved 
        assert post.id is not None
        assert post.author.username == "user"