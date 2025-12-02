# Розміщення: app/posts/__init__.py

from flask import Blueprint

# Ініціалізація Blueprint для управління постами
posts_bp = Blueprint(
    "posts",
    __name__,
    # КРИТИЧНО: Використовуємо шлях відносно кореня Blueprint'а
    template_folder="templates/posts",
    static_folder="static",
    static_url_path="/posts/static"
)

# Імпортує маршрути (CRUD-операції)
from . import views