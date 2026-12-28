print("")
print("")

Marks = ()

Marks = float(input("Enter marks (Example - XXX.XX): "))

if Marks > 100:
    print("Invalid marks")

elif Marks < 0:
    print("Invalid marks")

elif Marks >= 75:
    print("A")

elif Marks >= 65:
    print("B")

elif Marks >= 50:
    print("c")

elif Marks >= 35:
    print("s")

else:
    print("W")

print()
print()