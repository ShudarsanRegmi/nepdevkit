import unittest

from nepdevkit.numbers import (
    LandAreaHill,
    LandAreaTerai,
    format_nepali_number,
    hill_to_sq_ft,
    number_to_words,
    sq_ft_to_hill,
    sq_ft_to_terai,
    terai_to_sq_ft,
    to_devanagari_digits,
    to_latin_digits,
)


class NumbersTests(unittest.TestCase):
    def test_digits_conversion(self) -> None:
        self.assertEqual(to_devanagari_digits("2082-01-01"), "२०८२-०१-०१")
        self.assertEqual(to_latin_digits("२०८२-०१-०१"), "2082-01-01")

    def test_nepali_grouping(self) -> None:
        self.assertEqual(format_nepali_number(1234567), "12,34,567")
        self.assertEqual(format_nepali_number("1234567.89", "np"), "१२,३४,५६७.८९")
        self.assertEqual(format_nepali_number(-987654), "-9,87,654")

    def test_number_to_words(self) -> None:
        self.assertEqual(number_to_words(125000, "en"), "One Lakh Twenty Five Thousand")
        self.assertEqual(number_to_words(125000, "np"), "एक लाख पच्चिस हजार")
        self.assertEqual(number_to_words(0, "en"), "Zero")

    def test_land_area_conversions(self) -> None:
        hill = LandAreaHill(ropani=1, aana=0, paisa=0, daam=0)
        self.assertEqual(hill_to_sq_ft(hill), 5476.0)
        self.assertEqual(sq_ft_to_hill(5476.0), hill)

        terai = LandAreaTerai(bigha=1, kattha=0, dhur=0)
        self.assertEqual(terai_to_sq_ft(terai), 72900.0)
        self.assertEqual(sq_ft_to_terai(72900.0), terai)


if __name__ == "__main__":
    unittest.main()
