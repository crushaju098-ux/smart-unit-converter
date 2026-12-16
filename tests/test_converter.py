import unittest

from converter import convert_length, convert_weight, convert_temperature


class TestSmartUnitConverter(unittest.TestCase):
    def test_km_to_m(self):
        self.assertAlmostEqual(convert_length(2, "km", "m"), 2000)

    def test_cm_to_inch(self):
        self.assertAlmostEqual(convert_length(2.54, "cm", "inch"), 1)

    def test_kg_to_g(self):
        self.assertAlmostEqual(convert_weight(1.5, "kg", "g"), 1500)

    def test_lb_to_kg(self):
        self.assertAlmostEqual(convert_weight(1, "lb", "kg"), 0.45359237)

    def test_celsius_to_fahrenheit(self):
        self.assertAlmostEqual(convert_temperature(100, "C", "F"), 212)

    def test_fahrenheit_to_celsius(self):
        self.assertAlmostEqual(convert_temperature(32, "F", "C"), 0)

    def test_kelvin_below_absolute_zero_is_rejected(self):
        with self.assertRaises(ValueError):
            convert_temperature(-0.01, "K", "C")

    def test_unknown_unit_is_rejected(self):
        with self.assertRaises(ValueError):
            convert_length(10, "mile", "m")


if __name__ == "__main__":
    unittest.main()
