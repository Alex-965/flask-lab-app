from flask import render_template, redirect, url_for, flash, request
from . import crud_bp
from .forms import RoomForm
from .models import Room, RoomType, User
from .. import db, csrf
from sqlalchemy import select, or_
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash



@crud_bp.route('/register', methods=['GET', 'POST'])
@csrf.exempt
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        if not db.session.execute(select(User).filter_by(username=username)).scalar_one_or_none():
            hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
            new_user = User(username=username, email=email, password_hash=hashed_password)
            db.session.add(new_user)
            db.session.commit()
            flash('Реєстрація успішна! Увійдіть.', 'success')
            return redirect(url_for('crud.login'))
        else:
            flash('Користувач з таким ім\'ям вже існує.', 'danger')

    return render_template('crud/register.html')


@crud_bp.route('/login', methods=['GET', 'POST'])
@csrf.exempt
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = db.session.execute(select(User).filter_by(username=username)).scalar_one_or_none()

        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            flash('Вхід успішний.', 'success')
            return redirect(url_for('crud.list_rooms'))
        else:
            flash('Невірний логін або пароль.', 'danger')

    return render_template('crud/login.html')


@crud_bp.route('/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    flash('Ви вийшли з системи.', 'info')
    return redirect(url_for('crud.login'))

@crud_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create_room():
    form = RoomForm()

    if form.validate_on_submit():
        new_room = Room(
            number=form.number.data,
            price=form.price.data,
            description=form.description.data,
            type_id=form.type_id.data,
            capacity=form.capacity.data,
            is_available=form.is_available.data,
            user_id=current_user.id
        )
        db.session.add(new_room)
        db.session.commit()
        flash(f'Номер {new_room.number} успішно додано!', 'success')
        return redirect(url_for('crud.list_rooms'))

    return render_template('crud/create_room.html', form=form, action='Створити')

@crud_bp.route('/')
def list_rooms():
    sort_by = request.args.get('sort', 'number')
    search_query = request.args.get('search', '')

    stmt = select(Room).order_by(getattr(Room, sort_by))

    if search_query:
        stmt = stmt.filter(or_(
            Room.number.ilike(f'%{search_query}%'),
            Room.description.ilike(f'%{search_query}%')
        ))

    rooms = db.session.execute(stmt).scalars().all()

    return render_template('crud/list_rooms.html', rooms=rooms, search_query=search_query, sort_by=sort_by)


@crud_bp.route('/<int:room_id>')
def room_details(room_id):
    room = db.session.execute(select(Room).filter_by(id=room_id)).scalar_one_or_none()
    if room is None:
        flash('Номер не знайдено.', 'danger')
        return redirect(url_for('crud.list_rooms'))

    return render_template('crud/room_details.html', room=room)


@crud_bp.route('/<int:room_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_room(room_id):
    room = db.session.execute(select(Room).filter_by(id=room_id)).scalar_one_or_none()

    if room is None:
        flash('Номер не знайдено.', 'danger')
        return redirect(url_for('crud.list_rooms'))

    # П.10: ПЕРЕВІРКА АВТОРИЗАЦІЇ (Доступно тільки власнику)
    if room.user_id != current_user.id:
        flash('Ви можете редагувати лише створені вами записи.', 'danger')
        return redirect(url_for('crud.room_details', room_id=room.id))

    form = RoomForm(obj=room)

    if form.validate_on_submit():
        form.populate_obj(room)
        db.session.commit()
        flash(f'Номер {room.number} успішно оновлено!', 'success')
        return redirect(url_for('crud.room_details', room_id=room.id))

    return render_template('crud/create_room.html', form=form, action='Редагувати')


@crud_bp.route('/<int:room_id>/delete', methods=['POST'])
@login_required
def delete_room(room_id):
    room = db.session.execute(select(Room).filter_by(id=room_id)).scalar_one_or_none()

    if room is None:
        flash('Номер не знайдено.', 'danger')
        return redirect(url_for('crud.list_rooms'))

    if room.user_id != current_user.id:
        flash('Ви можете видаляти лише створені вами записи.', 'danger')
        return redirect(url_for('crud.room_details', room_id=room.id))

    db.session.delete(room)
    db.session.commit()
    flash(f'Номер {room.number} успішно видалено.', 'warning')
    return redirect(url_for('crud.list_rooms'))