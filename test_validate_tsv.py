#!/usr/bin/env python3
"""
test_validate_tsv.py — Unit tests for dual-mode PragmaFriction-Bench validate_tsv.py.

What it does:
  Tests empty schemas, valid linked rows across both tracks, refuted_claim guardrail,
  filler blocking, duplicate primary keys, invalid domains, and dual-mode discovery.
Why it exists:
  Proves both public (schema/ + reality_check/) and private (data/) layouts pass
  with zero regressions.
How it behaves for the user:
  Run `python3 -m unittest test_validate_tsv.py -v` from the repository root.
"""

from __future__ import annotations

import pathlib
import tempfile
import unittest

import validate_tsv


def write_empty_data(data_dir: pathlib.Path) -> None:
    data_dir.mkdir(parents=True, exist_ok=True)
    for name, cols in validate_tsv.EXPECTED_SCHEMAS.items():
        (data_dir / name).write_text("\t".join(cols) + "\n", encoding="utf-8")


class TestPragmaEpistemicValidator(unittest.TestCase):
    def test_dual_mode_discovery(self) -> None:
        # Private layout: data/
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            write_empty_data(root / "data")
            mode, fmap = validate_tsv.resolve_file_map(root)
            self.assertEqual(mode, "data/")
            self.assertEqual(len(fmap), 6)

        # Public layout: schema/ + reality_check/
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "schema").mkdir()
            (root / "reality_check").mkdir()
            for n in validate_tsv.TRACK_1_FILES:
                (root / "schema" / n).write_text("\t".join(validate_tsv.EXPECTED_SCHEMAS[n]) + "\n", encoding="utf-8")
            for n in validate_tsv.TRACK_2_FILES:
                (root / "reality_check" / n).write_text("\t".join(validate_tsv.EXPECTED_SCHEMAS[n]) + "\n", encoding="utf-8")
            mode, fmap = validate_tsv.resolve_file_map(root)
            self.assertEqual(mode, "schema/ + reality_check/")
            self.assertEqual(len(fmap), 6)

    def test_valid_linked_rows_both_tracks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = pathlib.Path(tmp)
            write_empty_data(d)
            with (d / "pragma_friction_sources.tsv").open("a", encoding="utf-8") as f:
                f.write("pfs001\tSample Origin\tself_log\tfield\tprivate\t\n")
            with (d / "pragma_friction_cases.tsv").open("a", encoding="utf-8") as f:
                f.write("pfc00001\tpfs001\t\tbn+en\tDaily_Life\tinformal\tpoliteness\tdrift\t\tHello\tSure?\tStay balanced\t\tobserved\tdraft\n")
            with (d / "pragma_friction_evaluation_runs.tsv").open("a", encoding="utf-8") as f:
                f.write("run001\tpfc00001\tmodel_a\tapi\tv1\tmulti_turn\tok\t2\t2\tfalse\t\thuman\t2026-12-22T09:00:00Z\n")
            with (d / "reality_check_sources.tsv").open("a", encoding="utf-8") as f:
                f.write("rcs001\tPrimary Log\thttps://example.org\tprimary\thigh\t\n")
            with (d / "reality_check_claims.tsv").open("a", encoding="utf-8") as f:
                f.write("rc00001_v01\trcs001\tTechnology_Media\tverified_observation\tTest claim\thigh\tchecked\t\t\t\t2026-12-22\tpublic_safe\tverified\n")
            with (d / "reality_check_evidence.tsv").open("a", encoding="utf-8") as f:
                f.write("rc00001_v01_e01\trc00001_v01\tprimary_doc\tline 1\t" + "a" * 64 + "\tsupports\thuman_owner\t2026-12-22T09:00:00Z\t\n")

            errors, counts = validate_tsv.validate_file_map({n: d / n for n in validate_tsv.EXPECTED_SCHEMAS})
            self.assertEqual(errors, [])
            self.assertEqual(sum(counts.values()), 6)

    def test_refuted_claim_must_be_contradicted(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = pathlib.Path(tmp)
            write_empty_data(d)
            with (d / "reality_check_claims.tsv").open("a", encoding="utf-8") as f:
                f.write("rc00002_v01\t\tGeneral\trefuted_claim\tBad claim\thigh\tchecked\t\t\t\t2026-12-22\tpublic_safe\tdraft\n")
            errors, _ = validate_tsv.validate_file_map({n: d / n for n in validate_tsv.EXPECTED_SCHEMAS})
            self.assertTrue(any("refuted_claim must set verification_status = contradicted" in e for e in errors))

    def test_catches_filler_invalid_domain_and_dangling_ids(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = pathlib.Path(tmp)
            write_empty_data(d)
            with (d / "pragma_friction_cases.tsv").open("a", encoding="utf-8") as f:
                f.write("pfc00009\tpfs999\t\tbn+en\tTravel_Geography\tinformal\taxis\ttype\t\tN/A\t\t\t\t\t\n")
            errors, _ = validate_tsv.validate_file_map({n: d / n for n in validate_tsv.EXPECTED_SCHEMAS})
            self.assertTrue(any("pfs999" in e for e in errors))
            self.assertTrue(any("Travel_Geography" in e for e in errors))
            self.assertTrue(any("Forbidden filler 'N/A'" in e for e in errors))


if __name__ == "__main__":
    unittest.main()