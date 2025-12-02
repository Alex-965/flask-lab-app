from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField, PasswordField, BooleanField
from wtforms.validators import DataRequired, Email, Length, Regexp, EqualTo

SUBJECT_CHOICES = [
    ('general', 'Загальне питання'),
    ('support', 'Технічна підтримка'),
    ('feedback', 'Відгук / Пропозиція')
]


class ContactForm(FlaskForm):
    name = StringField('Name', validators=[
        DataRequired('Це поле обов\'язкове'),
        Length(min=4, max=10, message='Довжина повинна бути від 4 до 10 символів')
    ])

    email = StringField('Email', validators=[
        DataRequired('Це поле обов\'язкове'),
        Email('Некоректний формат email-адреси')
    ])

    phone = StringField('Phone', validators=[
        DataRequired('Це поле обов\'язкове'),
        Regexp(r'^\+380\d{9}$', message='Телефон має бути у форматі +380XXXXXXXXX')
    ])

    subject = SelectField('Subject', choices=SUBJECT_CHOICES, validators=[
        DataRequired('Це поле обов\'язкове')
    ])

    message = TextAreaField('Message', validators=[
        DataRequired('Це поле обов\'язкове'),
        Length(max=500, message='Повідомлення не може перевищувати 500 символів')
    ])

    submit = SubmitField('Send')

class LoginForm(FlaskForm):
    username = StringField('Username/Email', validators=[
        DataRequired('Це поле обов\'язкове')
    ])

    password = PasswordField('Password', validators=[
        DataRequired('Це поле обов\'язкове'),
        Length(min=4, max=20, message='Пароль має бути від 4 до 20 символів')
    ])

    remember = BooleanField('Remember Me')

    submit = SubmitField('Sign In')