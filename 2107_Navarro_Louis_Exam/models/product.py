from database.db import get_db
from builtins import float, int

class ProductService:
    """
    Service class for handling Product-related database operations.
    Demonstrates OOP principles as required.
    """

    @staticmethod
    def add(name, stock, price):
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO products (name, stock, price)
            VALUES (?, ?, ?)
        """, (name, stock, price))

        conn.commit()

    @staticmethod
    def update(id, name, stock, price):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE products SET name = ?, stock = ?, price = ? WHERE id = ?",
            (name, int(stock), float(price), id)
        )
        conn.commit()

    @staticmethod
    def get_all():
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products ORDER BY name ASC")
        return cursor.fetchall()

    @staticmethod
    def get_by_id(product_id):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products WHERE id = ?", (product_id,))
        return cursor.fetchone()

    @staticmethod
    def delete(product_id):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
        conn.commit()

    @staticmethod
    def deduct_stock(product_id, quantity):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE products 
            SET stock = stock - ?
            WHERE id = ? AND stock >= ?
        """, (quantity, product_id, quantity))
        conn.commit()

# Backward compatibility wrappers (optional, but requested to change app.py to use class)
# We will use the Class in app.py directly to show usage of OOP.
