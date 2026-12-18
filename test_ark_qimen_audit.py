#!/usr/bin/env python3
"""
test_ark_qimen_audit.py
=======================
Deterministic standard-library unit test suite verifying 81-scenario bijection,
TSV structural integrity, Stefan-Boltzmann radiative physics, ARK Mode A baseline
anchors, and Center-5 Coupled Lattice (Mode B) damping invariants.

Author: Jason Yao (Independent Researcher)
License: MIT
"""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import ark_qimen_audit as engine


class TestArkQimenAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tmpdir = tempfile.TemporaryDirectory()
        cls.out_dir = Path(cls.tmpdir.name)
        cls.payload = engine.run_full_audit(cls.out_dir)

    @classmethod
    def tearDownClass(cls) -> None:
        cls.tmpdir.cleanup()

    def test_grid_cardinality_and_bijection(self) -> None:
        scenarios = self.payload["scenarios"]
        self.assertEqual(len(scenarios), 81)
        ids = {s["scenario_id"] for s in scenarios}
        coords = {(s["grid_row"], s["grid_col"]) for s in scenarios}
        tuples = {
            (
                s["exogenous"]["wage_cap_multiple"],
                s["exogenous"]["spillover_factor"],
                s["exogenous"]["annual_churn_rate"],
                s["exogenous"]["terrestrial_cagr"],
            )
            for s in scenarios
        }
        self.assertEqual(len(ids), 81)
        self.assertEqual(len(coords), 81)
        self.assertEqual(len(tuples), 81)

    def test_mode_a_ark_baseline_anchors(self) -> None:
        summary = self.payload["summary"]
        self.assertEqual(summary["mode_a_ark_uncoupled_wins"], 80)
        c_a = summary["central_scenario_S41_anchors"]["mode_a"]
        self.assertAlmostEqual(c_a["spacex_2027q4_gw"], 13.0, places=2)
        self.assertTrue(4200.0 <= c_a["spacex_2036q4_gw"] <= 4320.0)
        self.assertTrue(0.86 <= c_a["spacex_global_compute_share_2036"] <= 0.90)
        self.assertTrue(67.5 <= c_a["industry_ai_rev_2036_t"] <= 70.0)
        self.assertTrue(41.0 <= c_a["spacex_ai_rev_2036_t"] <= 43.0)
        self.assertIn(c_a["overtake_year"], (2033, 2034))

    def test_mode_b_coupled_collapse_and_monotonicity(self) -> None:
        summary = self.payload["summary"]
        self.assertLessEqual(summary["mode_b_center5_coupled_wins"], 5)
        c_a = summary["central_scenario_S41_anchors"]["mode_a"]
        c_b = summary["central_scenario_S41_anchors"]["mode_b"]
        # Host GDP clamp prevents $68.8T extraction from ~$174T global GDP
        self.assertLess(c_b["industry_ai_rev_2036_t"], 16.5)
        # Lessee escape cuts 2030 external lease share well below planned 35%
        self.assertLess(c_b["effective_lease_share_2030"], 0.10)
        # Thermal & SEU tomb damping reduces 2036 SpaceX GW by >80%
        self.assertLess(c_b["spacex_2036q4_gw"], 0.20 * c_a["spacex_2036q4_gw"])

    def test_stefan_boltzmann_radiator_physics(self) -> None:
        phys = self.payload["physical_constants"]
        # Net double-sided flux at 335 K (eps=0.88) minus 240 W/m^2 parasitic load is ~1016.8 W/m^2
        self.assertTrue(1000.0 <= phys["net_double_sided_rejection_w_m2"] <= 1035.0)
        self.assertTrue(0.95 <= phys["required_radiator_km2_per_gw"] <= 1.02)

    def test_tsv_outputs_strict_alignment_and_zero_nulls(self) -> None:
        for fname, expected_rows in (("81_scenario_comparison.tsv", 82), ("FALSIFICATION_LEDGER.tsv", 4)):
            p = self.out_dir / fname
            self.assertTrue(p.exists())
            lines = p.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(lines), expected_rows)
            header_cols = len(lines[0].split("\t"))
            self.assertGreaterEqual(header_cols, 9)
            for ln in lines:
                cols = ln.split("\t")
                self.assertEqual(len(cols), header_cols)
                for cell in cols:
                    self.assertNotEqual(cell.strip(), "")
                    self.assertNotIn(cell.strip().lower(), {"none", "null", "nan"})

    def test_central_quarterly_trace_has_40_quarters(self) -> None:
        s41 = next(s for s in self.payload["scenarios"] if s["scenario_id"] == "S41")
        trace_a = s41["central_quarterly_trace"]["mode_a_ark_uncoupled"]
        trace_b = s41["central_quarterly_trace"]["mode_b_center5_coupled"]
        self.assertEqual(len(trace_a), 40)
        self.assertEqual(len(trace_b), 40)
        self.assertEqual(trace_a[0]["quarter"], "2027Q1")
        self.assertEqual(trace_a[-1]["quarter"], "2036Q4")


if __name__ == "__main__":
    unittest.main()
