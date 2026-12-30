#Custom Receipt Line: Prompt for an item name, quantity, and price, then print them on one line separated by " | " and ending with " [PAID]" instead of a standard newline separator.
name = input("Item Name: ").strip()
quantity = input("Quantity: ")
price = input("Price: ")
print(f'Item: {name} | Quantity: {quantity} | Price: {price} | "[PAID]"')