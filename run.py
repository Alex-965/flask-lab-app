# run.py
# Імпортуємо глобальну змінну app
from app import app

if __name__ == "__main__":
    app.run(debug=True, port=5050)