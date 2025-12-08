"""Insert data into products table

Revision ID: aa2dbfb3dd8b
Revises: 6f623a91ef92
Create Date: 2025-12-05 19:41:08.382632

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import table, column


# revision identifiers, used by Alembic.
revision = 'aa2dbfb3dd8b'
down_revision = '6f623a91ef92'
branch_labels = None
depends_on = None


def upgrade():
    categories_table = table('categories',
                             # ВИДАЛЕНО: column('id', sa.Integer)
                             column('name', sa.String)
                             )
    products_table = table('products',
                           column('name', sa.String),
                           column('price', sa.Float),
                           column('active', sa.Boolean),
                           column('category_id', sa.Integer)
                           )

    op.bulk_insert(categories_table, [
        {'name': 'Electronics'},
        {'name': 'Books'},
        {'name': 'Clothing'},
    ])


    op.bulk_insert(products_table, [
        {'name': 'Laptop', 'price': 1200.0, 'active': True, 'category_id': 2},  # Electronics (ID 2)
        {'name': 'Smartphone', 'price': 800.0, 'active': True, 'category_id': 2},  # Electronics (ID 2)
        {'name': 'Novel', 'price': 20.0, 'active': True, 'category_id': 3},  # Books (ID 3)
        {'name': 'T-Shirt', 'price': 25.0, 'active': False, 'category_id': 4},  # Clothing (ID 4)
    ])


def downgrade():

    op.execute("""
        DELETE FROM products
        WHERE name IN ('Laptop', 'Smartphone', 'Novel', 'T-Shirt');
    """)


    op.execute("""
        DELETE FROM categories
        WHERE name IN ('Electronics', 'Books', 'Clothing');
    """)
