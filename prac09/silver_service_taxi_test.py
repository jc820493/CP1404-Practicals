from silver_service_taxi import SilverServiceTaxi


my_fancy_taxi = SilverServiceTaxi(name="Suburu", fuel=100, fanciness=2)
my_fancy_taxi.drive(18)
print(my_fancy_taxi)
print(my_fancy_taxi.get_fare())