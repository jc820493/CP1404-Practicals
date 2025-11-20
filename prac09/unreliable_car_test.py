from unreliable_car import UnreliableCar

# Declare an instance of an unreliable car and set up a 'car starts' successfully variable
my_unreliable_car = UnreliableCar(name="Prius 1", fuel=1000000000, reliability=50)  # assuming the person fuels up when they can
car_starts = 0
# Try start the car 50 times, with a 50% reliability score
for i in range(1, 50):
    car_starts += my_unreliable_car.drive(distance=40) / 40  # counts number of non-zero travels AKA car successfully starts
    print(my_unreliable_car.current_distance)

# See that the car only succeeds in starting ~half of the time as expected with a 50 reliability rate
print(f"The unreliable car ran {car_starts / 50 * 100}% of the time over 50 attempts")
print(my_unreliable_car)

