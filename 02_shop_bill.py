prices = {"tea": 20, "coffee": 50,
          "samosa": 25}
prices["momo"] = 150            # new item
print("Menu:", prices)
 
item = input("What do you want? ")
qty = int(input("How many? "))
 
price = prices.get(item, 0)
print("Price of one: Rs.", price)
print("Total bill: Rs.", price * qty)

# 1. cheapest: 
print ("cheapest price:", min(prices.values()))
# 2. costliest: 
print ("costliest price:",max(prices.values()))
# 3. names A-Z: 
print ("name A-Z:",sorted(prices))