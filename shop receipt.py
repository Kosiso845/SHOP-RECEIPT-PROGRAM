# SHOP RECEIPT PROGRAM
# NAME:NWAONYEOMA KOSISOCHUKWU JENNIFER
# DATE: 27/10/2026
# THIS PROGRAM CALCULATES A CUSTOMER BILL
# AND PRINTS  

print ("WELCOME TO MY SHOP")
shop =input("Enter shop name:")
customer= input("Enter customer name:")
subtotal= 0
print ("ENTER ITEMS BOUGHT")
print("Type 'done' to finish")
while True:
    item = input("enter item name:")
    if item.lower() == "done":
        break    
    price = float(input("enter price:"))
    quantity = int(input("enter quantity:"))
    cost = price * quantity
    subtotal = subtotal + cost
    print(item, "cost N",cost) 

discount_percent = float(input("enter discount(%):"))
discount = subtotal * discount_percent/ 100

amount = subtotal - discount
vat = amount*0.075

total = amount + vat


print("total money to pay : N", round(total,2))
paid = float(input("enter amount paid:"))

balance = paid - total

print("===========================")
print("             SHOP RECEIPT")
print("===========================")
print("shop:", shop)
print("customer:",customer)
print("-----------------------")
print("subtotal: N",round(subtotal,2))
print("discount: N", round(discount, 2))
print("Amount paid: N",round(paid,2))
print("balance: N",round(balance,2))
print("VAT (7.5%): N", round(vat, 2))
print("Total: N", round(total, 2))
print("===========================")
print("THANK YOU FOR SHOPPING")
