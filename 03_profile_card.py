name = input("Full name: ").strip().title()
birth_year = int(input("Birth year: "))
 
age = 2026 - birth_year
is_long_name = len(name) > 10
 
print(f"NAME: {name.upper()}")
print(f"AGE : {age}")
print (f"Is the long name? { is_long_name }")
