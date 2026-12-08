#THIS IS A SHOP RECEIT PROGRAM THAT COLLECTS INFORMATION AND PRINT OUT THE RECEIPT

from datetime import datetime

VAT_RATE = 0.075

print("====== SHOP RECEIPT MAKER ======")

shop_name = input("Enter shop name: ").strip()
customer_name = input("Enter customer name: ").strip()

total = 0

item_names = []
prices = []
quantities = []
item_totals = []

print("\nEnter purchase items.")
print("Type 'done' when you are finished.")

while True:

    item_name = input("Enter item name: ").strip()

    if item_name.lower() == "done":
        break

    price = float(input("Item price: "))
    quantity = int(input("Enter quantity: "))

    item_total = price * quantity

    total = total + item_total

    item_names.append(item_name)
    prices.append(price)
    quantities.append(quantity)
    item_totals.append(item_total)

    print("Item added successfully!")

print("\nTotal amount:", total)

discount = float(input("Enter discount percentage: "))

discount_amount = total * discount / 100

amount_after_discount = total - discount_amount

vat = amount_after_discount * VAT_RATE

final_total = amount_after_discount + vat

print("Discount:", discount_amount)
print("VAT:", vat)
print("Final total:", final_total)

amount_paid = float(input("Enter amount paid: "))

if amount_paid >= final_total:

    balance = amount_paid - final_total
    print("Your change is:", balance)

else:

    balance = final_total - amount_paid
    print("Outstanding balance:", balance)

date_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")

print("\n")
print("========================================")
print("             SALES RECEIPT")
print("========================================")

print("Date:", date_time)
print("Shop:", shop_name)
print("Customer:", customer_name)

print("----------------------------------------")
print("PURCHASED ITEMS")
print("----------------------------------------")

for i in range(len(item_names)):

    print("Item:", item_names[i])
    print("Price: N", prices[i])
    print("Quantity:", quantities[i])
    print("Total: N", item_totals[i])
    print("----------------------------------------")

print("Subtotal: N", total)
print("Discount: N", discount_amount)
print("VAT (7.5%): N", vat)
print("FINAL TOTAL: N", final_total)
print("Amount Paid: N", amount_paid)

if amount_paid >= final_total:
    print("Change: N", balance)

else:
    print("Outstanding Balance: N", balance)

print("========================================")
print("       THANK YOU FOR SHOPPING!")
print("========================================")