import random

print(random.randint(5, 20))  # line 1
# 8
# 16
# 13
# What was the smallest number you could have seen, what was the largest?
# help(random.randint()) tells us that the bounds are inclusive, therefore the smallest possible return is 5 and largest 10

print(random.randrange(3, 10, 2))  # line 2
# 5
# 3
# 3
# What was the smallest number you could have seen, what was the largest?
# help(random.randrange) tells us again that the bounds are inclusive as it is choosing an item from range() (which goes to
# bounds). Therefore the smallest possible return is 3 and largest 9 (because step: 2 => 3, 5, 7, 9, x10x)
# Could line 2 have produced a 4?
# No because the step size only allows odd numbers [3, 9]


print(random.uniform(2.5, 5.5))  # line 3
# 4.157946533513979
# 5.152787021933962
# 3.1751680181101145
# What was the smallest number you could have seen, what was the largest?
# help(random.uniform) tells us that the lower bound is inclusive but the upper is intended not to be, but still technically
# can be due to floating point rounding errors. So the smallest and largest intended returns is 2.5 and <5.5 though in very
# rare cases could be 5.5