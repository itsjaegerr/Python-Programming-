def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Invalid Input: Value cannot be negative. Try again.")
        except ValueError:
            print("Error: Please enter a valid number.")

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value >= 0:
                return value
            print("Invalid Input: Quantity cannot be negative. Try again.")
        except ValueError:
            print("Error: Please enter a valid whole number.")

print("--- Enter Product Details ---")
print("\n[Product 1]")
price1 = get_positive_float("Enter Price: ")
qty1 = get_positive_int("Enter Quantity: ")

print("\n[Product 2]")
price2 = get_positive_float("Enter Price: ")
qty2 = get_positive_int("Enter Quantity: ")

print("\n[Product 3]")
price3 = get_positive_float("Enter Price: ")
qty3 = get_positive_int("Enter Quantity: ")

subtotal = (price1 * qty1) + (price2 * qty2) + (price3 * qty3)

DISCOUNT_RATE = 0.10  
GST_RATE = 0.18       

discount_amount = subtotal * DISCOUNT_RATE
taxable_amount = subtotal - discount_amount
gst_amount = taxable_amount * GST_RATE
final_bill = taxable_amount + gst_amount

print("\n====================================")
print("             RETAIL INVOICE          ")
print("====================================")
print(f"Product 1 Subtotal  : INR {(price1 * qty1):.2f}")
print(f"Product 2 Subtotal  : INR {(price2 * qty2):.2f}")
print(f"Product 3 Subtotal  : INR {(price3 * qty3):.2f}")
print("------------------------------------")
print(f"Subtotal            : INR {subtotal:.2f}")
print(f"Discount (10% Off)  : -INR {discount_amount:.2f}")
print(f"Taxable Amount      : INR {taxable_amount:.2f}")
print(f"GST (18%)           : +INR {gst_amount:.2f}")
print("------------------------------------")
print(f"TOTAL PAYABLE       : INR {final_bill:.2f}")
print("====================================")