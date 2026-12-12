item     = input("Item name: ")
price    = float(input("Price: "))
quantity = int(input("Quantity: "))
 
Subtotal = price * quantity
Vat = Subtotal * 0.13
Total = Subtotal + Vat


 
print("----- BILL -----")
print(f"{quantity} x {item}")
print(f"Subtotal: Rs. {round(Subtotal, 2)}")
print(f"Vat(13%): Rs.{round(Vat, 2)}")
print(f"Total: Rs.{round(Total, 2)}")
