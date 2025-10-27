4100390716497161
from luhn import luhn_check

card_number = input("Enter a credit card number to validate: ")
if luhn_check(card_number):
    print("✅ The card number is VALID.")
else:
    print("❌ The card number is INVALID.")
