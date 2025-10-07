# 1 Write code that asks the user for their name, then opens a file called name.txt and writes that name to it.
#   Use open and close for this question.
from capitalist_conrad import out_file

name = str(input("Please enter your name: "))
out_file = open("name.txt", "w")
print(name, file=out_file)
out_file.close()

# 2 In the same file, but as if it were a separate program, write code that opens "name.txt" and reads the name
#   (as above) then prints (note the exact output).

in_file = open("name.txt", 'r')
name_data = in_file.readline()
print(str(name_data).replace("\\n", "").strip())
in_file.close()

# 3 Write code that opens numbers.txt, reads only the first two numbers, adds them together then prints the result,
#   which should be... 59. Use with instead of open and close for this question.

with open("numbers.txt") as in_file:
    a = int(in_file.readline())
    b = int(in_file.readline())
    print(a + b)

# 4 Now write a fourth block of code that prints the total for all lines in numbers.txt. This should work for a file
#   with any number of numbers.

total = 0
with open("numbers.txt") as in_file:
    for lines in in_file:
        total += int(lines.strip().replace("\\n", ""))
        #total += int(in_file.readline().strip().replace("\\n", "")) X the forloop is already reading lines out
    print(total)





