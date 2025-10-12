numbers = [3, 1, 4, 1, 5, 9, 2]

# What values do the following expressions have? Without running the code, record your answers to these questions
# in your Python file as a comment.
# numbers[0]
# 3
# numbers[-1]
# 2
# numbers[3]
# 1
# numbers[:-1]
# [3, 1, 4, 1, 5, 9]
# numbers[3:4]
# [1]
# 5 in numbers
# True
# 7 in numbers
# False
# "3" in numbers
# TypeError XIncorrect: False
# numbers + [6, 5, 3]
# [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]

# 1) Change the first element of numbers to "ten" (the string, not the number 10)
numbers[0] = "ten"

# 2) Change the last element of numbers to 1
numbers[-1] = 1

# 3) Print all the elements from numbers except the first two (slice)
print(numbers[2:])

# 4) Print whether 9 is an element of numbers
number_in_question = 9
if number_in_question in numbers:
    print(f"{number_in_question} is a part of numbers")
else:
    print(f"{number_in_question} is not part of numbers")