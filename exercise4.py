# print("")
# print("")

# amount = float(input("Enter purchase amount Rs: "))

# if amount < 0:
#     print("Purchase amount cannot be negative.")
# else:
#     if amount < 1000:
#         rate = 0
#     elif amount < 5000:
#         rate = 5
#     elif amount < 10000:
#         rate = 10
#     else:
#         rate = 15

#     discount = amount * rate / 100
#     final = amount - discount

#     print(f"Discount amount ({rate}%): Rs. {discount}")
#     print(f"Final amount: Rs. {final}")

# print("")
# print("")





print("")
print("")

amount = float(input("Enter purchase amount Rs: "))
# the program ask the Purchase amount and stores it in a varible.

# After that the program ckecks the what Discount amount to add according to the Purchase amount useing,
# if-else condisions.
if amount < 0: # the Purchase amount cannot be negative.
    print("Purchase amount cannot be negative.")

else:
    if amount < 1000: # if the Purchase amount is Below Rs.1,000 .
        rate = 0 # discount 0%

    elif amount < 5000: # if the Purchase amount is Below Rs.4,999 .
        rate = 5 # discount 5%

    elif amount < 10000: # if the Purchase amount is Below Rs.10,000 .
        rate = 10 # discount 10%

    else:    # if the Purchase amount is grater than Rs.10,000 .
        rate = 15 # discount 15%

    discount = amount * rate / 100 # the program calculates the discount.
    final = amount - discount

    print(f"Discount amount ({rate}%): Rs. {discount}")# And prints the Final amount by reducing the discount
    print(f"Final amount: Rs. {final}")

print("")
print("")
