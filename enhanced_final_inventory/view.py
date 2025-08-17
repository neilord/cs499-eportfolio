# enhanced_final_inventory/view.py
import tkinter as tk
from tkinter import ttk, messagebox

class InventoryView(tk.Tk):
    """Handles the main application GUI."""
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.title("Inventory Management System")
        self.geometry("750x500")

        # --- Main Frame ---
        main_frame = ttk.Frame(self, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # --- Display & Actions Frame ---
        display_actions_frame = ttk.Frame(main_frame)
        display_actions_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # --- Inventory Display ---
        display_frame = ttk.LabelFrame(display_actions_frame, text="Current Inventory")
        display_frame.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
        
        columns = ('id', 'name', 'quantity', 'price')
        self.tree = ttk.Treeview(display_frame, columns=columns, show='headings')
        self.tree.heading('id', text='Product ID'); self.tree.column('id', width=100)
        self.tree.heading('name', text='Name'); self.tree.column('name', width=200)
        self.tree.heading('quantity', text='Quantity'); self.tree.column('quantity', width=100)
        self.tree.heading('price', text='Price ($)'); self.tree.column('price', width=100)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar = ttk.Scrollbar(display_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # --- Actions Frame for Update/Delete ---
        actions_frame = ttk.Frame(display_actions_frame, padding="10")
        actions_frame.pack(side=tk.LEFT, fill=tk.Y)
        self.update_button = ttk.Button(actions_frame, text="Update Selected", command=self.controller.open_update_window)
        self.update_button.pack(pady=5, fill=tk.X)
        self.delete_button = ttk.Button(actions_frame, text="Delete Selected", command=self.controller.delete_product)
        self.delete_button.pack(pady=5, fill=tk.X)

        # --- Add Item Form ---
        form_frame = ttk.LabelFrame(main_frame, text="Add New Product")
        form_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(form_frame, text="ID:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.id_entry = ttk.Entry(form_frame); self.id_entry.grid(row=0, column=1, padx=5, pady=5, sticky='ew')
        ttk.Label(form_frame, text="Name:").grid(row=0, column=2, padx=5, pady=5, sticky='w')
        self.name_entry = ttk.Entry(form_frame); self.name_entry.grid(row=0, column=3, padx=5, pady=5, sticky='ew')
        ttk.Label(form_frame, text="Quantity:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.quantity_entry = ttk.Entry(form_frame); self.quantity_entry.grid(row=1, column=1, padx=5, pady=5, sticky='ew')
        ttk.Label(form_frame, text="Price:").grid(row=1, column=2, padx=5, pady=5, sticky='w')
        self.price_entry = ttk.Entry(form_frame); self.price_entry.grid(row=1, column=3, padx=5, pady=5, sticky='ew')
        self.add_button = ttk.Button(form_frame, text="Add Product", command=self.controller.add_product)
        self.add_button.grid(row=1, column=4, padx=10, pady=5, sticky='e')

    def get_selected_product_id(self):
        """Returns the ID of the selected item in the treeview."""
        selected_item = self.tree.focus()
        if not selected_item:
            return None
        return self.tree.item(selected_item)['values'][0]

    def update_inventory_display(self, products):
        for i in self.tree.get_children(): self.tree.delete(i)
        for product in products: self.tree.insert('', tk.END, values=(product.id, product.name, product.quantity, f"{product.price:.2f}"))

    def clear_form(self):
        self.id_entry.delete(0, tk.END); self.name_entry.delete(0, tk.END)
        self.quantity_entry.delete(0, tk.END); self.price_entry.delete(0, tk.END)
        self.id_entry.focus_set()

    def show_message(self, title, message): messagebox.showinfo(title, message)
    def show_error(self, title, message): messagebox.showerror(title, message)
    def ask_yes_no(self, title, message): return messagebox.askyesno(title, message)

class UpdateView(tk.Toplevel):
    """A pop-up window for updating a product."""
    def __init__(self, parent, controller, product):
        super().__init__(parent)
        self.controller = controller
        self.product_id = product.id
        self.title(f"Update Product: {product.name}")

        ttk.Label(self, text="Name:").grid(row=0, column=0, padx=5, pady=5)
        self.name_entry = ttk.Entry(self); self.name_entry.grid(row=0, column=1, padx=5, pady=5)
        self.name_entry.insert(0, product.name)
        
        ttk.Label(self, text="Quantity:").grid(row=1, column=0, padx=5, pady=5)
        self.quantity_entry = ttk.Entry(self); self.quantity_entry.grid(row=1, column=1, padx=5, pady=5)
        self.quantity_entry.insert(0, product.quantity)

        ttk.Label(self, text="Price:").grid(row=2, column=0, padx=5, pady=5)
        self.price_entry = ttk.Entry(self); self.price_entry.grid(row=2, column=1, padx=5, pady=5)
        self.price_entry.insert(0, product.price)

        save_button = ttk.Button(self, text="Save Changes", command=self.save)
        save_button.grid(row=3, column=0, columnspan=2, pady=10)
        self.transient(parent); self.grab_set()

    def save(self):
        new_name = self.name_entry.get()
        new_quantity = self.quantity_entry.get()
        new_price = self.price_entry.get()
        self.controller.perform_update(self.product_id, new_name, new_quantity, new_price)
        self.destroy()
