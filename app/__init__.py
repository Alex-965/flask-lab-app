from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from app.config import DevelopmentConfig, TestingConfig, ProductionConfig

db = SQLAlchemy()
migrate = Migrate()

config_map = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}


def create_app(config_name='default'):
    app = Flask(__name__)

    app.config.from_object(config_map[config_name])

    db.init_app(app)
    migrate.init_app(app, db)

    from .views import main_bp
    app.register_blueprint(main_bp)

    from .users import users_bp
    app.register_blueprint(users_bp)

    from .products import products_bp
    app.register_blueprint(products_bp)

    try:
        from .posts import posts_bp
        app.register_blueprint(posts_bp, url_prefix='/post')
    except ImportError:
        pass

    @app.errorhandler(404)
    def not_found(e):
        return render_template('404.html'), 404

    @app.shell_context_processor
    def make_shell_context():
        from app.posts.models import Post
        return dict(db=db, migrate=migrate, Post=Post)

    return app

from app.posts import models as posts_models