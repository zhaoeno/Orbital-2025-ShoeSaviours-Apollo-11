import os
from flask import Blueprint, request, redirect, url_for, render_template, flash, current_app, abort
from project.helpers import allowed_file, apology, is_hate_speech
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from project.models import Post, Like, Comment, db 
from datetime import datetime, date, timedelta

community_bp = Blueprint("community", __name__)

#create feed to show all post
@community_bp.route("/community")
@login_required
def community_feed():
    posts = db.session.query(Post).order_by(Post.created_on.desc()).all()  # put newest post at top
    return render_template("feed.html", posts=posts)

#Into specific posts and to comment  
@community_bp.route("/post/<int:post_id>", methods=['GET', 'POST'])
@login_required
def post_detail(post_id):
    # POST request
    post = db.session.get(Post, post_id)
    if not post:
        abort(404)

    if request.method == 'POST':
        text_comment = request.form.get('text_comment', '').strip()

        if not text_comment:
            flash('You need to type something', 'warning')
            return redirect(url_for('community.post_detail', post_id=post_id))

        # save to database
        comment = Comment(text_comment=text_comment, author=current_user, post=post)
        if is_hate_speech(text_comment):
            return apology("We don't tolerate any hate!")

        db.session.add(comment)
        db.session.commit()

        flash('Comment uploaded', 'success')
        return redirect(url_for('community.post_detail', post_id=post_id))

    # GET request
    return render_template('post_detail.html', post=post)

#create post
@community_bp.route("/create", methods=['GET', 'POST'])
@login_required
def create_post():
    if request.method == 'POST':
        caption = request.form.get('caption', '').strip()
        file = request.files.get("image")

        if not caption:
            flash('Please type a caption', 'warning')
            return redirect(url_for('community.create_post'))

        if not file or file.filename == "":
            flash("Please upload an image.", "warning")
            return redirect(url_for("community.create_post"))

        if not allowed_file(file.filename):
            flash("File type not allowed. Please upload an image file (png, jpg, jpeg, gif).", "warning")
            return redirect(url_for("community.create_post"))

        filename = secure_filename(file.filename)
        upload_folder = os.path.join(current_app.root_path, "static", "post_uploads")
        os.makedirs(upload_folder, exist_ok=True)
        save_path = os.path.join(upload_folder, filename)

        try:
            file.save(save_path)
        except Exception as e:
            print(f"Error saving file: {e}")
            return apology("Failed to Save...")

        post = Post(image_filename=filename, caption=caption, author=current_user)
        db.session.add(post)
        db.session.commit()

        flash("Post uploaded", "success")
        return redirect(url_for("community.community_feed"))

    return render_template("create_post.html")

#Likes
@community_bp.route("/like/<int:post_id>", methods=['GET', 'POST'])
@login_required
def like(post_id):
    post = db.session.get(Post, post_id)
    if not post:
        abort(404)
    liked_alr = db.session.query(Like).filter_by(user_id=current_user.id, post_id=post_id).first()

    if liked_alr:
        db.session.delete(liked_alr)
    else:
        db.session.add(Like(user_id=current_user.id, post_id=post.id))

    db.session.commit()
    return redirect(url_for("community.post_detail", post_id=post_id))  # to reload pg so number of hearts will update

#Delete post
@community_bp.route("/delete/<int:post_id>", methods=['GET', 'POST'])
@login_required
def delete_post(post_id):
    post = db.session.get(Post, post_id)
    if not post:
        abort(404)
    if post.author != current_user:
        abort(403)

    db.session.delete(post)
    db.session.commit()
    flash("Post deleted", "success")
    return redirect(url_for("main.user_posts"))

#Edit post
@community_bp.route("/edit/<int:post_id>", methods=['GET', 'POST'])
@login_required
def edit_post(post_id):
    post = db.session.get(Post, post_id)
    if not post:
        abort(404)
    if post.author != current_user:
        abort(403)

    if request.method == "POST":
        post.caption = request.form.get("caption")

        file = request.files.get("image")

        if file and file.filename != "":
            if not allowed_file(file.filename):
                flash("Please upload an image file (png, jpg, jpeg, gif).", "danger")
                return redirect(url_for("community.edit_posts", post_id=post_id))

            filename = secure_filename(file.filename)
            upload_folder = os.path.join(current_app.root_path, 'static/post_uploads')
            os.makedirs(upload_folder, exist_ok=True)
            file.save(os.path.join(upload_folder, filename))
            post.image_filename = filename

        db.session.commit()
        flash("Post updated successfully!", "success")
        return redirect(url_for("main.user_posts"))

    # If GET
    return render_template("edit_posts.html", post=post)


















