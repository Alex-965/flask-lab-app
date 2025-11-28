from flask import request, redirect, url_for, render_template, flash, session, make_response
from datetime import datetime, timedelta

from . import users_bp

AUTH_USER = {'username': 'user1', 'password': 'password123'}


@users_bp.route("/hi/<string:name>")
def greetings(name):
    display_name = name.upper()
    age = request.args.get("age", None, type=int)

    return render_template(
        "users/hi.html",
        name=display_name,
        age=age
    )


@users_bp.route("/admin")
def admin():
    to_url = url_for("users.greetings", name="administrator", age=45, _external=True)
    print(f"Redirecting to: {to_url}")
    return redirect(to_url)



@users_bp.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if username == AUTH_USER['username'] and password == AUTH_USER['password']:
            session['username'] = username
            flash(f'Успішний вхід! Ласкаво просимо, {username}!', 'success')

            return redirect(url_for('users.profile'))
        else:
            flash('Wrong data! Try again!', 'danger')

            return render_template("users/login.html")

    return render_template("users/login.html", page_title='Вхід')


@users_bp.route("/profile")
def profile():

    if 'username' not in session:
        flash('Доступ заборонено. Будь ласка, увійдіть у систему.', 'warning')
        return redirect(url_for('users.login'))

    username = session['username']

    current_cookies = request.cookies


    theme = session.get('theme', 'light')

    return render_template(
        "users/profile.html",
        page_title='Профіль',
        username=username,
        current_cookies=current_cookies,
        current_theme=theme
    )


@users_bp.route("/logout")
def logout():

    session.pop('username', None)


    flash('Ви успішно вийшли із системи.', 'info')
    return redirect(url_for('users.login'))


@users_bp.route("/set_cookie", methods=['POST'])
def set_cookie():

    if 'username' not in session:
        flash('Помилка: Ви повинні увійти, щоб керувати кукі.', 'danger')
        return redirect(url_for('users.login'))

    key = request.form.get('cookie_key')
    value = request.form.get('cookie_value')
    expiry_seconds_str = request.form.get('expiry_seconds') or '3600'

    if not key or not value:
        flash('Ключ і Значення кукі не можуть бути порожніми!', 'danger')
        return redirect(url_for('users.profile'))

    try:
        expiry_seconds = int(expiry_seconds_str)
        expires_date = datetime.now() + timedelta(seconds=expiry_seconds)
    except ValueError:
        flash('Некоректний термін дії (потрібне число секунд).', 'danger')
        return redirect(url_for('users.profile'))

    response = make_response(redirect(url_for('users.profile')))
    response.set_cookie(key, value, expires=expires_date)

    flash(f'Кукі "{key}" успішно додано/оновлено. Термін дії: {expiry_seconds} сек.', 'success')
    return response


@users_bp.route("/delete_cookie", methods=['POST'])
def delete_cookie_by_key():
    if 'username' not in session:
        flash('Помилка: Ви повинні увійти, щоб керувати кукі.', 'danger')
        return redirect(url_for('users.login'))

    key = request.form.get('delete_key')

    if not key:
        flash('Ключ для видалення не може бути порожнім!', 'danger')
        return redirect(url_for('users.profile'))

    response = make_response(redirect(url_for('users.profile')))
    response.set_cookie(key, '', expires=0)

    flash(f'Кукі "{key}" успішно видалено.', 'warning')
    return response


@users_bp.route("/delete_all_cookies", methods=['POST'])
def delete_all_cookies():
    if 'username' not in session:
        flash('Помилка: Ви повинні увійти, щоб керувати кукі.', 'danger')
        return redirect(url_for('users.login'))

    cookies_to_delete = request.cookies.keys()
    response = make_response(redirect(url_for('users.profile')))
    deleted_count = 0

    for key in cookies_to_delete:
        if key != 'session' and not key.startswith('PyCharm'):
            response.set_cookie(key, '', expires=0)
            deleted_count += 1

    flash(f'Успішно видалено {deleted_count} кукі.', 'warning')
    return response


@users_bp.route("/set_theme/<theme_name>")
def set_theme(theme_name):

    allowed_themes = ['light', 'dark']

    if theme_name in allowed_themes:
        session['theme'] = theme_name
        flash(f'Кольорову схему змінено на "{theme_name}".', 'info')
    else:
        flash('Некоректна назва теми.', 'danger')

    return redirect(url_for('users.profile'))