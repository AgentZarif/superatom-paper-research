import math
import unittest

from superatom_ti import TIModel, determinant_residual, scan_energy_levels, scan_zero_modes, validate_installation


class ToolkitTests(unittest.TestCase):
    def setUp(self):
        self.model = TIModel(A=1.0, B=1.0, M=4.75)

    def test_model_parameter_validation(self):
        for values in ((0, 1, 1), (1, -1, 1), (1, 1, float("nan"))):
            with self.subTest(values=values), self.assertRaises(ValueError):
                TIModel(*values)

    def test_sector_validation(self):
        with self.assertRaises(ValueError):
            determinant_residual(self.model, 0.0, 1.0, 1, 1.5)
        with self.assertRaises(ValueError):
            determinant_residual(self.model, 0.0, 0.5, 0, 1.5)

    def test_known_zero_mode_roots_both_parities(self):
        roots = (1.5968885466001494, 1.9496794386208842)
        for parity in (-1, 1):
            for radius in roots:
                self.assertLess(
                    determinant_residual(self.model, 0.0, 0.5, parity, radius),
                    1e-10,
                )

    def test_repeated_root_residual_is_finite_and_positive(self):
        critical = TIModel(A=1.0, B=1.0, M=0.25)
        for j in (0.5, 1.5, 2.5, 5.5):
            for parity in (-1, 1):
                value = determinant_residual(critical, 0.0, j, parity, 1.7)
                self.assertTrue(math.isfinite(value))
                self.assertGreater(value, 0.0)

    def test_zero_mode_scan_recovers_benchmark_pair(self):
        result = scan_zero_modes(
            self.model, 0.5, 1, 1.45, 2.10, samples=401, tolerance=1e-7
        )
        actual = [item["radius"] for item in result["candidates"]]
        expected = (1.5968885466001494, 1.9496794386208842)
        self.assertEqual(len(actual), 2)
        for value, target in zip(actual, expected):
            self.assertLess(abs(value - target), 2e-4)


    def test_spectrum_scan_accepts_negative_to_positive_energy_window(self):
        result = scan_energy_levels(
            self.model, 0.5, 1, 1.5968885466001494,
            -0.1, 0.1, samples=401, tolerance=1e-7,
        )
        candidates = result["candidates"]
        self.assertEqual(len(candidates), 1)
        self.assertLess(abs(candidates[0]["energy"]), 2e-4)

    def test_zero_mode_scan_rejects_nonpositive_radius(self):
        with self.assertRaises(ValueError):
            scan_zero_modes(self.model, 0.5, 1, -0.1, 2.0, samples=50)

    def test_self_validation(self):
        result = validate_installation()
        self.assertEqual(result["status"], "PASS", result)


if __name__ == "__main__":
    unittest.main()
