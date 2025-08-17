# enhanced_final_inventory/controller.py
from model import InventoryModel, Product
from view import InventoryView, UpdateView

class MainController:
    """Connects the Model and the View, handling all application logic."""
    def __init__(self):
        self.model = InventoryModel()
        self.view = InventoryView(self)
        self.refresh_inventory_display()

    def run(self):
        self.view.mainloop()

    def refresh_inventory_display(self):
        products = self.model.get_all_products()
        self.view.update_inventory_display(products)

    def add_product(self):
        pid = self.view.id_entry.get(); name = self.view.name_entry.get()
        quantity_str = self.view.quantity_entry.get(); price_str = self.view.price_entry.get()

        if not all([pid, name, quantity_str, price_str]):
            self.view.show_error("Validation Error", "All fields are required.")
            return

        try:
            quantity = int(quantity_str); price = float(price_str)
            if quantity < 0 or price < 0: raise ValueError("Values cannot be negative.")
        except ValueError:
            self.view.show_error("Validation Error", "Quantity must be an integer and Price must be a number.")
            return

        new_product = Product(id=pid, name=name, quantity=quantity, price=price)
        success, message = self.model.add_product(new_product)

        if success:
            self.view.show_message("Success", message)
            self.refresh_inventory_display(); self.view.clear_form()
        else:
            self.view.show_error("Database Error", message)

    def delete_product(self):
        product_id = self.view.get_selected_product_id()
        if not product_id:
            self.view.show_error("Selection Error", "Please select a product to delete.")
            return

        if self.view.ask_yes_no("Confirm Delete", f"Are you sure you want to delete product ID {product_id}?"):
            success, message = self.model.delete_product(product_id)
            if success:
                self.view.show_message("Success", message)
                self.refresh_inventory_display()
            else:
                self.view.show_error("Database Error", message)

    def open_update_window(self):
        product_id = self.view.get_selected_product_id()
        if not product_id:
            self.view.show_error("Selection Error", "Please select a product to update.")
            return
        
        product_to_update = self.model.get_product(product_id)
        if product_to_update:
            UpdateView(self.view, self, product_to_update)
        else:
            self.view.show_error("Error", "Could not find the selected product in the database.")

    def perform_update(self, product_id, new_name, new_quantity_str, new_price_str):
        try:
            new_quantity = int(new_quantity_str); new_price = float(new_price_str)
        except ValueError:
            self.view.show_error("Validation Error", "Quantity must be an integer and Price must be a number.")
            return

        success, message = self.model.update_product(product_id, new_name, new_quantity, new_price)
        if success:
            self.view.show_message("Success", message)
            self.refresh_inventory_display()
        else:
            self.view.show_error("Database Error", message)
