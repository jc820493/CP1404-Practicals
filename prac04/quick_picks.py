"""Write a program that asks the user how many "quick picks" they wish to generate. The program then generates that
many lines of output. Each line consists of 6 random numbers between 1 and 45."""

import random

PICK_POOL_MAX = 45
PICK_POOL_MIN = 1

quick_pick = []

def main():

    number_of_quick_picks = int(input("How many quick picks do you want? "))

    for pick in range(number_of_quick_picks):
        # Generate and shuffle pick_pool
        pick_pool = generate_pick_pool(PICK_POOL_MIN, PICK_POOL_MAX)
        # Re-use to generate 6 random indices
        index_pool = generate_pick_pool(1, 6)
        # Use random indices to select a quick_pick from pick_pool
        for index in index_pool: quick_pick.append(pick_pool[index])
    print(quick_pick)
    print()

    index_counter = 0
    for quickpick in range(number_of_quick_picks):
        for pick in range(6):
            print(f"{quick_pick[index_counter]:>4}", end="")
            index_counter += 1
        print()




def generate_pick_pool(min, max):
    pick_pool = []
    for number in range(min, max + 1): pick_pool.append(number)
    random.shuffle(pick_pool)
    return pick_pool

main()