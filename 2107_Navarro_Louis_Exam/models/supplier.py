from database.db import get_db

class SupplierService:
    """
    Service class for handling Supplier-related database operations.
    """

    @staticmethod
    def check_migration():
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("PRAGMA table_info(suppliers)")
        columns = [info[1] for info in cursor.fetchall()]
        if "products_supplied" not in columns:
            cursor.execute("ALTER TABLE suppliers ADD COLUMN products_supplied TEXT")
            conn.commit()

    @staticmethod
    def add(name, contact, phone, products_supplied):
        SupplierService.check_migration()
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO suppliers (name, contact, phone, products_supplied)
            VALUES (?, ?, ?, ?)
        """, (name, contact, phone, products_supplied))

        conn.commit()

    @staticmethod
    def update(id, name, contact, phone, products_supplied):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE suppliers SET name = ?, contact = ?, phone = ?, products_supplied = ? WHERE id = ?",
            (name, contact, phone, products_supplied, id)
        )
        conn.commit()

    @staticmethod
    def get_all():
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM suppliers ORDER BY name ASC")
        return cursor.fetchall()

    @staticmethod
    def get_by_id(supplier_id):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM suppliers WHERE id = ?", (supplier_id,))
        return cursor.fetchone()

    @staticmethod
    def delete(supplier_id):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM suppliers WHERE id = ?", (supplier_id,))
        conn.commit()

    @staticmethod
    def find_by_product_name(product_name):
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM suppliers")
        suppliers = cursor.fetchall()
        
        for s in suppliers:
            # s[4] is products_supplied string
            if s[4]:
                p_list = [p.strip().lower() for p in s[4].split(",")]
                if product_name.lower() in p_list:
                    return s
        return None
