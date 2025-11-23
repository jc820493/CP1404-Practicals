import car
from silver_service_taxi import SilverServiceTaxi
from taxi import Taxi

MENU = """q)uit, c)hoose taxi, d)rive"""



def main():
    selection = 0
    total_bill = 0
    taxis = [Taxi("Prius", 100), SilverServiceTaxi(name="Limo", fuel=100, fanciness=2), SilverServiceTaxi(name="Hummer", fuel=200, fanciness=4)]

    print("Lets drive!")
    print(MENU)
    while selection != 'q':
        selection = input(">>> ").lower()
        if selection == 'c':
            print("Taxis Available:")
            for taxi_index in range(0, len(taxis)):
                print(f"{taxi_index} - {taxis[taxi_index]}")  # display list of available taxis

            choice = int(input("Choose taxi: "))
            while choice not in range(0, len(taxis)):
                if choice not in range(0, len(taxis)):
                    print("Invalid taxi choice")
                choice = int(input("Choose taxi: "))  # get taxi choice via valid index

            current_taxi = taxis[choice]
            print(current_taxi)  # prints chosen taxi
            print(MENU)

        if selection == 'd':
            distance = int(input("Drive how far? "))
            current_taxi.start_fare()
            current_taxi.drive(distance)
            total_bill += current_taxi.get_fare()

            print(f"Your {current_taxi.name} trip cost you ${current_taxi.get_fare():.2f}")
            print(f"Bill to date: ${total_bill:.2f}")
            print(MENU)

    print(f"Total trip cost: ${total_bill:.2f}")
    print("Taxis are now:")
    for taxi_index in range(0, len(taxis)):
        print(f"{taxi_index} - {taxis[taxi_index]}")













main()

"""
Taxis available: 
0 - Prius, fuel=100, odometer=0, 0km on current fare, $1.23/km
1 - Limo, fuel=100, odometer=0, 0km on current fare, $2.46/km plus flagfall of $4.50
2 - Hummer, fuel=200, odometer=0, 0km on current fare, $4.92/km plus flagfall of $4.50
"""