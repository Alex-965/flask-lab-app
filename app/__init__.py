# app/__init__.py

from flask import Flask

# 1. Створення глобального екземпляра app
app = Flask(__name__)

# Завантаження конфігурації
app.config.from_pyfile("../config.py")

# 2. Реєстрація Blueprint 'main' (для / та /contacts)
from .views import main_bp

app.register_blueprint(main_bp)

# 3. Реєстрація Blueprint 'users' (для /hi та /admin)
# !! Без префікса, щоб відповідати вимогам тестування
from .users import users_bp

app.register_blueprint(users_bp)

# 4. Реєстрація Blueprint 'products'
from .products import products_bp

app.register_blueprint(products_bp)