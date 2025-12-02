# Розміщення: app/posts/forms.py

from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField, BooleanField, DateTimeLocalField
from wtforms.validators import DataRequired, Length
from datetime import datetime

# Категорії для SelectField
CATEGORIES = [
    ('news', 'Новини'),
    ('publication', 'Публікація'),
    ('tech', 'Технології'),
    ('other', 'Інше')
]


class PostForm(FlaskForm):
    """Форма для створення та редагування поста."""

    # title: StringField, DataRequired, Length(min=2)
    title = StringField("Title", validators=[
        DataRequired("Заголовок є обов'язковим."),
        Length(min=2, max=150, message="Заголовок має бути від 2 до 150 символів.")
    ])

    # content: TextAreaField, DataRequired
    content = TextAreaField("Content", render_kw={"rows": 5}, validators=[
        DataRequired("Контент є обов'язковим.")
    ])

    # is_active: BooleanField
    is_active = BooleanField('Active Post', default=True)

    # publish_date: DateTimeLocalField, Default = now
    publish_date = DateTimeLocalField('Publish Date', format="%Y-%m-%dT%H:%M",
                                      default=datetime.now())

    # category: SelectField, DataRequired
    category = SelectField('Category', choices=CATEGORIES, validators=[
        DataRequired("Необхідно обрати категорію.")
    ])

    submit = SubmitField("Submit Post")