users = {"ram": "ram123", "sita": "sita456"}
 
name = input("Username: ").strip().lower()
password = input("Password: ")
 
if name not in users:
    print("User not found")
elif users[name] == password:
    print(f"Welcome, {name.title()}!")
else:
    print("Wrong password")
 
# Your turn:
# 1. add yourself: users["hari"] = "hari789"
users["hari"]="hari789"
name = input("username: ").strip().lower()
password =input("password: ")
# 2. empty password? print "Password missing"
if password=="":
    print("password missing")

