# Розміщення: app/posts/views.py

from flask import render_template, redirect, url_for, flash, session, request, abort
from app import db
from app.posts.models import Post
from app.posts.forms import PostForm
from . import posts_bp
from sqlalchemy import select, desc
from datetime import datetime


# --------------------------------------------------------------------------
# US01: Створення нового поста (/post/create)
# --------------------------------------------------------------------------
@posts_bp.route('/create', methods=['GET', 'POST'])
def create_post():
    form = PostForm()

    if form.validate_on_submit():
        author_name = session.get('username', 'Anonymous')

        new_post = Post(
            title=form.title.data,
            content=form.content.data,
            is_active=form.is_active.data,
            posted=form.publish_date.data,
            category=form.category.data,
            author=author_name
        )

        db.session.add(new_post)
        db.session.commit()

        flash(f"Post '{new_post.title}' has been added.", 'success')

        return redirect(url_for('posts.list_posts'))

    if request.method == "POST" and not form.validate_on_submit():
        flash("Enter the correct data in the form!", "danger")

    theme = session.get('theme', 'light')
    # ВИПРАВЛЕНО ШЛЯХ
    return render_template(
        'add_post.html',
        page_title='Create a New Post',
        form=form,
        current_theme=theme
    )


# --------------------------------------------------------------------------
# US02: Список усіх постів (/post)
# --------------------------------------------------------------------------
@posts_bp.route('/')
def list_posts():
    stmt = select(Post).filter(Post.is_active == True).order_by(desc(Post.posted))
    posts = db.session.scalars(stmt).all()

    theme = session.get('theme', 'light')
    # ВИПРАВЛЕНО ШЛЯХ
    return render_template(
        'all_posts.html',
        page_title='Articles',
        posts=posts,
        current_theme=theme
    )


# --------------------------------------------------------------------------
# US03: Перегляд конкретного поста (/post/<id>)
# --------------------------------------------------------------------------
@posts_bp.route('/<int:id>')
def detail_post(id):
    post = db.get_or_404(Post, id, description=f"Post with ID {id} not found")

    theme = session.get('theme', 'light')
    # ВИПРАВЛЕНО ШЛЯХ
    return render_template(
        'detail_post.html',
        page_title=post.title,
        post=post,
        current_theme=theme
    )


# --------------------------------------------------------------------------
# US04: Редагування поста (/post/<id>/update)
# --------------------------------------------------------------------------
@posts_bp.route("/<int:id>/update", methods=["GET", "POST"])
def edit_post(id):
    post = db.get_or_404(Post, id)

    if request.method == 'GET':
        form = PostForm(obj=post)
        form.publish_date.data = post.posted
    else:
        form = PostForm()

    if form.validate_on_submit():
        form.populate_obj(post)
        post.posted = form.publish_date.data

        db.session.commit()
        flash("Post updated successfully!", "success")

        return redirect(url_for("posts.detail_post", id=post.id))

    theme = session.get('theme', 'light')
    # ВИПРАВЛЕНО ШЛЯХ
    return render_template(
        "add_post.html",
        page_title="Edit Post",
        form=form,
        current_theme=theme,
        is_edit=True,
        post_id=post.id
    )


# --------------------------------------------------------------------------
# US05: Видалення поста (/post/<id>/delete)
# --------------------------------------------------------------------------
@posts_bp.route('/<int:id>/delete', methods=['GET', 'POST'])
def delete_post(id):
    post = db.get_or_404(Post, id)

    if request.method == 'POST':
        db.session.delete(post)
        db.session.commit()

        # db.session.rollback() - ВИДАЛЕНО, оскільки це не потрібно для робочого коду

        flash(f"Post '{post.title}' successfully deleted.", 'danger')

        # Перенаправлення на список постів
        return redirect(url_for('posts.list_posts'))

    # GET-запит: відображення сторінки підтвердження
    theme = session.get('theme', 'light')
    return render_template(
        'delete_confirm.html',
        page_title='Confirm Deletion',
        post=post,
        current_theme=theme
    )