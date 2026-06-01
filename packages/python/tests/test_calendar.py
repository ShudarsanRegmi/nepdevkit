from datetime import date
import unittest

from nepdevkit.calendar import (
    BsDate,
    add_days,
    format_bs_date,
    get_days_in_bs_month,
    get_fiscal_year,
    is_valid_bs_date,
    to_ad,
    to_bs,
)


class CalendarTests(unittest.TestCase):
    def test_anchor_date(self) -> None:
        self.assertEqual(to_ad(BsDate(1970, 1, 1)), date(1913, 4, 13))
        self.assertEqual(to_bs(date(1913, 4, 13)), BsDate(1970, 1, 1))

    def test_roundtrip_across_range(self) -> None:
        for bs in [
            BsDate(1970, 12, 30),
            BsDate(2000, 6, 15),
            BsDate(2050, 3, 31),
            BsDate(2082, 3, 32),
            BsDate(2093, 12, 30),
        ]:
            if is_valid_bs_date(bs.year, bs.month, bs.day):
                self.assertEqual(to_bs(to_ad(bs)), bs)

    def test_validation_and_month_days(self) -> None:
        self.assertTrue(is_valid_bs_date(2082, 3, 32))
        self.assertFalse(is_valid_bs_date(2082, 2, 32))
        self.assertFalse(is_valid_bs_date(1800, 1, 1))
        self.assertEqual(get_days_in_bs_month(2082, 3), 32)

    def test_add_days_and_fiscal_year(self) -> None:
        self.assertEqual(add_days(BsDate(2082, 1, 1), 10), BsDate(2082, 1, 11))
        self.assertEqual(add_days(BsDate(2082, 1, 11), -10), BsDate(2082, 1, 1))
        self.assertEqual(get_fiscal_year(BsDate(2082, 4, 1)), "2082/83")
        self.assertEqual(get_fiscal_year(BsDate(2082, 3, 32)), "2081/82")

    def test_format_bs_date(self) -> None:
        self.assertEqual(format_bs_date(BsDate(2082, 1, 1), "en"), "2082 Baishakh 1")
        self.assertEqual(format_bs_date(BsDate(2082, 1, 1), "np"), "२०८२ वैशाख १")


if __name__ == "__main__":
    unittest.main()
