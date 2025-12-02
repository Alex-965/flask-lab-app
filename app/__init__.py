# Розміщення: app/__init__.py

from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
# !!! ПРЯМИЙ ІМПОРТ КЛАСІВ КОНФІГУРАЦІЇ (ОБОВ'ЯЗКОВО ДЛЯ FLASK-MIGRATE) !!!
from app.config import DevelopmentConfig, TestingConfig, ProductionConfig

# Ініціалізація розширень
db = SQLAlchemy()
migrate = Migrate()

# Словник для зручного вибору конфігурації за назвою (використовуємо ОБ'ЄКТИ)
config_map = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}


def create_app(config_name='default'):
    """Фабрична функція для створення та конфігурації Flask-додатка."""
    app = Flask(__name__)

    # 1. Завантаження конфігурації
    app.config.from_object(config_map[config_name])

    # 2. Ініціалізація розширень та прив'язка до додатку
    db.init_app(app)
    migrate.init_app(app, db)

    # --------------------------------------------------
    # 3. РЕЄСТРАЦІЯ BLUEPRINTS
    # --------------------------------------------------

    # Blueprint 'main', 'users', 'products' - для сумісності з ЛР5
    from .views import main_bp
    app.register_blueprint(main_bp)

    from .users import users_bp
    app.register_blueprint(users_bp)

    from .products import products_bp
    app.register_blueprint(products_bp)

    # Blueprint 'posts' (ЛР6)
    try:
        from .posts import posts_bp
        app.register_blueprint(posts_bp, url_prefix='/post')
    except ImportError:
        pass

        # --------------------------------------------------

    # 4. ОБРОБНИК ПОМИЛКИ 404
    # --------------------------------------------------
    @app.errorhandler(404)
    def not_found(e):
        return render_template('404.html'), 404

    # --------------------------------------------------
    # 5. КОНТЕКСТ ДЛЯ FLASK SHELL (ОБОВ'ЯЗКОВО ДЛЯ ORM)
    # --------------------------------------------------
    @app.shell_context_processor
    def make_shell_context():
        """Повертає об'єкти, які будуть автоматично доступні в 'flask shell'."""
        # Імпортуємо Post тут
        from app.posts.models import Post
        return dict(db=db, migrate=migrate, Post=Post)

    return app


# Імпорт моделей в кінці для Alembic (потрібен для flask db migrate)
from app.posts import models as posts_models