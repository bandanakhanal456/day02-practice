num1 = float(input("First number: "))
num2 = float(input("Second number: "))
 
print("1 Add  2 Subtract  3 Multiply  4 Divide")
choice = input("Choose: ")
 
match choice:
    case "1":
        print(round(num1 + num2, 2))
    case "2":
        print(round (num1-num2, 2))  
    case "3":
        print(round(num1*num2, 2))
    case "4":
        print(round(num1/num2, 2)) 
    case _:
        print("Invalid choice")
