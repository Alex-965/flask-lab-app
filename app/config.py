import os
from dotenv import load_dotenv

load_dotenv()

basedir = os.path.abspath(os.path.dirname(__file__))

project_root = os.path.dirname(basedir)


instance_path = os.path.join(project_root, 'instance')
if not os.path.exists(instance_path):

    os.makedirs(instance_path, exist_ok=True)



class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'default_secret_key_for_dev'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WTF_CSRF_ENABLED = True
    POSTS_PER_PAGE = 10


class DevelopmentConfig(Config):
    DEBUG = True

    DEV_DB_PATH = os.environ.get('DEV_DATABASE_URL')

    if DEV_DB_PATH:

        if 'sqlite:///' in DEV_DB_PATH and ':/' not in DEV_DB_PATH:

            db_file = DEV_DB_PATH.split('sqlite:///', 1)[1].lstrip('./')
            absolute_uri = 'sqlite:///' + os.path.join(project_root, db_file)
        else:
            absolute_uri = DEV_DB_PATH
    else:

        absolute_uri = 'sqlite:///' + os.path.join(instance_path, 'data.sqlite')

    SQLALCHEMY_DATABASE_URI = absolute_uri


class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False


class ProductionConfig(Config):

    PROD_DB_PATH = os.environ.get('DATABASE_URL')
    if PROD_DB_PATH:
        SQLALCHEMY_DATABASE_URI = PROD_DB_PATH
    else:
        SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(instance_path, 'data.sqlite')


config_map = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}