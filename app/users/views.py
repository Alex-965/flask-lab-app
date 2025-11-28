# app/users/views.py
from flask import request, redirect, url_for, render_template
from . import users_bp  # Імпортуємо наш Blueprint


# Маршрут /users/hi/<name>
@users_bp.route("/hi/<string:name>")  # /users/hi/ivan?age=45
def greetings(name):
    # Зробити ім'я великими літерами
    display_name = name.upper()

    # Отримати вік з параметрів запиту (query params)
    age = request.args.get("age", None, type=int)

    return render_template(
        "users/hi.html",  # Зверніть увагу: ми використовуємо папку users/
        name=display_name,
        age=age
    )


# Маршрут /users/admin (з перенаправленням)
@users_bp.route("/admin")  # /users/admin
def admin():
    # Перенаправлення на 'users.greetings' (users - назва Blueprint)
    # Зверніть увагу на використання назви Blueprint у url_for
    to_url = url_for("users.greetings", name="administrator", age=45, _external=True)
    print(f"Redirecting to: {to_url}")
    return redirect(to_url)