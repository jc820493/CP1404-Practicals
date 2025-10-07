"""
CP1404/CP5632 - Practical
Answer the following questions:
1. When will a ValueError occur?
When a non-integer type value is inputted. Generally either a str or float.
2. When will a ZeroDivisionError occur?
When '0' is inputted as the denominator.
3. Could you change the code to avoid the possibility of a ZeroDivisionError?
Could simply check for denominator == 0 before the division as implemented below, making sure that the user enters a
valid denominator before moving onto calculation.
"""

try:
    numerator = int(input("Enter the numerator: "))
    denominator = int(input("Enter the denominator: "))

    while denominator == 0:
        if denominator == 0:
           denominator = int(input("Cannot divide by zero! Please re-enter denominator: "))

    fraction = numerator / denominator
    print(fraction)
except ValueError:
    print("Numerator and denominator must be valid numbers!")
except ZeroDivisionError:
    print("Cannot divide by zero!")
print("Finished.")