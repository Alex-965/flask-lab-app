# run.py (Розміщення: у корені проєкту)
# Цей файл потрібен для запуску Flask CLI (flask run, flask db та ін.)

from app import create_app

# Створюємо об'єкт додатка, який Flask CLI може знайти автоматично
app = create_app()

if __name__ == '__main__':
    app.run(debug=True)