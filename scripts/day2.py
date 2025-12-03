print("--- Day 2: Gift Shop ---")

import sys


class InvalidIdIterator:
    cursor: int

    def __init__(self, start_value=0):
        self.cursor = max(10, start_value)

    def __iter__(self):
        return self

    def cursor_front_half(self):
        candidate_str = str(self.cursor)
        half_length = int(len(candidate_str) / 2)

        return int(candidate_str[:half_length])

    def __next__(self):
        candidate_int_from_front_half = lambda front_half: int(
            str(front_half) + str(front_half)
        )

        front_half = self.cursor_front_half()
        candidate_int = candidate_int_from_front_half(front_half)

        while candidate_int < self.cursor:
            front_half += 1
            candidate_int = candidate_int_from_front_half(front_half)

        self.cursor = candidate_int + 1
        return candidate_int


class ProductIdRange:
    start: int
    end: int

    def __init__(self, range_string):
        split = range_string.split("-")
        self.start = int(split[0])
        self.end = int(split[1])

    def invalid_ids(self):
        # Since the young Elf was just doing silly patterns, you can find the invalid IDs by
        # looking for any ID which is made only of some sequence of digits repeated twice. So,
        # 55 (5 twice), 6464 (64 twice), and 123123 (123 twice) would all be invalid IDs.

        result = []

        for invalid_id in iter(InvalidIdIterator(self.start)):
            if invalid_id <= self.end:
                result += [invalid_id]
            else:
                break

        return result


if __name__ == "__main__":
    range_strings = []
    with open(sys.argv[1]) as input_file:
        range_strings = input_file.read().split(",")

    invalid_ids = []
    for range_str in range_strings:
        product_id_range = ProductIdRange(range_str)
        invalid_ids += product_id_range.invalid_ids()

    print(f"Sum of invalid ids: {sum(invalid_ids)}")
