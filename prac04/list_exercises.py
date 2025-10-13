"""Write a program that prompts the user for 5 numbers and then stores each of these in a list called numbers.
The program should then output information about these numbers.
You can use the functions min, max, sum and len, and you can use the append method to add a number to a list."""
"""Ask the user for their username. If the username is in the above list of authorised users, print "Access 
granted", otherwise print "Access denied"."""

NUMBER_OF_NUMBERS = 5
usernames = ['jimbo', 'giltson98', 'derekf', 'WhatSup', 'NicolEye', 'swei45', 'BaseInterpreterInterface', 'BaseStdIn',
             'Command', 'ExecState', 'InteractiveConsole', 'InterpreterInterface', 'StartServer', 'bob']

def main():
    numbers = prompt_numbers(NUMBER_OF_NUMBERS)
    print(f"Your numbers are {numbers}\n")

    first_number, last_number = first_n_last(numbers)
    print(f"The first number is {first_number}")
    print(f"The last number is {last_number}")

    print(f"The smallest number is {min(numbers)}")
    print(f"The largest number is {max(numbers)}")

    print(f"The average of the numbers is {sum(numbers)/len(numbers)}\n")

    username = input("Please enter your username: ")
    if username in usernames:
        print("Access Granted")
    else:
        print("Access Denied")


def prompt_numbers(number_of_numbers):
    user_numbers = []

    for number in range(number_of_numbers):
        if number == 0:
            user_numbers.append(int(input(f"Please enter your {number+1}st number: ")))
        elif number == 1:
            user_numbers.append(int(input(f"Please enter your {number+1}nd number: ")))
        elif number == 2:
            user_numbers.append(int(input(f"Please enter your {number+1}rd number: ")))
        else:
            user_numbers.append(int(input(f"Please enter your {number+1}th number: ")))

    return user_numbers

def first_n_last(record):

    end_elements = [element for element in record if element not in record[1:-1]]
    first_element = end_elements[0]
    last_element = end_elements[1]

    return first_element, last_element

main()