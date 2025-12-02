# Розміщення: run.py (у корені папки lab6/)

import os
# Імпортуємо необхідні об'єкти з нашої фабрики додатків
from app import create_app, db
from dotenv import load_dotenv

# Завантажуємо змінні середовища з .env
load_dotenv()

# Визначаємо конфігурацію (якщо не вказано, беремо 'default' з __init__.py)
config_name = os.environ.get('FLASK_ENV') or 'default'

# 1. СТВОРЕННЯ ОБ'ЄКТА APP У ГЛОБАЛЬНІЙ ОБЛАСТІ ВИДИМОСТІ
# Це обов'язково для роботи Flask CLI (включно з 'flask db')
app = create_app(config_name)

# 2. КОНТЕКСТ ДЛЯ FLASK SHELL
# (Це також необхідно, щоб Alembic/Migrate бачили ваші моделі!)
@app.shell_context_processor
def make_shell_context():
    """Повертає об'єкти, які будуть автоматично доступні в 'flask shell'."""
    # Імпортуємо Post тут, щоб він був відомий у контексті ORM
    from app.posts.models import Post
    return dict(db=db, Post=Post)

# 3. ТОЧКА ВХОДУ ДЛЯ РОЗРОБКИ
if __name__ == "__main__":
    app.run(port=5050, debug=True)