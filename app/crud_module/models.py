from typing import Optional
from datetime import datetime
from .. import db
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Float, ForeignKey, Text, func, Boolean, DateTime
from flask_login import UserMixin


class RoomType(db.Model):
    __tablename__ = 'room_types'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text)

    rooms: Mapped[list["Room"]] = relationship(back_populates='room_type')

    def __repr__(self):
        return f"<RoomType {self.name}>"


class Room(db.Model):
    __tablename__ = 'rooms'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    number: Mapped[str] = mapped_column(String(10), unique=True, nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)

    type_id: Mapped[int] = mapped_column(ForeignKey('room_types.id'))
    room_type: Mapped["RoomType"] = relationship(back_populates='rooms')

    capacity: Mapped[int] = mapped_column(Integer, default=1)
    is_available: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    creator: Mapped["User"] = relationship(back_populates='rooms_created')

    def __repr__(self):
        return f"<Room {self.number} ({self.room_type.name if self.room_type else 'N/A'})>"


class User(db.Model, UserMixin):
    __tablename__ = 'users'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    username: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(128), nullable=False)

    rooms_created: Mapped[list["Room"]] = relationship(back_populates='creator', cascade="all, delete-orphan")