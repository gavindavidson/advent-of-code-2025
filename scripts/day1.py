print("--- Day 1: Secret Entrance ---")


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
