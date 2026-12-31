# print("")
# print("")
# print("----------------------------------------------- DINURA BANK (DB) -----------------------------------------------")

# CORRECT_PIN = "1234"
# MAX_ATTEMPTS = 3
# unlocked = False

# for attempt in range(1, MAX_ATTEMPTS + 1):
#     pin = input("Enter your 4 digit PIN: ").strip()
#     if pin == CORRECT_PIN:
#         unlocked = True
#         break
#     remaining = MAX_ATTEMPTS - attempt
#     if remaining > 0:
#         print(f"Error: Incorrect PIN. {remaining} attempt(s) remaining.")
#     else:
#         print("Error: Incorrect PIN. Card LOCKED due to too many failed attempts.")

# print("")

# if unlocked:
#     Balance = 25000
#     print(f"Welcome! Your balance is Rs. {Balance}")
#     print("")

#     while Balance > 0:
#         try:
#             amount = int(input("Enter withdrawal amount Rs. (or 0 to exit): "))
#         except ValueError:
#             print("Please enter a valid whole number.")
#             continue

#         if amount == 0:
#             print("Thank you for banking with Dinura Bank.")
#             break
#         elif amount < 0:
#             print("The amount must be greater than 0.")
#         elif amount > 25000:
#             print("Maximum withdrawal amount is Rs. 25000.")
#         elif amount % 100 != 0:
#             print("The amount must be a multiple of Rs. 100.")
#         elif amount > Balance:
#             print("Insufficient balance.")
#         else:
#             Balance -= amount
#             print("Withdrawal approved!")
#             print("Please collect your cash.")
#             print(f"Remaining balance: Rs. {Balance}")

# print()
# print("----------------------------------------------------------------------------------------------------------------")
# print()



# print("")
# print("")
# print("---------------------------------------- DINURA BANK (DB) ----------------------------------------")
 
# PIN = input("Enter your PIN: ")


# if PIN == "1234":
#     print("Welcome! Your balance is Rs. 25000")
    
# else:
#     print("Error : Incorrect PIN")
    
# print("")

# Balance = 25000

# while Balance > 0:
#     amount = int(input("Enter withdrawl amount Rs. "))

#     if amount <=0:
#         print("The amount must be greater than 0.")

#     elif amount >25000:
#         print("maximum withdrawal amount is Rs. 25000.")

#     elif amount % 100 !=0:
#         print("The amount must be mutiple of Rs. 25000.")

#     elif amount > Balance:
#         print("Insufficent balance")

#     else:
#         Balance = Balance - amount

#         print("Withdrawal aproved!")
#         print("Please collect your cash")
#         print(f"Remaining balance:Rs. {Balance}")

# print()
# print("--------------------------------------------------------------------------------------------------")
# print()



# print("")
# print("")
# print("---------------------------------------- DINURA BANK (DB) ----------------------------------------")
 
# PIN = input("Enter your PIN: ")


# if PIN == "1234":
#     print("Welcome! Your balance is Rs. 25000")
    
# else:
#     print("Error : Incorrect PIN")
#     print()
#     exit()

# print("")

# Balance = 25000

# while Balance > 0:
#     amount = int(input("Enter withdrawl amount Rs. "))

#     if amount <=0:
#         print("The amount must be greater than 0.")

#     elif amount >25000:
#         print("maximum withdrawal amount is Rs. 25000.")

#     elif amount % 100 !=0:
#         print("The amount must be mutiple of Rs. 25000.")

#     elif amount > Balance:
#         print("Insufficent balance")

#     else:
#         Balance = Balance - amount

#         print("Withdrawal aproved!")
#         print("Please collect your cash")
#         print(f"Remaining balance:Rs. {Balance}")

# print()
# print("--------------------------------------------------------------------------------------------------")
# print()



# print("")
# print("")
# print("----------------------------------------------- DINURA BANK (DB) -----------------------------------------------")

# CORRECT_PIN = "1234"
# MAX_ATTEMPTS = 3
# unlocked = False

# for attempt in range(1, MAX_ATTEMPTS + 1):
#     pin = input("Enter your 4 digit PIN: ").strip()
#     if pin == CORRECT_PIN:
#         unlocked = True
#         break
#     remaining = MAX_ATTEMPTS - attempt
#     if remaining > 0:
#         print(f"Error: Incorrect PIN. {remaining} attempt(s) remaining.")
#     else:
#         print("Error: Incorrect PIN. Card LOCKED due to too many failed attempts.")

# print("")

# if unlocked:
#     Balance = 25000
#     print(f"Welcome! Your balance is Rs. {Balance}")
#     print("")

#     while Balance > 0:
#         try:
#             amount = int(input("Enter withdrawal amount Rs. (or 0 to exit): "))
#         except ValueError:
#             print("Please enter a valid whole number.")
#             continue

