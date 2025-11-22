from musician import Musician


class Band():
    def __init__(self, band_name, **kwargs):
        """Construct a band with a name and an empty list of members"""
        self.band_name = band_name
        self.band_members = []
        self.musicians = []

    def __str__(self):
        self.musicians = [str(musician) for musician in self.band_members]
        return f"{self.band_name} ({", ".join(self.musicians)}"

    def add(self, musician):
        """Add a musician to the band."""
        self.band_members.append(musician)

    def play(self):
        """Return a string for each band_member showing the instrument they are playing (or that they need one)"""
        return "\n".join(musician.play() for musician in self.band_members)

"""
Nuno Bettencourt is playing: Washburn N4 (1990) : $2,499.95
Gary Cherone needs an instrument!
Pat Badger is playing: Mouradian CS-74 Bass (2009) : $1,500.00
Kevin Figueiredo needs an instrument!
"""




