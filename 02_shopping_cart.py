cart = [
    ["Bread", 60, 2],
    ["Milk", 120, 1],
    ["Eggs", 15, 12],
]
 
name, price, qty = cart[0]
bread = price * qty
print(f"{name}: Rs. {bread}")    
 
name, price, qty = cart[1]
milk = price * qty
print(f"{name}: Rs. {milk}")     

name, price, qty =cart[2]
Eggs = price * qty
print(f"{name}: Rs. {Eggs}")
 
Grand_Total = bread + milk + Eggs
print(f"Grand total: Rs. {Grand_Total}")
