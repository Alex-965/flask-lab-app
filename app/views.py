# app/views.py

from flask import Blueprint, render_template

# Створення Blueprint для основних маршрутів (Резюме та Контакти)
main_bp = Blueprint('main', __name__)

# Маршрут для сторінки "Резюме" (головна сторінка)
@main_bp.route('/')
def resume():
    return render_template(
        'resume.html',
        page_title='Мій Веб-Резюме',
        active_page='resume'
    )

# Маршрут для сторінки "Контакти"
@main_bp.route('/contacts')
def contacts():
    return render_template(
        'contacts.html',
        page_title='Контакти',
        active_page='contacts'
    )