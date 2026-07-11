import unittest

from nepdevkit.validation import (
    detect_carrier,
    find_bank_by_swift,
    get_banks,
    is_valid_nepal_phone,
    is_valid_pan_vat,
    is_valid_vehicle_plate,
    normalize_nepal_phone,
)


class ValidationTests(unittest.TestCase):
    def test_phone_and_carrier(self) -> None:
        self.assertEqual(normalize_nepal_phone("+977-9841234567"), "9841234567")
        self.assertTrue(is_valid_nepal_phone("9841234567"))
        self.assertTrue(is_valid_nepal_phone("014412345"))
        self.assertFalse(is_valid_nepal_phone("12345"))

        self.assertEqual(detect_carrier("+977 9841234567"), "NTC")
        self.assertEqual(detect_carrier("9801234567"), "NCELL")
        self.assertEqual(detect_carrier("9611234567"), "SMART")
        self.assertEqual(detect_carrier("014412345"), "LANDLINE")

    def test_pan_and_vehicle_plate(self) -> None:
        self.assertTrue(is_valid_pan_vat("301234567"))
        self.assertTrue(is_valid_pan_vat("३०१२३४५६७"))
        self.assertFalse(is_valid_pan_vat("12345"))

        self.assertTrue(is_valid_vehicle_plate("Ba 2 Cha 1234"))
        self.assertTrue(is_valid_vehicle_plate("Bagmati 01-025 Cha 1234"))
        self.assertFalse(is_valid_vehicle_plate("INVALID"))

    def test_banks_lookup(self) -> None:
        self.assertGreaterEqual(len(get_banks()), 8)
        nabil = find_bank_by_swift("narbnpka")
        self.assertIsNotNone(nabil)
        assert nabil is not None
        self.assertEqual(nabil.code, "NABIL")


if __name__ == "__main__":
    unittest.main()
