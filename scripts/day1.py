print("--- Day 1: Secret Entrance ---")

import sys


class EntranceDial:
    position: int
    zero_points: int
    zero_passes: int

    def __init__(self, position=50):
        self.position = position
        self.zero_points = 0
        self.zero_passes = 0

    def rotate(self, command):
        direction = command[0]
        magnitude = int(command[1:])

        if direction.lower() == "r":
            projected_position = self.position + magnitude

            if projected_position > 99:
                self.zero_passes += int(projected_position / 100)

        elif direction.lower() == "l":
            projected_position = self.position - magnitude

            if projected_position <= 0:
                if self.position != 0:
                    self.zero_passes += abs(int(projected_position / 100)) + 1
                else:
                    self.zero_passes += abs(int(projected_position / 100))
        else:
            raise Exception("Invalid command")

        self.position = projected_position % 100

        if self.position == 0:
            self.zero_points += 1


if __name__ == "__main__":
    dial = EntranceDial(50)

    with open(sys.argv[1]) as input_file:
        for line in input_file.readlines():
            dial.rotate(line)

    print(f"Dial final position: {dial.position}")
    print(f"Dial zero points: {dial.zero_points}")
    print(f"Dial zero passes: {dial.zero_passes}")
