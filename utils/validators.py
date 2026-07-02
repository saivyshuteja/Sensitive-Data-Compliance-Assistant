"""
validators.py

Validation functions
used after regex detection.
"""

import re


# ----------------------------------
# Credit Card Validation (Luhn)
# ----------------------------------

def is_valid_credit_card(number):

    number = re.sub(r"\D", "", number)

    if len(number) < 13 or len(number) > 19:
        return False

    total = 0

    reverse = number[::-1]

    for i, digit in enumerate(reverse):

        n = int(digit)

        if i % 2 == 1:

            n *= 2

            if n > 9:
                n -= 9

        total += n

    return total % 10 == 0


# ----------------------------------
# Bank Account Validation
# ----------------------------------

def is_bank_account(number):

    number = re.sub(r"\D", "", number)

    return 9 <= len(number) <= 18


# ----------------------------------
# Aadhaar Validation
# ----------------------------------

def is_aadhaar(number):

    digits = re.sub(r"\D", "", number)

    return len(digits) == 12