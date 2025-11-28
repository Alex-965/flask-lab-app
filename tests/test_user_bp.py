import unittest
from app import app


class FlaskAppTestCase(unittest.TestCase):

    def setUp(self):
        """Налаштування клієнта тестування перед кожним тестом."""
        app.config["TESTING"] = True
        self.client = app.test_client()

        # 1. Створення контексту додатку (ОБОВ'ЯЗКОВО ДЛЯ РОБОТИ url_for У ТЕСТАХ)
        self.app_context = app.app_context()
        self.app_context.push()

    def tearDown(self):
        """Очищення після кожного тесту."""
        # 2. Видалення контексту після тесту
        self.app_context.pop()

    def test_greetings_page(self):
        """Тест маршруту /hi/<name>."""
        # ... (залишити без змін)
        response = self.client.get("/hi/John?age=30")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"JOHN", response.data)
        self.assertIn(b"30", response.data)

    def test_admin_page(self):
        """Тест маршруту /admin, який перенаправляє."""
        # ... (залишити без змін)
        response = self.client.get("/admin", follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"ADMINISTRATOR", response.data)
        self.assertIn(b"45", response.data)


if __name__ == "__main__":
    unittest.main()