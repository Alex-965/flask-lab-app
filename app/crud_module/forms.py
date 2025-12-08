from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, FloatField, IntegerField, SubmitField, BooleanField
from wtforms.validators import DataRequired, Length, NumberRange
from .. import db
from sqlalchemy import select


class RoomForm(FlaskForm):
    number = StringField('Номер кімнати', validators=[DataRequired(), Length(max=10)],
                         description='Унікальний номер, наприклад, "101"')
    price = FloatField('Ціна за ніч (грн)', validators=[DataRequired(), NumberRange(min=0.01)],
                       description='Ціна має бути більше 0')
    description = TextAreaField('Опис', validators=[DataRequired(), Length(min=20)], render_kw={"rows": 4})

    type_id = SelectField('Тип номера', coerce=int, validators=[DataRequired()])

    capacity = IntegerField('Місткість (кількість осіб)', validators=[DataRequired(), NumberRange(min=1)])
    is_available = BooleanField('Доступний для бронювання')

    submit = SubmitField('Зберегти номер')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        from .models import RoomType

        types = db.session.execute(select(RoomType).order_by(RoomType.id)).scalars().all()

        self.type_id.choices = [(t.id, t.name) for t in types]