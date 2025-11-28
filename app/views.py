from flask import Blueprint, render_template

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def resume():
    return render_template(
        'resume.html',
        page_title='Мій Веб-Резюме',
        active_page='resume'
    )

@main_bp.route('/contacts')
def contacts():
    return render_template(
        'contacts.html',
        page_title='Контакти',
        active_page='contacts'
    )