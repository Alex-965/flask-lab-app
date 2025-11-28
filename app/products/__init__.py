# app/products/__init__.py
from flask import Blueprint

# Створення об'єкта Blueprint З url_prefix
products_bp = Blueprint('products', __name__, url_prefix='/products',
                       template_folder='templates', static_folder='static')

from . import views