import pytest

from scripts import EntranceDial

class TestEntranceDial:
    def test_dial_starts_at_50(self):
        dial = EntranceDial(50)
        assert dial.position == 50

    single_command_testdata = [
        (11, "R8", 19),
        (19, "L19", 0),
        (0, "L1", 99),
        (4, "L10", 94),
        (1, "L99", 2),
        (10, "R95", 5),
    ]

    @pytest.mark.parametrize("start,command,end", single_command_testdata)
    def test_single_command(self, start, command, end):
        dial = EntranceDial(start)
        dial.rotate(command)
        assert dial.position == end
