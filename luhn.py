
def luhn_check(card_number):
    digits = [int(d) for d in str(card_number)][::-1]
    total = 0
    for i, digit in enumerate(digits):
        if i % 2 == 1:
            doubled = digit * 2
            total += doubled - 9 if doubled > 9 else doubled
        else:
            total += digit
    return total % 10 == 0

# Example usage
print(luhn_check("4532015112830366"))  # True for valid card number
# Example usage
print(luhn_check("1234567812345670"))  # False for invalid card number