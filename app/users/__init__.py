# app/users/__init__.py
from flask import Blueprint

# Створення об'єкта Blueprint БЕЗ url_prefix
users_bp = Blueprint('users', __name__,
                       template_folder='templates', static_folder='static')

from . import views