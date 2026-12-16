"""Tests for tools/superatom_audit.py; standard-library unittest only."""
import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "tools" / "superatom_audit.py"
SPEC = importlib.util.spec_from_file_location("superatom_audit", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def sample():
    return {
        "status": "reproduced; not a novelty claim",
        "dimensionless_parameters": {"A": 1.0, "B": 1.0, "M": 4.0,
                                     "q_4BM_over_A2": 16.0, "R0": 0.25},
        "analytic_j_half_roots": {"R": [1.0, 2.0], "R_over_R0": [4.0, 8.0]},
        "archived_exact_determinant_checks": [
            {"normalized_determinant": 0.0}, {"normalized_determinant": 1e-12}],
        "finite_difference_convergence": [
            {"n_radial_points": 10, "R_roots": [0.9, 1.8],
             "absolute_error_vs_exact": [0.1, 0.2]},
            {"n_radial_points": 20, "R_roots": [0.95, 1.9],
             "absolute_error_vs_exact": [0.05, 0.1]}],
        "first_lobe_tangency": {"scope": "local; global root-count theorem not established"},
        "caveats": ["reproduction only"]
    }


class AuditTests(unittest.TestCase):
    def test_consistent_archive(self):
        result = MODULE.audit(sample())
        self.assertTrue(result["valid"], result["errors"])
        self.assertEqual(result["summary"]["analytic_roots"], 2)
        self.assertTrue(any("not a novelty" in x for x in result["warnings"]))

    def test_detects_parameter_mismatch(self):
        data = sample()
        data["dimensionless_parameters"]["q_4BM_over_A2"] = 99
        result = MODULE.audit(data)
        self.assertFalse(result["valid"])
        self.assertTrue(any("q mismatch" in x for x in result["errors"]))

    def test_detects_wrong_reported_error(self):
        data = sample()
        data["finite_difference_convergence"][0]["absolute_error_vs_exact"][0] = 0.4
        result = MODULE.audit(data)
        self.assertFalse(result["valid"])
        self.assertTrue(any("reported absolute error" in x for x in result["errors"]))

    def test_warns_on_nonconvergence(self):
        data = sample()
        data["finite_difference_convergence"][1]["R_roots"] = [0.89, 1.79]
        data["finite_difference_convergence"][1]["absolute_error_vs_exact"] = [0.11, 0.21]
        result = MODULE.audit(data)
        self.assertTrue(result["valid"], result["errors"])
        self.assertTrue(any("not strictly decreasing" in x for x in result["warnings"]))

    def test_rejects_missing_convergence_rows(self):
        data = sample()
        data["finite_difference_convergence"] = []
        self.assertFalse(MODULE.audit(data)["valid"])

    def test_rejects_non_object_input(self):
        result = MODULE.audit([])
        self.assertFalse(result["valid"])


if __name__ == "__main__":
    unittest.main()
