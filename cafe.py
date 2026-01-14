import json
import os
from datetime import datetime
from collections import defaultdict

class CafeManagementSystem:
    def __init__(self):
        self.menu = self.load_data('menu.json', self.default_menu())
        self.orders = self.load_data('orders.json', [])
        self.inventory = self.load_data('inventory.json', self.default_inventory())
        self.sales_records = self.load_data('sales.json', [])
        self.current_order = []
        
    def default_menu(self):
        return [
            {"id": 1, "name": "Espresso", "category": "Coffee", "price": 3.50, "cost": 1.20},
            {"id": 2, "name": "Cappuccino", "category": "Coffee", "price": 4.50, "cost": 1.80},
            {"id": 3, "name": "Latte", "category": "Coffee", "price": 4.75, "cost": 2.00},
            {"id": 4, "name": "Americano", "category": "Coffee", "price": 3.75, "cost": 1.50},
            {"id": 5, "name": "Mocha", "category": "Coffee", "price": 5.00, "cost": 2.20},
            {"id": 6, "name": "Black Tea", "category": "Tea", "price": 2.50, "cost": 0.80},
            {"id": 7, "name": "Green Tea", "category": "Tea", "price": 2.75, "cost": 0.90},
            {"id": 8, "name": "Chai Latte", "category": "Tea", "price": 4.25, "cost": 1.60},
            {"id": 9, "name": "Hot Chocolate", "category": "Beverage", "price": 4.00, "cost": 1.50},
            {"id": 10, "name": "Croissant", "category": "Pastry", "price": 3.25, "cost": 1.20},
            {"id": 11, "name": "Blueberry Muffin", "category": "Pastry", "price": 3.50, "cost": 1.30},
            {"id": 12, "name": "Chocolate Cake", "category": "Dessert", "price": 5.50, "cost": 2.00},
            {"id": 13, "name": "Bagel with Cream Cheese", "category": "Food", "price": 4.75, "cost": 1.80},
            {"id": 14, "name": "Sandwich", "category": "Food", "price": 6.50, "cost": 2.50},
            {"id": 15, "name": "Salad", "category": "Food", "price": 7.25, "cost": 2.80}
        ]
    
    def default_inventory(self):
        return [
            {"id": 1, "name": "Coffee Beans", "unit": "kg", "quantity": 10.0, "reorder_level": 2.0},
            {"id": 2, "name": "Milk", "unit": "liters", "quantity": 20.0, "reorder_level": 5.0},
            {"id": 3, "name": "Sugar", "unit": "kg", "quantity": 5.0, "reorder_level": 1.0},
            {"id": 4, "name": "Tea Leaves", "unit": "kg", "quantity": 2.0, "reorder_level": 0.5},
            {"id": 5, "name": "Cocoa Powder", "unit": "kg", "quantity": 3.0, "reorder_level": 0.5},
            {"id": 6, "name": "Flour", "unit": "kg", "quantity": 15.0, "reorder_level": 3.0},
            {"id": 7, "name": "Butter", "unit": "kg", "quantity": 5.0, "reorder_level": 1.0},
            {"id": 8, "name": "Eggs", "unit": "dozen", "quantity": 6.0, "reorder_level": 2.0},
            {"id": 9, "name": "Cheese", "unit": "kg", "quantity": 4.0, "reorder_level": 1.0},
            {"id": 10, "name": "Vegetables", "unit": "kg", "quantity": 8.0, "reorder_level": 2.0}
        ]
    
    def load_data(self, filename, default_data):
        """Load data from a JSON file or return default data if file doesn't exist"""
        if os.path.exists(filename):
            try:
                with open(filename, 'r') as file:
                    return json.load(file)
            except (json.JSONDecodeError, IOError):
                return default_data
        return default_data
    
    def save_data(self, filename, data):
        """Save data to a JSON file"""
        with open(filename, 'w') as file:
            json.dump(data, file, indent=4)
    
    def display_menu(self):
        """Display the cafe menu categorized by item type"""
        print("\n" + "="*60)
        print("CAFE MENU".center(60))
        print("="*60)
        
        categories = {}
        for item in self.menu:
            category = item["category"]
            if category not in categories:
                categories[category] = []
            categories[category].append(item)
        
        for category, items in categories.items():
            print(f"\n{category.upper()}")
            print("-"*40)
            for item in items:
                print(f"{item['id']:3}. {item['name']:30} ${item['price']:6.2f}")
    
    def take_order(self):
        """Take a new order from customer"""
        self.current_order = []
        print("\n" + "="*60)
        print("NEW ORDER".center(60))
        print("="*60)
        
        while True:
            self.display_menu()
            print("\nEnter item ID to add to order (0 to finish order):")
            
            try:
                item_id = int(input("Item ID: "))
                
                if item_id == 0:
                    if not self.current_order:
                        print("Order cancelled. No items added.")
                        return
                    break
                
                # Find the selected item
                selected_item = None
                for item in self.menu:
                    if item["id"] == item_id:
                        selected_item = item
                        break
                
                if not selected_item:
                    print("Invalid item ID. Please try again.")
                    continue
                
                quantity = int(input(f"Quantity for {selected_item['name']}: "))
                
                if quantity <= 0:
                    print("Quantity must be at least 1.")
                    continue
                
                # Check if item already in order
                found = False
                for order_item in self.current_order:
                    if order_item["id"] == item_id:
                        order_item["quantity"] += quantity
                        found = True
                        break
                
                if not found:
                    self.current_order.append({
                        "id": selected_item["id"],
                        "name": selected_item["name"],
                        "price": selected_item["price"],
                        "quantity": quantity,
                        "cost": selected_item["cost"]
                    })
                
                print(f"Added {quantity} x {selected_item['name']} to order.")
                
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        self.process_order()
    
    def process_order(self):
        """Process the current order and generate bill"""
        if not self.current_order:
            return
        
        print("\n" + "="*60)
        print("ORDER SUMMARY".center(60))
        print("="*60)
        
        subtotal = 0
        total_cost = 0
        
        print("\nItems Ordered:")
        print("-"*60)
        for item in self.current_order:
            item_total = item["price"] * item["quantity"]
            item_cost = item["cost"] * item["quantity"]
            subtotal += item_total
            total_cost += item_cost
            print(f"{item['name']:30} {item['quantity']:3} x ${item['price']:5.2f} = ${item_total:6.2f}")
        
        # Calculate tax
        tax_rate = 0.08  # 8% tax
        tax = subtotal * tax_rate
        
        # Calculate total
        total = subtotal + tax
        
        # Calculate profit
        profit = subtotal - total_cost
        
        print("-"*60)
        print(f"{'Subtotal:':40} ${subtotal:6.2f}")
        print(f"{'Tax (8%):':40} ${tax:6.2f}")
        print(f"{'Total:':40} ${total:6.2f}")
        print(f"{'Estimated Profit:':40} ${profit:6.2f}")
        
        # Ask for payment
        print("\nPayment Details:")
        while True:
            try:
                amount_paid = float(input("Amount paid by customer: $"))
                if amount_paid < total:
                    print(f"Insufficient payment. Total is ${total:.2f}")
                else:
                    change = amount_paid - total
                    print(f"Change: ${change:.2f}")
                    break
            except ValueError:
                print("Invalid amount. Please enter a number.")
        
        # Save the order
        order_record = {
            "order_id": len(self.orders) + 1,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "items": self.current_order.copy(),
            "subtotal": subtotal,
            "tax": tax,
            "total": total,
            "profit": profit,
            "amount_paid": amount_paid,
            "change": change
        }
        
        self.orders.append(order_record)
        
        # Update sales records
        self.update_sales(order_record)
        
        # Update inventory (simplified - in real system would have recipe mapping)
        self.update_inventory()
        
        # Save data
        self.save_data('orders.json', self.orders)
        self.save_data('sales.json', self.sales_records)
        self.save_data('inventory.json', self.inventory)
        
        # Print receipt
        self.print_receipt(order_record)
        
        # Clear current order
        self.current_order = []
        
        print("\nOrder completed successfully!")
    
    def update_sales(self, order_record):
        """Update sales records with new order"""
        # Group by date for daily sales tracking
        order_date = order_record["date"].split()[0]  # Get date part only
        
        # Check if we have a record for this date
        found = False
        for record in self.sales_records:
            if record["date"] == order_date:
                record["total_sales"] += order_record["total"]
                record["total_orders"] += 1
                record["total_profit"] += order_record["profit"]
                found = True
                break
        
        # If no record for this date, create one
        if not found:
            self.sales_records.append({
                "date": order_date,
                "total_sales": order_record["total"],
                "total_orders": 1,
                "total_profit": order_record["profit"]
            })
    
    def update_inventory(self):
        """Update inventory based on items sold (simplified version)"""
        # This is a simplified version. In a real system, you'd have recipes
        # that map menu items to inventory items and quantities
        print("\nNote: Inventory update would be based on recipe mapping.")
        print("In a full system, this would deduct specific quantities from inventory.")
    
    def print_receipt(self, order):
        """Print a receipt for the order"""
        print("\n" + "="*60)
        print("CAFE RECEIPT".center(60))
        print("="*60)
        print(f"Order #: {order['order_id']}")
        print(f"Date: {order['date']}")
        print("-"*60)
        
        for item in order['items']:
            item_total = item["price"] * item["quantity"]
            print(f"{item['name']:30} {item['quantity']:3} x ${item['price']:5.2f} = ${item_total:6.2f}")
        
        print("-"*60)
        print(f"{'Subtotal:':40} ${order['subtotal']:6.2f}")
        print(f"{'Tax (8%):':40} ${order['tax']:6.2f}")
        print(f"{'Total:':40} ${order['total']:6.2f}")
        print(f"{'Amount Paid:':40} ${order['amount_paid']:6.2f}")
        print(f"{'Change:':40} ${order['change']:6.2f}")
        print("="*60)
        print("Thank you for visiting!".center(60))
        print("="*60)
    
    def view_orders(self):
        """View all past orders"""
        print("\n" + "="*60)
        print("ORDER HISTORY".center(60))
        print("="*60)
        
        if not self.orders:
            print("\nNo orders found.")
            return
        
        for order in self.orders:
            print(f"\nOrder #{order['order_id']} - {order['date']}")
            print(f"Total: ${order['total']:.2f} | Profit: ${order['profit']:.2f}")
            print("-"*40)
    
    def view_sales_report(self):
        """View sales reports"""
        print("\n" + "="*60)
        print("SALES REPORT".center(60))
        print("="*60)
        
        if not self.sales_records:
            print("\nNo sales data available.")
            return
        
        print("\nDaily Sales Summary:")
        print("-"*60)
        print(f"{'Date':12} {'Orders':8} {'Sales':12} {'Profit':12}")
        print("-"*60)
        
        total_orders = 0
        total_sales = 0
        total_profit = 0
        
        for record in self.sales_records:
            print(f"{record['date']:12} {record['total_orders']:8} ${record['total_sales']:10.2f} ${record['total_profit']:10.2f}")
            total_orders += record['total_orders']
            total_sales += record['total_sales']
            total_profit += record['total_profit']
        
        print("-"*60)
        print(f"{'TOTAL':12} {total_orders:8} ${total_sales:10.2f} ${total_profit:10.2f}")
        
        # Calculate averages if we have data
        if self.sales_records:
            avg_sales = total_sales / len(self.sales_records)
            avg_profit = total_profit / len(self.sales_records)
            print("\nDaily Averages:")
            print(f"Average Daily Sales: ${avg_sales:.2f}")
            print(f"Average Daily Profit: ${avg_profit:.2f}")
    
    def manage_inventory(self):
        """View and manage inventory"""
        while True:
            print("\n" + "="*60)
            print("INVENTORY MANAGEMENT".center(60))
            print("="*60)
            print("\n1. View Inventory")
            print("2. Add Stock")
            print("3. Check Low Stock Items")
            print("4. Back to Main Menu")
            
            choice = input("\nEnter your choice: ")
            
            if choice == "1":
                self.view_inventory()
            elif choice == "2":
                self.add_stock()
            elif choice == "3":
                self.check_low_stock()
            elif choice == "4":
                break
            else:
                print("Invalid choice. Please try again.")
    
    def view_inventory(self):
        """View current inventory"""
        print("\n" + "="*60)
        print("CURRENT INVENTORY".center(60))
        print("="*60)
        
        print(f"\n{'ID':4} {'Item':20} {'Quantity':12} {'Unit':10} {'Reorder Level':15}")
        print("-"*60)
        
        for item in self.inventory:
            print(f"{item['id']:4} {item['name']:20} {item['quantity']:12.2f} {item['unit']:10} {item['reorder_level']:15.2f}")
    
    def add_stock(self):
        """Add stock to inventory items"""
        self.view_inventory()
        
        try:
            item_id = int(input("\nEnter item ID to add stock (0 to cancel): "))
            
            if item_id == 0:
                return
            
            # Find the item
            selected_item = None
            for item in self.inventory:
                if item["id"] == item_id:
                    selected_item = item
                    break
            
            if not selected_item:
                print("Invalid item ID.")
                return
            
            quantity = float(input(f"Enter quantity to add to {selected_item['name']} (in {selected_item['unit']}): "))
            
            if quantity <= 0:
                print("Quantity must be positive.")
                return
            
            selected_item["quantity"] += quantity
            
            # Save the updated inventory
            self.save_data('inventory.json', self.inventory)
            
            print(f"Added {quantity} {selected_item['unit']} of {selected_item['name']}.")
            print(f"New quantity: {selected_item['quantity']} {selected_item['unit']}")
            
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    def check_low_stock(self):
        """Check items that are below reorder level"""
        print("\n" + "="*60)
        print("LOW STOCK ITEMS".center(60))
        print("="*60)
        
        low_stock_items = [item for item in self.inventory if item["quantity"] < item["reorder_level"]]
        
        if not low_stock_items:
            print("\nAll items are sufficiently stocked.")
            return
        
        print(f"\n{'ID':4} {'Item':20} {'Current':12} {'Reorder Level':15} {'Unit':10}")
        print("-"*60)
        
        for item in low_stock_items:
            print(f"{item['id']:4} {item['name']:20} {item['quantity']:12.2f} {item['reorder_level']:15.2f} {item['unit']:10}")
    
    def manage_menu(self):
        """Manage the cafe menu"""
        while True:
            print("\n" + "="*60)
            print("MENU MANAGEMENT".center(60))
            print("="*60)
            print("\n1. View Menu Items")
            print("2. Add Menu Item")
            print("3. Update Menu Item")
            print("4. Remove Menu Item")
            print("5. Back to Main Menu")
            
            choice = input("\nEnter your choice: ")
            
            if choice == "1":
                self.display_menu()
            elif choice == "2":
                self.add_menu_item()
            elif choice == "3":
                self.update_menu_item()
            elif choice == "4":
                self.remove_menu_item()
            elif choice == "5":
                break
            else:
                print("Invalid choice. Please try again.")
    
    def add_menu_item(self):
        """Add a new item to the menu"""
        print("\n" + "="*60)
        print("ADD MENU ITEM".center(60))
        print("="*60)
        
        try:
            # Find the next available ID
            new_id = max(item["id"] for item in self.menu) + 1
            
            name = input("Item name: ")
            category = input("Category (Coffee, Tea, Pastry, etc.): ")
            price = float(input("Price: $"))
            cost = float(input("Cost: $"))
            
            new_item = {
                "id": new_id,
                "name": name,
                "category": category,
                "price": price,
                "cost": cost
            }
            
            self.menu.append(new_item)
            self.save_data('menu.json', self.menu)
            
            print(f"\nMenu item '{name}' added successfully!")
            
        except ValueError:
            print("Invalid input. Price and cost must be numbers.")
    
    def update_menu_item(self):
        """Update an existing menu item"""
        self.display_menu()
        
        try:
            item_id = int(input("\nEnter item ID to update (0 to cancel): "))
            
            if item_id == 0:
                return
            
            # Find the item
            selected_item = None
            for item in self.menu:
                if item["id"] == item_id:
                    selected_item = item
                    break
            
            if not selected_item:
                print("Invalid item ID.")
                return
            
            print(f"\nUpdating item: {selected_item['name']}")
            print("Leave field blank to keep current value.")
            
            name = input(f"New name [{selected_item['name']}]: ")
            if name:
                selected_item["name"] = name
            
            category = input(f"New category [{selected_item['category']}]: ")
            if category:
                selected_item["category"] = category
            
            price = input(f"New price [${selected_item['price']}]: ")
            if price:
                selected_item["price"] = float(price)
            
            cost = input(f"New cost [${selected_item['cost']}]: ")
            if cost:
                selected_item["cost"] = float(cost)
            
            self.save_data('menu.json', self.menu)
            
            print(f"\nMenu item updated successfully!")
            
        except ValueError:
            print("Invalid input. Price and cost must be numbers.")
    
    def remove_menu_item(self):
        """Remove an item from the menu"""
        self.display_menu()
        
        try:
            item_id = int(input("\nEnter item ID to remove (0 to cancel): "))
            
            if item_id == 0:
                return
            
            # Find the item
            for i, item in enumerate(self.menu):
                if item["id"] == item_id:
                    removed_item = self.menu.pop(i)
                    self.save_data('menu.json', self.menu)
                    print(f"\nMenu item '{removed_item['name']}' removed successfully!")
                    return
            
            print("Invalid item ID.")
            
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    def main_menu(self):
        """Display the main menu and handle user choices"""
        while True:
            print("\n" + "="*60)
            print("CAFE MANAGEMENT SYSTEM".center(60))
            print("="*60)
            print("\n1. New Order")
            print("2. View Menu")
            print("3. Order History")
            print("4. Sales Report")
            print("5. Inventory Management")
            print("6. Menu Management")
            print("7. Exit")
            
            choice = input("\nEnter your choice: ")
            
            if choice == "1":
                self.take_order()
            elif choice == "2":
                self.display_menu()
                input("\nPress Enter to continue...")
            elif choice == "3":
                self.view_orders()
                input("\nPress Enter to continue...")
            elif choice == "4":
                self.view_sales_report()
                input("\nPress Enter to continue...")
            elif choice == "5":
                self.manage_inventory()
            elif choice == "6":
                self.manage_menu()
            elif choice == "7":
                print("\nThank you for using Cafe Management System!")
                break
            else:
                print("Invalid choice. Please try again.")

def main():
    """Main function to run the cafe management system"""
    print("\nInitializing Cafe Management System...")
    cafe_system = CafeManagementSystem()
    cafe_system.main_menu()

if __name__ == "__main__":
    main()