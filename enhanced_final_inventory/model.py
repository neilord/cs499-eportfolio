# enhanced_final_inventory/model.py
import sqlite3

class Product:
    """Represents a single product item."""
    def __init__(self, id, name, quantity, price):
        self.id = id
        self.name = name
        self.quantity = quantity
        self.price = price

class InventoryModel:
    """
    Handles all data operations with a secure SQLite database.
    Implements full CRUD (Create, Read, Update, Delete) functionality.
    """
    def __init__(self, db_name="inventory.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self._create_table()

    def _create_table(self):
        """Creates the products table if it doesn't exist."""
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                price REAL NOT NULL
            )
        ''')
        self.conn.commit()

    def get_all_products(self):
        """(Read) Retrieves all products from the database."""
        self.cursor.execute("SELECT * FROM products ORDER BY name")
        rows = self.cursor.fetchall()
        return [Product(*row) for row in rows]
    
    def get_product(self, product_id):
        """(Read) Retrieves a single product by its ID."""
        self.cursor.execute("SELECT * FROM products WHERE id=?", (product_id,))
        row = self.cursor.fetchone()
        return Product(*row) if row else None

    def add_product(self, product):
        """(Create) Adds a new product to the database."""
        try:
            # Using parameterized queries to prevent SQL injection.
            self.cursor.execute(
                "INSERT INTO products (id, name, quantity, price) VALUES (?, ?, ?, ?)",
                (product.id, product.name, product.quantity, product.price)
            )
            self.conn.commit()
            return True, "Product added successfully."
        except sqlite3.IntegrityError:
            return False, f"Error: Product ID '{product.id}' already exists."
        except Exception as e:
            return False, f"An unexpected error occurred: {e}"

    def update_product(self, product_id, new_name, new_quantity, new_price):
        """(Update) Updates an existing product's details."""
        try:
            self.cursor.execute(
                "UPDATE products SET name=?, quantity=?, price=? WHERE id=?",
                (new_name, new_quantity, new_price, product_id)
            )
            self.conn.commit()
            return True, "Product updated successfully."
        except Exception as e:
            return False, f"An unexpected error occurred: {e}"

    def delete_product(self, product_id):
        """(Delete) Removes a product from the database."""
        try:
            self.cursor.execute("DELETE FROM products WHERE id=?", (product_id,))
            self.conn.commit()
            return True, "Product deleted successfully."
        except Exception as e:
            return False, f"An unexpected error occurred: {e}"

    def __del__(self):
        """Ensures the database connection is closed when the object is destroyed."""
        if self.conn:
            self.conn.close()
