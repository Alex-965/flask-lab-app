# Розміщення: app/config.py

import os
from dotenv import load_dotenv

load_dotenv()

# --- ВИЗНАЧЕННЯ ШЛЯХІВ ---
# basedir = шлях до папки 'app/'
basedir = os.path.abspath(os.path.dirname(__file__))
# project_root = шлях до кореневої папки 'lab6/'
project_root = os.path.dirname(basedir)

# --- ГАРАНТУЄМО ІСНУВАННЯ ПАПКИ INSTANCE/ (у корені проєкту lab6/) ---
instance_path = os.path.join(project_root, 'instance')
if not os.path.exists(instance_path):
    # Створюємо папку instance в корені, а не всередині app/
    os.makedirs(instance_path, exist_ok=True)


# -------------------------------------------

class Config:
    """Базова конфігурація для всіх середовищ."""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'default_secret_key_for_dev'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WTF_CSRF_ENABLED = True
    POSTS_PER_PAGE = 10


class DevelopmentConfig(Config):
    """Конфігурація для розробки (використовується за замовчуванням)."""
    DEBUG = True

    # Файл бази даних тепер завжди буде розташований у /lab6/instance/data.sqlite.
    # Ми ігноруємо відносний шлях з .env і завжди використовуємо абсолютний.
    DEV_DB_PATH = os.environ.get('DEV_DATABASE_URL')

    if DEV_DB_PATH:
        # Якщо DEV_DATABASE_URL встановлено, ми все одно перетворюємо його на абсолютний,
        # припускаючи, що він відносний до project_root (lab6/).
        # Це покриває випадок, коли в .env вказано sqlite:///instance/data.sqlite
        if 'sqlite:///' in DEV_DB_PATH and ':/' not in DEV_DB_PATH:
            # Використовуємо абсолютний шлях
            db_file = DEV_DB_PATH.split('sqlite:///', 1)[1].lstrip('./')
            absolute_uri = 'sqlite:///' + os.path.join(project_root, db_file)
        else:
            # Для інших БД або вже абсолютних шляхів
            absolute_uri = DEV_DB_PATH
    else:
        # Шлях за замовчуванням, якщо .env не встановлено
        absolute_uri = 'sqlite:///' + os.path.join(instance_path, 'data.sqlite')

    SQLALCHEMY_DATABASE_URI = absolute_uri


class TestingConfig(Config):
    """Конфігурація для модульного тестування (in-memory SQLite)."""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False


class ProductionConfig(Config):
    """Конфігурація для продакшену (безпечні налаштування)."""
    # Тут також використовуємо абсолютний шлях, якщо не вказано зовнішній URL
    PROD_DB_PATH = os.environ.get('DATABASE_URL')
    if PROD_DB_PATH:
        SQLALCHEMY_DATABASE_URI = PROD_DB_PATH
    else:
        SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(instance_path, 'data.sqlite')


# Словник для зручного вибору конфігурації
config_map = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}