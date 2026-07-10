# main.py
from read import load_products
from write import save_products # save_invoice_to_file is called from operations
from operations import display_header, display_products, generate_receipt, generate_transaction_invoice

def main():
    products = load_products()
    if not products:
        print("Exiting system due to error loading products.")
        return

    while True:
        display_header()
        print("1. Sell Products")
        print("2. Restock or Add New Product")
        print("3. Display All Products")
        print("4. Exit System")
        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":
            customer_name = input("\nCustomer Name: ")
            customer_phone = input("Customer Phone: ")
            customer = {
                "name": customer_name,
                "phone": customer_phone
            }
            cart = []
            subtotal = 0
            while True:
                display_products(products)
                try:
                    pid_input = input("Enter Product ID (0 to finish): ")
                    if not pid_input: # Handle empty input
                        print("Invalid input. Please enter a Product ID.")
                        continue
                    pid = int(pid_input)
                    
                    if pid == 0:
                        break
                    
                    # Check if pid is a valid key and is integer
                    if not isinstance(pid, int) or pid not in products:
                        print("Invalid Product ID!")
                        continue

                    available_str = products[pid][2] # Quantity is at index 2
                    available = int(available_str)
                    
                    if available <= 0:
                        print("Out of stock!")
                        continue

                    qty_input = input("Enter quantity (max " + str(available) + "): ")
                    if not qty_input:
                        print("Invalid input. Please enter quantity.")
                        continue
                    qty = int(qty_input)
                    
                    if qty <= 0 or qty > available:
                        print("Invalid quantity!")
                        continue

                    free = qty // 3 # Integer division for "buy 3 get 1 free" type logic
                    total_deduct = qty + free
                    
                    if total_deduct > available:
                        # String concatenation for the message
                        print("Not enough stock! Required: " + str(total_deduct) + ", Available: " + str(available))
                        continue

                    products[pid][2] = str(available - total_deduct)
                    price_str = products[pid][3] # Price is at index 3
                    price = float(price_str)
                    
                    cart.append({
                        "name": products[pid][0], # Name at index 0
                        "qty": qty,
                        "free": free,
                        "price": price,
                        "total": price * qty # Cost for paid items
                    })
                    subtotal += price * qty
                    # String concatenation for the message
                    print("Added " + str(qty) + " " + products[pid][0] + " (+" + str(free) + " free)")

                except ValueError:
                    print("Invalid input! Please enter numbers only for ID and quantity.")
                except IndexError:
                    print("Error: Product data is improperly formatted for the selected ID.")


            if cart: # If cart is not empty
                generate_receipt(customer, cart, subtotal)
                save_products(products) # Save updated stock

        elif choice == "2":
            display_products(products)
            try:
                pid_input_restock = input("Enter Product ID to restock or new ID to add: ")
                if not pid_input_restock:
                     print("Invalid input. Please enter a Product ID.")
                     continue
                pid_restock = int(pid_input_restock)

                if pid_restock in products: # Restock existing product
                    qty_add_input = input("Enter quantity to add: ")
                    if not qty_add_input:
                        print("Invalid input. Please enter quantity to add.")
                        continue
                    qty_add = int(qty_add_input)
                    
                    if qty_add <= 0:
                        print("Quantity must be positive!")
                        continue
                    
                    current_stock = int(products[pid_restock][2])
                    products[pid_restock][2] = str(current_stock + qty_add)
                    print("Restocked " + products[pid_restock][0] + " by " + str(qty_add))
                    save_products(products)
                    # Generate transaction invoice for restock
                    generate_transaction_invoice(pid_restock, products[pid_restock][0], products[pid_restock][1],
                                                 qty_add, products[pid_restock][3], "RESTOCK")
                else: # Add new product
                    print("\nAdding new product (ID: " + str(pid_restock) + ")")
                    name = input("Product Name: ")
                    brand = input("Brand: ")
                    
                    while True: # Loop for quantity input validation
                        quantity_str = input("Quantity: ")
                        try:
                            quantity_val = int(quantity_str)
                            if quantity_val > 0: break
                            else: print("Quantity must be a positive number.")
                        except ValueError:
                            print("Invalid quantity. Please enter a number.")
                    
                    while True: # Loop for price input validation
                        price_str = input("Price: ")
                        try:
                            price_val = float(price_str)
                            if price_val > 0: break
                            else: print("Price must be a positive number.")
                        except ValueError:
                            print("Invalid price. Please enter a number.")

                    country = input("Country: ")
                    products[pid_restock] = [name, brand, str(quantity_val), str(price_val), country]
                    print("New product added: " + name)
                    save_products(products)
                    # Generate transaction invoice for new product
                    generate_transaction_invoice(pid_restock, name, brand, quantity_val, str(price_val), "NEW_PRODUCT_ADD")
            
            except ValueError:
                print("Invalid input! Please enter numbers only for ID and quantity.")

        elif choice == "3":
            display_products(products)

        elif choice == "4":
            save_products(products) # Save any pending changes before shutdown
            print("System shutdown. All data saved.")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()
