name = input("Student name: ")
m = int(input("Maths: "))
s = int(input("Science: "))
e = int(input("English: "))
 
marks = {"maths": m, "science": s,
         "english": e}
report = {"name": name, "marks": marks}
 
print("===== REPORT CARD =====")
print("Name :", report["name"])
print("Marks:", report["marks"])
 

total = sum(marks.values())
average = round(total / len(marks), 1)
bestmark= max(marks.values())

print("total:",total)
print("average:",average)
print("best mark:",bestmark)
