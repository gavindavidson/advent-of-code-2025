import pytest

from scripts import ProductIdRange


class TestProductIdRange:
    def test_parse_range(self):
        input_string = "95-115"
        product_id_range = ProductIdRange(input_string)
        assert product_id_range.start == 95
        assert product_id_range.end == 115

    def test_parse_range_bad_string(self):
        input_string = "95115"
        with pytest.raises(Exception) as exception_details:
            product_id_range = ProductIdRange(input_string)

    invalid_id_testdata = [
        ("11-22", [11, 22]),
        ("95-115", [99]),
        ("998-1012", [1010]),
        ("1188511880-1188511890", [1188511885]),
        ("222220-222224", [222222]),
        ("1698522-1698528", []),
        ("446443-446449", [446446]),
        ("38593856-38593862", [38593859]),
        ("3-22", [11, 22]),
        ("565653-565659", []),
        ("824824821-824824827", []),
        ("2121212118-2121212124", []),
    ]

    @pytest.mark.parametrize("range_string,expected_invalid_list", invalid_id_testdata)
    def test_invalid_ids(self, range_string, expected_invalid_list):
        product_id_range = ProductIdRange(range_string)
        assert product_id_range.invalid_ids() == expected_invalid_list

    invalid_id_v2_testdata = [
        ("11-22", [11, 22]),
        ("95-115", [99, 111]),
        ("998-1012", [999, 1010]),
        ("1188511880-1188511890", [1188511885]),
        ("222220-222224", [222222]),
        ("1698522-1698528", []),
        ("446443-446449", [446446]),
        ("38593856-38593862", [38593859]),
        ("3-22", [11, 22]),
        ("565653-565659", [565656]),
        ("824824821-824824827", [824824824]),
        ("2121212118-2121212124", [2121212121]),
    ]

    @pytest.mark.parametrize(
        "range_string,expected_invalid_list", invalid_id_v2_testdata
    )
    def test_invalid_ids_2(self, range_string, expected_invalid_list):
        product_id_range = ProductIdRange(range_string)
        assert product_id_range.invalid_ids_v2() == expected_invalid_list
