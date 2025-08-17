# original_inventory.py
# Andrei Shostak
# Original artifact from IT-145: Foundation in Application Development
# This version uses a fragile CSV file for data persistence.

import csv

INVENTORY_FILE = 'inventory.csv'

def load_inventory():
    inventory = []
    try:
        with open(INVENTORY_FILE, mode='r', newline='') as file:
            reader = csv.reader(file)
            next(reader, None) # Skip header
            for row in reader:
                if row: inventory.append(row)
    except FileNotFoundError:
        with open(INVENTORY_FILE, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['ID', 'Name', 'Quantity', 'Price'])
    return inventory

def save_inventory(inventory):
    with open(INVENTORY_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['ID', 'Name', 'Quantity', 'Price'])
        writer.writerows(inventory)

# ... (rest of the functions: view_inventory, add_item, main_menu) ...
# The user already has the full file; this is a placeholder for brevity.
# The full file is provided in the thought process and previous turns.
def view_inventory(inventory):
    print("\n--- Current Inventory ---")
    print(f"{'ID':<5} {'Name':<20} {'Quantity':<10} {'Price':<10}")
    print("-" * 45)
    for item in inventory:
        print(f"{item[0]:<5} {item[1]:<20} {item[2]:<10} ${item[3]:<10}")
    print("-" * 45)

def add_item(inventory):
    print("\n--- Add New Item ---")
    item_id = input("Enter item ID: ")
    for item in inventory:
        if item[0] == item_id:
            print("Error: An item with this ID already exists.")
            return
    name = input("Enter item name: ")
    quantity = input("Enter item quantity: ")
    price = input("Enter item price: ")
    inventory.append([item_id, name, quantity, price])
    save_inventory(inventory)
    print(f"Item '{name}' added successfully.")

def main_menu():
    inventory = load_inventory()
    while True:
        print("\nInventory Management System")
        print("1. View Inventory")
        print("2. Add Item")
        print("3. Exit")
        choice = input("Enter your choice: ")
        if choice == '1': view_inventory(inventory)
        elif choice == '2': add_item(inventory)
        elif choice == '3': break
        else: print("Invalid choice.")

if __name__ == "__main__":
    main_menu()