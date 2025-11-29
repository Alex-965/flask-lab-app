from flask import Blueprint, render_template, request, flash, redirect, url_for
from app.forms import ContactForm
import logging

# Налаштування логування
logging.basicConfig(filename='app/contact_messages.log', level=logging.INFO,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

main_bp = Blueprint('main', __name__)



@main_bp.route('/')
def resume():
    return render_template(
        'resume.html',
        page_title='Мій Веб-Резюме',
        active_page='resume'
    )


@main_bp.route('/contacts', methods=['GET', 'POST'])
def contacts():
    form = ContactForm()

    if form.validate_on_submit():
        log_message = (
            f"--- Нове повідомлення ---\n"
            f"Ім'я: {form.name.data}\n"
            f"Email: {form.email.data}\n"
            f"Телефон: {form.phone.data}\n"
            f"Тема: {form.subject.data}\n"
            f"Повідомлення:\n{form.message.data}\n"
            f"--------------------------"
        )
        logging.info(log_message)

        flash(f"Повідомлення від {form.name.data} ({form.email.data}) успішно відправлено і записано!", 'success')

        return redirect(url_for('main.contacts'))

    elif request.method == 'POST' and not form.validate_on_submit():
        flash("Помилка при відправленні форми. Перевірте поля.", 'danger')

    return render_template(
        'contacts.html',
        page_title='Контакти',
        active_page='contacts',
        form=form
    )