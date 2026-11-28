import os
os.system("cls" if os.name == "nt" else "clear")

for x in range(1,11) :
    print(f"A tabuada do {x} é igual a: ")
    for y in range (1,11):
        tab = x*y
        print(f"{tab}")
        print()