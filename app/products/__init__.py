# app/products/__init__.py (Розміщення: папка app/products/)

from flask import Blueprint

# Ініціалізація блюпринта (маршрутизатора)
products_bp = Blueprint('products', __name__)

# Імпорт моделей, щоб вони були відомі SQLAlchemy
from . import models