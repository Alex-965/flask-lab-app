# app/__init__.py (Розміщення: папка app/)

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from sqlalchemy import MetaData
from sqlalchemy.orm import DeclarativeBase

# --- ВИДАЛЕНО: import os та pathlib ---

# --- Конфігурація: Обмеження імен для Alembic (Частина 3) ---
convention = {
    "ix": 'ix_%(column_0_label)s',
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s"
}
metadata = MetaData(naming_convention=convention)


class Base(DeclarativeBase):
    metadata = metadata


db = SQLAlchemy(model_class=Base)
migrate = Migrate()


def create_app():
    app = Flask(__name__)

    # --- НОВИЙ, ПРОСТИЙ ШЛЯХ ДО БД ---
    # БД буде збережена у файлі 'data.sqlite' в корені проєкту (test venv)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.sqlite'
    # ---------------------------------
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app, db)

    # ... (реєстрація блюпринта та імпорт моделей) ...
    from .products import products_bp
    app.register_blueprint(products_bp)
    from .products import models

    return app


app = create_app()