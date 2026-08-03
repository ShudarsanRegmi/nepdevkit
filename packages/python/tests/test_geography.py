import unittest

from nepdevkit.geography import (
    get_districts,
    get_districts_by_province,
    get_provinces,
    search_districts,
)


class GeographyTests(unittest.TestCase):
    def test_provinces_and_districts_counts(self) -> None:
        self.assertEqual(len(get_provinces()), 7)
        self.assertEqual(len(get_districts()), 77)

    def test_province_filtering_and_search(self) -> None:
        bagmati = get_districts_by_province(3)
        self.assertEqual(len(bagmati), 13)
        self.assertTrue(any(d.name == "Kathmandu" for d in bagmati))

        matches = search_districts("kaski")
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0].headquarters, "Pokhara")


if __name__ == "__main__":
    unittest.main()
