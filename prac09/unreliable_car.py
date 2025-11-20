from random import randint
from car import Car


class UnreliableCar(Car):
    def __init__(self, reliability, **kwargs):
        super().__init__(**kwargs)
        self.reliability = reliability
        self.current_distance = 0

    def drive(self, **kwargs):
        if randint(0, 100) < self.reliability:
            self.current_distance = Car.drive(self, **kwargs)
            return self.current_distance
        else:
            self.current_distance = 0
            return 0

    def __str__(self):
        """Return a string like a Car but with the reliability."""
        return f"{super().__str__()} drove {self.current_distance}km with a '{self.reliability}' reliability score."