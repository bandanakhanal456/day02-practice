name = input("Name: ")
age = input("Age: ")
city = input("City: ")
 
card = (name, age, city)    
n, a, c = card              
 
print("====== ID CARD ======")
print(f"Name : {n}")
print(f"Age  : {a}")
print(f"City : {c}")
 
marks = (70, 85, 90)
# Your turn: max, min and sum of marks
print(max(marks))
print(min(marks))
print(sum(marks))
# Your turn: change the city (list trick)
tem = list(card)
tem[2] = input("enter your new city:")
card = tuple(tem)
print(card)



