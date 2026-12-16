import unittest
from grid import compare


class GridTest(unittest.TestCase):
    def test_published_example(self):
        x = compare()
        self.assertEqual(x["fiscal_year"], "2024/25")
        self.assertEqual(x["all_generation"], {"g_co2e_per_kwh": "389.38", "t_co2e": "194.69"})
        self.assertEqual(x["thermal_only"], {"g_co2e_per_kwh": "449.02", "t_co2e": "224.51"})
        self.assertEqual(x["difference_t_co2e"], "29.82")

    def test_unit_conversion(self):
        x = compare(1_000_000)
        self.assertEqual(x["all_generation"]["t_co2e"], "389.38")
        self.assertEqual(x["thermal_only"]["t_co2e"], "449.02")
        self.assertEqual(x["difference_t_co2e"], "59.64")

    def test_round_difference_last(self):
        self.assertEqual(compare(12)["difference_t_co2e"], "0.00")

    def test_bounds(self):
        self.assertEqual(compare(1)["all_generation"]["t_co2e"], "0.00")
        self.assertEqual(compare(1_000_000_000)["all_generation"]["t_co2e"], "389380.00")
        for bad in (0, -1, True, 1.5, "500000", 1_000_000_001):
            with self.subTest(kwh=bad), self.assertRaises(ValueError):
                compare(bad)


if __name__ == "__main__":
    unittest.main()
