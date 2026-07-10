# write.py
from datetime import datetime # Added import

# --- Copied from datetime_helpers.py ---
def _pad_digit_to_string(digit):
    """Pads a single digit with a leading zero if less than 10."""
    if digit < 10:
        return "0" + str(digit)
    return str(digit)

def get_datetime_for_filename():
    """Generates a datetime string suitable for filenames: YYYY_MM_DD_HH_MM_SS"""
    now = datetime.now()
    year_str = str(now.year)
    month_str = _pad_digit_to_string(now.month)
    day_str = _pad_digit_to_string(now.day)
    hour_str = _pad_digit_to_string(now.hour)
    minute_str = _pad_digit_to_string(now.minute)
    second_str = _pad_digit_to_string(now.second)
    
    return year_str + "_" + month_str + "_" + day_str + "_" + \
           hour_str + "_" + minute_str + "_" + second_str

def get_datetime_for_display(): # This function is also moved here
    """Generates a datetime string suitable for display: YYYY-MM-DD HH:MM:SS"""
    now = datetime.now()
    year_str = str(now.year)
    month_str = _pad_digit_to_string(now.month)
    day_str = _pad_digit_to_string(now.day)
    hour_str = _pad_digit_to_string(now.hour)
    minute_str = _pad_digit_to_string(now.minute)
    second_str = _pad_digit_to_string(now.second)

    date_part = year_str + "-" + month_str + "-" + day_str
    time_part = hour_str + ":" + minute_str + ":" + second_str
    return date_part + " " + time_part
# --- End of copied functions ---

def save_products(products):
    try:
        with open("Products.txt", "w") as file:
            sorted_pids = sorted(products.keys())
            for pid_key in sorted_pids:
                product_data_str = []
                for item in products[pid_key]:
                    product_data_str.append(str(item))
                file.write(",".join(product_data_str) + "\n")
    except IOError:
        print("\nERROR: Could not save products to 'Products.txt'.")


def save_invoice_to_file(invoice_content, filename_prefix):
    """Saves the invoice content to a uniquely named file."""
    timestamp_str = get_datetime_for_filename() # Now calls local function
    filename = filename_prefix + "_" + timestamp_str + ".txt"
    try:
        with open(filename, "w") as file:
            file.write(invoice_content)
        print("\nInvoice saved as " + filename)
    except IOError:
        print("\nERROR: Could not save invoice to file: " + filename)
