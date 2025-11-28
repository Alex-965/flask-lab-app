# app/products/views.py
from flask import render_template
from . import products_bp


# Маршрут /products/
@products_bp.route('/')
def list_products():
    products_data = [
        {'id': 1, 'name': 'Python Course', 'price': 199},
        {'id': 2, 'name': 'Flask Tutorial', 'price': 49},
        {'id': 3, 'name': 'Webdev Tools', 'price': 99}
    ]

    return render_template(
        "products/list.html",
        page_title="Продукція",
        products=products_data
    )