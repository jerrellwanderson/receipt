item1_name = "Notebook"
item1_price = "4.99"
item1_qty = "2"

item2_name = "Pen Pack"
item2_price = "7.50"
item2_qty = "1"

item3_name = "Backpack"
item3_price = "34.99"
item3_qty = "1"

tax_rate = "0.075"   # 7.5% sales tax
item1_price = float(item1_price) # convert string to float to show the price with 2 decimal places
item1_qty = int(item1_qty) # convert string to int to show the quantity as a whole number

item2_price = float(item2_price) # convert string to float to show the price with 2 decimal places
item2_qty = int(item2_qty)# convert string to int to show the quantity as a whole number

item3_price = float(item3_price)# convert string to float to show the price with 2 decimal places
item3_qty = int(item3_qty)# convert string to int to show the quantity as a whole number

tax_rate = float(tax_rate) # convert string to float to calculate the tax

subtotal = item1_price * item1_qty + item2_price * item2_qty + item3_price * item3_qty
tax = subtotal * tax_rate
total = subtotal + tax

print(f"="*40)
print(f"product: {item1_name}")
print(f"price: ${item1_price:.2f}")
print(f"quantity: {item1_qty}\n")
print(f"=" * 40)

print(f"product: {item2_name}")
print(f"price: ${item2_price:.2f}")
print(f"quantity: {item2_qty}\n")
print(f"=" * 40)

print(f"product: {item3_name}")
print(f"price: ${item3_price:.2f}")
print(f"quantity: {item3_qty}\n")
print(f"=" * 40)

print(f"subtotal: ${subtotal:.2f}")
print(f"tax: ${tax:.2f}\n")
print(f"=" * 40)
print(f"total: ${total:.2f}")