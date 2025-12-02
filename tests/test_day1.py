import pytest

from scripts import EntranceDial


class TestEntranceDial:
    def test_dial_starts_at_50(self):
        dial = EntranceDial(50)
        assert dial.position == 50

    single_rotate_testdata = [
        (11, "R8", 19, 0, 0),
        (50, "L8", 42, 0, 0),
        (19, "L19", 0, 1, 1),
        (0, "L1", 99, 0, 0),
        (4, "L10", 94, 0, 1),
        (1, "L99", 2, 0, 1),
        (10, "R95", 5, 0, 1),
        (10, "R90", 0, 1, 1),
        (50, "R1000", 50, 0, 10),
        (50, "L1000", 50, 0, 10),
        (0, "L100", 0, 1, 1),
        (0, "R100", 0, 1, 1),
        (0, "R300", 0, 1, 3),
        (0, "L300", 0, 1, 3),
    ]

    @pytest.mark.parametrize(
        "start,command,end,zero_points,zero_passes", single_rotate_testdata
    )
    def test_rotate_final_position(self, start, command, end, zero_points, zero_passes):
        dial = EntranceDial(start)
        dial.rotate(command)
        assert dial.position == end

    @pytest.mark.parametrize(
        "start,command,end,zero_points,zero_passes", single_rotate_testdata
    )
    def test_rotate_zero_points(self, start, command, end, zero_points, zero_passes):
        dial = EntranceDial(start)
        dial.rotate(command)
        assert dial.zero_points == zero_points

    @pytest.mark.parametrize(
        "start,command,end,zero_points,zero_passes", single_rotate_testdata
    )
    def test_rotate_zero_passes(self, start, command, end, zero_points, zero_passes):
        dial = EntranceDial(start)
        dial.rotate(command)
        assert dial.zero_passes == zero_passes

    rotate_script = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82"""

    def test_rotate_script_final_position(self):
        start = 50
        expected_end = 32
        dial = EntranceDial(start)
        for command in self.rotate_script.splitlines():
            dial.rotate(command)

        assert dial.position == expected_end

    def test_rotate_script_zero_points(self):
        start = 50
        expected_zero_points = 3
        dial = EntranceDial(start)
        for command in self.rotate_script.splitlines():
            dial.rotate(command)

        assert dial.zero_points == expected_zero_points

    def test_rotate_script_zero_passes(self):
        start = 50
        expected_zero_passes = 6
        dial = EntranceDial(start)
        for command in self.rotate_script.splitlines():
            dial.rotate(command)

        assert dial.zero_passes == expected_zero_passes
