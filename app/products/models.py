# app/products/models.py

from typing import Optional
from datetime import datetime
from .. import db
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Float, ForeignKey, Boolean, DateTime, func  # ДОДАНО: func


# --- Модель Category залишається без змін ---
class Category(db.Model):
    # ... (код Category) ...
    __tablename__ = "categories"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(128), nullable=False, unique=True)

    products: Mapped[list["Product"]] = relationship(
        "Product",
        back_populates="category",
        lazy="select"
    )

    def __repr__(self) -> str:
        return f"<Category {self.name}>"


# --- Модель Product (Оновлена) ---

class Product(db.Model):
    __tablename__ = 'products'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    # НОВЕ: server_default=func.now() для генерації часу на рівні БД
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    category_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey('categories.id')
    )
    category: Mapped[Optional["Category"]] = relationship("Category", back_populates="products")

    def __repr__(self) -> str:
        cat_name = self.category.name if self.category else 'None'
        return f"<Product {self.name} ${self.price} category={cat_name}>"