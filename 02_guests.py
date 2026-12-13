ram = input("Ram's guests: ").split(",")
sita = input("Sita's guests: ").split(",")
 
ram = set(ram)
sita = set(sita)
 
print("On both lists:", sorted(ram & sita))
print("All guests:", sorted(ram | sita))
print("Total:", len(ram | sita))
 
print (sorted(ram-sita))

print("Hari" in ram)

# 3. add() one guest, discard() one guest
ram.add ("gita")
print (ram)

ram.discard ("dev")
print(sorted(ram))

