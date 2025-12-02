# Розміщення: tests/test_posts.py

import unittest
import os
from datetime import datetime
from app import create_app, db
from app.posts.models import Post
from sqlalchemy import select
from flask import url_for, session

# Встановлюємо конфігурацію для тестування (in-memory SQLite)
os.environ['FLASK_ENV'] = 'testing'

# Дані, які використовуються у тестах
TEST_POST_TITLE = "My TDD Test Post"
TEST_POST_CONTENT = "Content for the test post."
TEST_POST_CATEGORY = "tech"
TEST_POST_AUTHOR = "TestUser"
TEST_POST_DATE = datetime(2025, 1, 1, 12, 0)

# Екрановані байти Flash-повідомлень (з урахуванням HTML-екранування)
FLASH_SUCCESS_CREATE = b"Post &#39;Brand New Post&#39; has been added."
FLASH_SUCCESS_UPDATE = b"Post updated successfully!"
FLASH_SUCCESS_DELETE = b"successfully deleted"


class PostTestCase(unittest.TestCase):

    def setUp(self):
        """Налаштування клієнта тестування та БД перед кожним тестом."""
        self.app = create_app('testing')

        self.app.config['SERVER_NAME'] = 'localhost'
        self.app.config['PREFERRED_URL_SCHEME'] = 'http'

        self.client = self.app.test_client()

        self.app_context = self.app.app_context()
        self.app_context.push()

        db.create_all()
        self.add_test_data()

    def add_test_data(self):
        """Додає тестовий пост, який використовується для CRUD операцій."""
        post = Post(
            title=TEST_POST_TITLE,
            content=TEST_POST_CONTENT,
            is_active=True,
            category=TEST_POST_CATEGORY,
            author=TEST_POST_AUTHOR,
            posted=TEST_POST_DATE
        )
        db.session.add(post)
        db.session.commit()
        self.test_post_id = post.id

    def tearDown(self):
        """Очищення бази та контексту після кожного тесту."""
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    # --------------------------------------------------
    # US01: Створення поста (/post/create)
    # --------------------------------------------------
    def test_create_post(self):
        """Тест створення нового поста через форму (POST, PRG)."""
        new_title = "Brand New Post"

        with self.app.test_request_context():
            response = self.client.post(url_for('posts.create_post'), data={
                "title": new_title,
                "content": "This content is new.",
                "is_active": "y",
                "category": "news",
                "publish_date": "2025-12-02T10:00"
            }, follow_redirects=True)

        self.assertEqual(response.status_code, 200)

        self.assertIn(FLASH_SUCCESS_CREATE, response.data)

        post = db.session.scalar(select(Post).filter_by(title=new_title))
        self.assertIsNotNone(post)
        self.assertEqual(post.author, 'Anonymous')

    # --------------------------------------------------
    # US02: Перегляд списку всіх постів (/post)
    # --------------------------------------------------
    def test_list_posts(self):
        """Тест відображення списку всіх активних постів."""
        post_inactive = Post(title="Inactive Post", content="Hidden", is_active=False)
        db.session.add(post_inactive)
        db.session.commit()

        with self.app.test_request_context():
            response = self.client.get(url_for('posts.list_posts'))

        self.assertEqual(response.status_code, 200)
        self.assertIn(TEST_POST_TITLE.encode('utf-8'), response.data)
        self.assertNotIn(b"Inactive Post", response.data)

        # --------------------------------------------------

    # US03 & US06: Перегляд деталей поста (/post/<id>) та 404
    # --------------------------------------------------
    def test_view_post_detail(self):
        """Тест перегляду конкретного поста."""
        with self.app.test_request_context():
            response = self.client.get(url_for('posts.detail_post', id=self.test_post_id))

        self.assertEqual(response.status_code, 200)
        self.assertIn(TEST_POST_CONTENT.encode('utf-8'), response.data)

    def test_404_not_found_on_detail(self):
        """US06: Тест 404, якщо пост не існує."""
        non_existent_id = self.test_post_id + 99
        with self.app.test_request_context():
            response = self.client.get(url_for('posts.detail_post', id=non_existent_id))

        self.assertEqual(response.status_code, 404)
        self.assertIn(b"404", response.data)

    # --------------------------------------------------
    # US04: Редагування поста (/post/<id>/update)
    # --------------------------------------------------
    def test_update_post(self):
        """Тест редагування існуючого поста."""
        updated_title = "Updated Title TDD"

        with self.app.test_request_context():
            response = self.client.post(url_for('posts.edit_post', id=self.test_post_id), data={
                "title": updated_title,
                "content": TEST_POST_CONTENT + " MODIFIED",
                "is_active": "y",
                "category": "publication",
                "publish_date": "2025-01-01T12:00"
            }, follow_redirects=True)

        self.assertEqual(response.status_code, 200)

        self.assertIn(FLASH_SUCCESS_UPDATE, response.data)

        updated_post = db.session.scalar(select(Post).filter_by(id=self.test_post_id))
        self.assertEqual(updated_post.title, updated_title)
        self.assertEqual(updated_post.category, "publication")

    # --------------------------------------------------
    # US05: Видалення поста (/post/<id>/delete) - ФІНАЛЬНИЙ FIX
    # --------------------------------------------------
    def test_delete_post(self):
        """Тест видалення поста."""

        with self.app.test_request_context():
            # 1. Видаляємо пост (при цьому отримуємо редирект на список)
            response = self.client.post(url_for('posts.delete_post', id=self.test_post_id), follow_redirects=True)

        self.assertEqual(response.status_code, 200)

        # 2. Перевірка Flash-повідомлення
        self.assertIn(FLASH_SUCCESS_DELETE, response.data)

        # 3. Перевірка, що об'єкт відсутній у базі даних
        deleted_post = db.session.scalar(select(Post).filter_by(id=self.test_post_id))
        self.assertIsNone(deleted_post)

        # 4. ФІКСАЦІЯ: Перевіряємо, що список постів порожній, шукаючи повідомлення "No posts found yet"
        # Це підтверджує, що View-функція отримала порожній список з БД.
        self.assertIn(b"No posts found yet", response.data)