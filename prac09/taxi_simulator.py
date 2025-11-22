import car
from silver_service_taxi import SilverServiceTaxi
from taxi import Taxi

MENU = """Let's drive! \nq)uit, c)hoose taxi, d)rive"""



def main():
    selection = 0
    taxis = [Taxi("Prius", 100), SilverServiceTaxi(name="Limo", fuel=100, fanciness=2), SilverServiceTaxi(name="Hummer", fuel=200, fanciness=4)]

    print(MENU)
    while selection != 'q':
        selection = input(">>> ")
        if selection == 'c':
            for taxi in range(0, len(taxis)):
                print(f"{taxi} - {taxis[taxi]}")

            "0 - Prius, fuel=100, odometer=0, 0km on current fare, $1.23/km"




main()

"""
Taxis available: 
0 - Prius, fuel=100, odometer=0, 0km on current fare, $1.23/km
1 - Limo, fuel=100, odometer=0, 0km on current fare, $2.46/km plus flagfall of $4.50
2 - Hummer, fuel=200, odometer=0, 0km on current fare, $4.92/km plus flagfall of $4.50
"""