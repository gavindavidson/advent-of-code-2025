print("--- Day 2: Gift Shop ---")

import sys
import math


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
        self.start = max(10, int(split[0]))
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

    def invalid_ids_v2(self):
        invalid_ids = []

        min_length = len(str(self.start))
        max_length = len(str(self.end))

        base_sequence_int = 1
        #   1012, max length 4, max_base_sequence 99, 4/2 =2 10^2 -1
        #   123456, max length 6, 999, 6/2 =3 10^3 -1
        max_base_sequence = math.pow(10, int(max_length / 2)) - 1

        while base_sequence_int <= max_base_sequence:
            base_sequence_str = str(base_sequence_int)
            base_sequence_length = len(base_sequence_str)

            sequence_repeats = int(min_length / base_sequence_length)
            candidate_int = int(base_sequence_str * sequence_repeats)
            while candidate_int <= self.end:
                if candidate_int >= self.start:
                    invalid_ids += [candidate_int]
                sequence_repeats += 1
                candidate_int = int(base_sequence_str * sequence_repeats)
            base_sequence_int += 1

        return sorted(set(invalid_ids))


if __name__ == "__main__":
    range_strings = []
    with open(sys.argv[1]) as input_file:
        range_strings = input_file.read().split(",")

    invalid_ids = []
    invalid_ids_2 = []
    for range_str in range_strings:
        product_id_range = ProductIdRange(range_str)
        invalid_ids += product_id_range.invalid_ids()
        invalid_ids_2 += product_id_range.invalid_ids_v2()

    print(f"Sum of invalid ids: {sum(invalid_ids)}")
    print(f"Sum of invalid ids (v2): {sum(invalid_ids_2)}")
