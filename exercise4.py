print("")
print("")

amount = float(input("Enter purchase amount Rs: "))

if amount < 0:
    print("Purchase amount cannot be negative.")
else:
    if amount < 1000:
        rate = 0
    elif amount < 5000:
        rate = 5
    elif amount < 10000:
        rate = 10
    else:
        rate = 15

    discount = amount * rate / 100
    final = amount - discount

    print(f"Discount amount ({rate}%): Rs. {discount}")
    print(f"Final amount: Rs. {final}")

print("")
print("")