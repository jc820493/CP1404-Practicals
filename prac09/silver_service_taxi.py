from taxi import Taxi


class SilverServiceTaxi(Taxi):
    flagfall = 4.50
    def __init__(self, fanciness: float, **kwargs):
       super().__init__(**kwargs)
       self.fanciness = fanciness
       self.price_per_km = Taxi.price_per_km * fanciness

    def get_fare(self):
        return Taxi.get_fare(self) + self.flagfall

    def __str__(self):
        return f"{self.name}, fuel={self.fuel}, odo={self._odometer}, {self.current_fare_distance} on current fare, ${self.price_per_km}/km plus flagfall of ${self.flagfall:.2f}"