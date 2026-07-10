# read.py
def load_products():
    try:
        products = {}
        with open("Products.txt", "r") as file:
            pid = 0 # Manual product ID assignment
            for line_from_file in file:
                pid += 1 # Increment PID for each line considered a product
                # Manual stripping of newline/carriage return characters
                cleaned_line = ""
                for char_in_line in line_from_file:
                    if char_in_line != '\n' and char_in_line != '\r':
                        cleaned_line += char_in_line
                
                if not cleaned_line: # Skip empty lines after stripping
                    pid -=1 # Decrement pid as this line was not a product
                    continue

                products[pid] = cleaned_line.split(",")
        return products
    except FileNotFoundError:
        print("\nERROR: 'Products.txt' file not found!")
        return None
    except Exception as e:
        # General exception for other potential errors during file processing
        print("\nERROR: Could not process 'Products.txt'. Exception: " + str(e))
        return None
