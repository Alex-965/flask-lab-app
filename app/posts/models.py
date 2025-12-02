# Розміщення: app/posts/models.py

from datetime import datetime
from sqlalchemy import Integer, String, Text, DateTime, Boolean, Enum
from sqlalchemy.orm import Mapped, mapped_column

# Імпортуємо об'єкт db з app/__init__.py
from app import db


class Post(db.Model):
    """Модель публікації (поста) для блогу."""

    # Визначаємо ім'я таблиці у БД
    __tablename__ = 'posts'

    # Поле: id (Primary Key)
    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    # Поле: title (Not Null, String 150)
    title: Mapped[str] = mapped_column(String(150), nullable=False)

    # Поле: content (Not Null, Text)
    content: Mapped[str] = mapped_column(Text, nullable=False)

    # Поле: posted (Дата та час створення поста, Default = UTC Now)
    posted: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Поле: category (Enum, Категорія поста)
    category: Mapped[str] = mapped_column(Enum('news', 'publication', 'tech', 'other'), default='other')

    # Поле: is_active (Default = True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Поле: author (Default = 'Anonymous', String 20)
    author: Mapped[str] = mapped_column(String(20), default='Anonymous')

    # Метод __repr__ для зручного відображення об'єкта в оболонці Flask Shell
    def __repr__(self):
        return f"<Post(id={self.id}, title='{self.title[:20]}', author='{self.author}')>"