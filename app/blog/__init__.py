from flask import Blueprint, render_template, redirect, url_for, flash
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from .forms import PostForm
from .. import db
from ..auth.models import User
from .models import Post, Tag

blog_bp = Blueprint('blog', __name__, url_prefix='/blog')


@blog_bp.route('/add_post', methods=['GET', 'POST'])
def add_post():
    form = PostForm()

    if form.validate_on_submit():

        new_post = Post(
            title=form.title.data,
            content=form.content.data,
            user_id=form.author_id.data,
        )

        selected_tag_ids = form.tags.data
        tags_to_add = db.session.execute(
            select(Tag).where(Tag.id.in_(selected_tag_ids))
        ).scalars().all()

        new_post.tags.extend(tags_to_add)

        db.session.add(new_post)
        db.session.commit()

        flash(f'Post "{new_post.title}" успішно додано! Тегів: {len(new_post.tags)}', 'success')
        return redirect(url_for('blog.add_post'))

    return render_template('blog/add_post.html', form=form)


@blog_bp.route('/posts')
def post_list():
    stmt = select(Post).options(
        joinedload(Post.user),
        joinedload(Post.tags)
    ).order_by(Post.created_at.desc())

    posts = db.session.execute(stmt).scalars().unique().all()

    return render_template('blog/post_list.html', posts=posts)


@blog_bp.route('/post/<int:post_id>')
def post_details(post_id):
    stmt = select(Post).filter_by(id=post_id).options(
        joinedload(Post.user),
        joinedload(Post.tags)
    )
    post = db.session.execute(stmt).scalars().unique().one_or_none()

    if post is None:
        flash(f"Пост з ID {post_id} не знайдено.", 'error')
        return redirect(url_for('blog.add_post'))

    return render_template('blog/post_details.html', post=post)


from . import models