#         if amount == 0:
#             print("Thank you for banking with Dinura Bank.")
#             break
#         elif amount < 0:
#             print("The amount must be greater than 0.")
#         elif amount > 25000:
#             print("Maximum withdrawal amount is Rs. 25000.")
#         elif amount % 100 != 0:
#             print("The amount must be a multiple of Rs. 100.")
#         elif amount > Balance:
#             print("Insufficient balance.")
#         else:
#             Balance -= amount
#             print("Withdrawal approved!")
#             print("Please collect your cash.")
#             print(f"Remaining balance: Rs. {Balance}")

# print()
# print("----------------------------------------------------------------------------------------------------------------")
# print()



# print("")
# print("")
# print("---------------------------------------- DINURA BANK (DB) ----------------------------------------")
 
# PIN = input("Enter your PIN: ")


# if PIN == "1234":
#     print("Welcome! Your balance is Rs. 25000")
    
# else:
#     print("Error : Incorrect PIN")
    
# print("")

# Balance = 25000

# while Balance > 0:
#     amount = int(input("Enter withdrawl amount Rs. "))

#     if amount <=0:
#         print("The amount must be greater than 0.")

#     elif amount >25000:
#         print("maximum withdrawal amount is Rs. 25000.")

#     elif amount % 100 !=0:
#         print("The amount must be mutiple of Rs. 25000.")

#     elif amount > Balance:
#         print("Insufficent balance")

#     else:
#         Balance = Balance - amount

#         print("Withdrawal aproved!")
#         print("Please collect your cash")
#         print(f"Remaining balance:Rs. {Balance}")

# print()
# print("--------------------------------------------------------------------------------------------------")
# print()




# print("")
# print("")
# print("---------------------------------------- DINURA BANK (DB) ----------------------------------------")
 
# PIN = input("Enter your PIN: ") # lets the user enter PIN and saves it in the variable.


# if PIN == "1234": # Checks if the entered PIN is corrrect.
#     print("Welcome! Your balance is Rs. 25000")
    
# else:
#     print("Error : Incorrect PIN") 
#     print()
#     exit() # If PIN is incorrct the program stops.

# print("")

# Balance = 25000 # variable stores account balance.

# while Balance > 0:
#     amount = int(input("Enter withdrawl amount Rs. ")) 
#  # lets the user enter withdrawl amount and saves it in the variable.

#     if amount <=0:
#         print("The amount must be greater than 0.") # The withdrawl amount must be greater than 0.

#     elif amount >25000:
#         print("maximum withdrawal amount is Rs. 25000.") # The maximum withdrawl amount is Rs. 25000.

#     elif amount % 100 !=0:
#         print("The amount must be mutiple of Rs. 100.") # The withdrawl amount must be mutiple of Rs. 100.

#     elif amount > Balance:
#         print("Insufficent balance") # The amount can not be grater than the Balance.

#     else:
#         Balance = Balance - amount # the balance is subtracted by the withdrawl amount.
                                
#         print("Withdrawal aproved!")
#         print("Please collect your cash")
#         print(f"Remaining balance:Rs. {Balance}") # And the remaining balance is print.

# print()
# print("--------------------------------------------------------------------------------------------------")
# print()





print("")
print("")
print("---------------------------------------- DINURA BANK (DB) ----------------------------------------")

PIN = input("Enter your PIN: ") # lets the user enter PIN and saves it in the variable.


if PIN == "1234": # Checks if the entered PIN is corrrect.
    print("Welcome! Your balance is Rs. 25000")
    
else:
    print("Error : Incorrect PIN") 
    print()
    exit() # If PIN is incorrct the program stops.

print("")

Balance = 25000 # variable stores account balance.

while Balance > 0:
    amount = int(input("Enter withdrawl amount Rs. ")) 
 # lets the user enter withdrawl amount and saves it in the variable.

    if amount <=0:
        print("The amount must be greater than 0.") # The withdrawl amount must be greater than 0.

    elif amount >25000:
        print("maximum withdrawal amount is Rs. 25000.") # The maximum withdrawl amount is Rs. 25000.

    elif amount % 100 !=0:
        print("The amount must be mutiple of Rs. 100.") # The withdrawl amount must be mutiple of Rs. 100.

    elif amount > Balance:
        print("Insufficent balance") # The amount can not be grater than the Balance.

    else:
        Balance = Balance - amount # the balance is subtracted by the withdrawl amount.
                                
        print("Withdrawal aproved!")
        print("Please collect your cash")
        print(f"Remaining balance:Rs. {Balance}") # And the remaining balance is print.

        print()
        print("--------------------------------------------------------------------------------------------------")
        print()
        exit()
