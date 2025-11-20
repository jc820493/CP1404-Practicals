"""
Program for looking up and printing the hex code for a user given colour name.
Implementation should be case-insensitive, exceptions handled and exit via "" input.
"""

HEX_COLOURS = {"AliceBlue": "#f0f8ff",
               "AbsoluteZero": "#0048ba",
               "Aquamarine1": "#7fffd4",
               "Brown1": "#ff4040",
               "Cornsilk2": "#eee8cd",
               "Gray19": "#303030",
               "Lavender Blue": "#ccccff",
               "Lapis Lazuli": "#26619c",
               "Marigold": "#eaa221",
               "Zomp": "#39a78e"}

max_colour_name_len = max(len(colour) for colour in list(HEX_COLOURS.keys()))

for colour in HEX_COLOURS:
    print(f"{colour:>{max_colour_name_len}} is {HEX_COLOURS[colour]:>}")

colour_name = input("Please enter a colour name: ")
while colour != "":
    try:
        print(HEX_COLOURS[colour_name])
    except KeyError:
        print("Invalid colour name!")
    colour_name = input("Please enter a colour name: ")
