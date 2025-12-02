print("--- Day 1: Secret Entrance ---")

import sys


class EntranceDial:
    position: int
    zero_points: int

    def __init__(self, position=50):
        self.position = position
        self.zero_points = 0

    def rotate(self, command):
        direction = command[0]
        magnitude = int(command[1:])

        if direction.lower() == "r":
            self.position += magnitude
        elif direction.lower() == "l":
            self.position -= magnitude
        else:
            raise Exception("Invalid command")

        #   Adjust for circular dial
        self.position = self.position % 100

        if self.position == 0:
            self.zero_points += 1


dial = EntranceDial(50)

with open(sys.argv[1]) as input_file:
    for line in input_file.readlines():
        dial.rotate(line)

print(f"Dial final position: {dial.position}")
print(f"Dial zero points: {dial.zero_points}")
