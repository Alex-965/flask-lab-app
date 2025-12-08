from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, BooleanField, SelectField, SubmitField, SelectMultipleField
from wtforms.validators import DataRequired, Length
from wtforms.fields import DateTimeLocalField
from datetime import datetime

from .. import db

CATEGORIES = [('Tech', 'Tech'), ('LifeStyle', 'LifeStyle'), ('Science', 'Science')]


class PostForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired(), Length(min=2)])
    content = TextAreaField("Content", render_kw={"rows": 5, "cols": 40}, validators=[DataRequired()])
    is_active = BooleanField('Active Post')
    publish_date = DateTimeLocalField('Publish Date', format="%Y-%m-%dT%H:%M", default=datetime.now())
    category = SelectField('Category', choices=CATEGORIES, validators=[DataRequired()])
    author_id = SelectField("Author", coerce=int, validators=[DataRequired()])

    tags = SelectMultipleField("Tags", coerce=int)

    submit = SubmitField("Add Post")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Імпорт моделей
        from ..auth.models import User
        from ..blog.models import Tag
        from sqlalchemy import select

        authors = db.session.execute(select(User).order_by(User.id)).scalars().all()
        self.author_id.choices = [(a.id, a.username) for a in authors]

        tags_list = db.session.execute(select(Tag).order_by(Tag.id)).scalars().all()
        self.tags.choices = [(t.id, t.name) for t in tags_list]