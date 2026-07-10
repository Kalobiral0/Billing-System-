# operations.py
# Import get_datetime_for_display from write.py
from write import save_invoice_to_file, get_datetime_for_display

def display_header():
    print("\n" + "=" * 90)
    print("\t\t\t\t\t" + "WORLD BEAUTY WHOLESALE SYSTEM")
    print("=" * 90)
    print("\t\t\t\t" + "Pulchowk, Lalitpur | Phone: 9812345678")
    print("=" * 90 + "\n")

def display_products(products):
    print("\n" + "-" * 90)
    header = "ID   PRODUCT NAME        BRAND             QTY      PRICE (Rs)     COUNTRY"
    print(header)
    print("-" * 90)
    
    if not products:
        print("No products to display.")
        print("-" * 90 + "\n")
        return

    id_col_len = 5
    name_col_len = 20
    brand_col_len = 18
    qty_col_len = 9
    price_col_len = 15

    sorted_pids = sorted(products.keys())

    for pid in sorted_pids:
        item = products[pid]
        try:
            if len(item) < 5:
                print("Warning: Product ID " + str(pid) + " has incomplete data.")
                continue

            stock = int(item[2])
            warning = ""
            if stock < 5:
                warning = " [LOW]"
            
            pid_str = str(pid)
            name_str = str(item[0])
            brand_str = str(item[1])
            stock_str = str(stock)
            price_str = str(item[3])
            country_str = str(item[4])

            line = pid_str
            if (id_col_len - len(pid_str)) > 0 : line += " " * (id_col_len - len(pid_str))
            else: line += " "

            line += name_str
            if (name_col_len - len(name_str)) > 0 : line += " " * (name_col_len - len(name_str))
            else: line += "  "

            line += brand_str
            if (brand_col_len - len(brand_str)) > 0 : line += " " * (brand_col_len - len(brand_str))
            else: line += "  "

            line += stock_str
            if (qty_col_len - len(stock_str)) > 0 : line += " " * (qty_col_len - len(stock_str))
            else: line += "  "
            
            line += price_str
            if (price_col_len - len(price_str)) > 0 : line += " " * (price_col_len - len(price_str))
            else: line += "  "
            
            line += country_str + warning
            print(line)

        except IndexError:
            print("Error displaying product ID " + str(pid) + ": Data format incorrect.")
        except ValueError:
            print("Error displaying product ID " + str(pid) + ": Invalid quantity format.")
            
    print("-" * 90 + "\n")


def generate_receipt(customer, cart, subtotal_val):
    current_datetime_str = get_datetime_for_display() # Imported from write.py
    
    lines = []
    lines.append("=" * 60)
    lines.append("              WB WHOLESALE OFFICIAL RECEIPT              ")
    lines.append("=" * 60)
    lines.append("Date: " + current_datetime_str)
    lines.append("Customer: " + customer['name'] + "\tPhone: " + customer['phone'])
    lines.append("-" * 60)
    item_name_w = 20
    qty_w = 10
    free_w = 10
    price_w = 10
    lines.append("Item" + " " * (item_name_w-4) + "Qty" + " " * (qty_w-3) + "Free" + " " * (free_w-4) + "Price" + " " * (price_w-5) + "Total")
    lines.append("-" * 60)
    
    for item in cart:
        name_s = str(item['name'])
        qty_s = str(item['qty'])
        free_s = str(item['free'])
        price_s = str(round(item['price'], 2))
        total_s = str(round(item['total'], 2))

        line = name_s
        if (item_name_w - len(name_s)) > 0: line += " " * (item_name_w - len(name_s))
        else: line += " "

        line += qty_s
        if (qty_w - len(qty_s)) > 0: line += " " * (qty_w - len(qty_s))
        else: line += " "

        line += free_s
        if (free_w - len(free_s)) > 0: line += " " * (free_w - len(free_s))
        else: line += " "

        line += price_s
        if (price_w - len(price_s)) > 0: line += " " * (price_w - len(price_s))
        else: line += " "
        
        line += total_s
        lines.append(line)

    discount = subtotal_val * 0.10
    taxable = subtotal_val - discount
    vat = taxable * 0.13
    shipping = 0
    if subtotal_val < 1000:
        shipping = 50
    grand_total = taxable + vat + shipping

    lines.append("-" * 60)
    lines.append("SUBTOTAL: Rs." + str(round(subtotal_val, 2)))
    lines.append("DISCOUNT (10%): Rs." + str(round(discount, 2)))
    lines.append("TAXABLE AMOUNT: Rs." + str(round(taxable, 2)))
    lines.append("VAT (13%): Rs." + str(round(vat, 2)))
    lines.append("SHIPPING: Rs." + str(shipping))
    lines.append("GRAND TOTAL: Rs." + str(round(grand_total, 2)))
    lines.append("=" * 60)
    lines.append("\t\tThank you for shopping with WB Wholesale!")
    lines.append("=" * 60)
    
    receipt_str = "\n".join(lines)
    print("\n" + receipt_str + "\n")
    save_invoice_to_file(receipt_str, "SALES")

def generate_transaction_invoice(product_id, product_name, brand, quantity_changed, unit_price_str, transaction_type):
    current_datetime_str = get_datetime_for_display() # Imported from write.py
    
    lines = []
    lines.append("=" * 60)
    lines.append("              WB WHOLESALE TRANSACTION INVOICE           ")
    lines.append("=" * 60)
    lines.append("Date: " + current_datetime_str)
    lines.append("Transaction Type: " + transaction_type)
    lines.append("-" * 60)
    lines.append("Product ID: " + str(product_id))
    lines.append("Product Name: " + str(product_name))
    lines.append("Brand: " + str(brand))
    lines.append("Quantity Changed: " + str(quantity_changed))
    
    try:
        unit_price = float(unit_price_str)
    except ValueError:
        print("Error: Invalid unit price for transaction invoice.")
        lines.append("Unit Price: Invalid")
        unit_price = 0.0

    lines.append("Unit Price (Cost): Rs." + str(round(unit_price, 2)))
    lines.append("-" * 60)

    total_cost_val = quantity_changed * unit_price

    # Removed Discount, Taxable Amount, VAT, and Grand Total (which included these)
    # Now only showing the total cost based on quantity and unit price.
    lines.append("TOTAL COST: Rs." + str(round(total_cost_val, 2)))
    lines.append("=" * 60)
    lines.append("Transaction Recorded.")
    lines.append("=" * 60)

    invoice_str = "\n".join(lines)
    print("\n" + invoice_str + "\n")
    save_invoice_to_file(invoice_str, "TRANSACTION")
    lines.append("\ YOUR FINAL OREDER IS SUCCESSFULLY PLACED. THANK YOU FOR SHOPPING WITH US. /")
    lines.append("\t\tThank you for shopping with WB Wholesale!")
    lines.append("=" * 60)      
    