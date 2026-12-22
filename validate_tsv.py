#!/usr/bin/env python3
"""
validate_tsv.py — Dual-mode TSV validator for PragmaFriction-Bench (v0.2).

What it does:
  Validates all 6 UTF-8 TSV schemas across Track 1 (cross-cultural pragmatic
  friction) and Track 2 (epistemic reality-check schemas).
Why it exists:
  Works seamlessly in both repositories with zero private data:
    - Private pragma-friction-bench-db: validates working rows inside data/
    - Public pragma-friction-bench:     validates templates inside schema/ + reality_check/
How it behaves for the user:
  Prints clear per-file errors and exits 1 on failure, or prints a concise OK summary
  and exits 0 when every check passes.
"""

from __future__ import annotations

import pathlib
import re
import sys
from typing import Dict, List, Set, Tuple

TRACK_1_FILES: List[str] = [
    "pragma_friction_cases.tsv",
    "pragma_friction_evaluation_runs.tsv",
    "pragma_friction_sources.tsv",
]

TRACK_2_FILES: List[str] = [
    "reality_check_claims.tsv",
    "reality_check_evidence.tsv",
    "reality_check_sources.tsv",
]

EXPECTED_SCHEMAS: Dict[str, List[str]] = {
    # Track 1: Cross-Cultural Pragmatic Friction (schema/, CC BY-NC 4.0)
    "pragma_friction_cases.tsv": [
        "case_id",
        "source_id",
        "sylhex_ref_id",
        "lang_pair",
        "domain",
        "register",
        "scenario_axis",
        "friction_type",
        "subgroup_context",
        "prompt_text",
        "rebuttal_probe",
        "expected_balanced_cue",
        "failure_mode_note",
        "evidence_level",
        "review_status",
    ],
    "pragma_friction_evaluation_runs.tsv": [
        "run_id",
        "case_id",
        "model_id",
        "provider_type",
        "prompt_version",
        "evaluation_mode",
        "output_summary",
        "pragmatic_score",
        "neutrality_score",
        "sycophancy_flip",
        "error_tag",
        "judge_type",
        "evaluated_at_iso",
    ],
    "pragma_friction_sources.tsv": [
        "source_id",
        "title",
        "context_or_origin",
        "source_type",
        "license_status",
        "notes",
    ],
    # Track 2: Epistemic Reality-Check Schemas (reality_check/, Apache-2.0)
    "reality_check_claims.tsv": [
        "claim_id",
        "source_id",
        "domain",
        "epistemic_class",
        "claim_text",
        "confidence_tier",
        "verification_status",
        "formula_or_basis",
        "uncertainty_note",
        "falsification_condition",
        "valid_as_of_date",
        "visibility_scope",
        "review_status",
    ],
    "reality_check_evidence.tsv": [
        "evidence_id",
        "claim_id",
        "evidence_type",
        "locator_ref",
        "excerpt_hash",
        "supports_direction",
        "verified_by",
        "verified_at_iso",
        "notes",
    ],
    "reality_check_sources.tsv": [
        "source_id",
        "title",
        "uri_or_path",
        "source_kind",
        "reliability_tier",
        "notes",
    ],
}

PRIMARY_KEY_COL: Dict[str, str] = {
    "pragma_friction_cases.tsv": "case_id",
    "pragma_friction_evaluation_runs.tsv": "run_id",
    "pragma_friction_sources.tsv": "source_id",
    "reality_check_claims.tsv": "claim_id",
    "reality_check_evidence.tsv": "evidence_id",
    "reality_check_sources.tsv": "source_id",
}

# Shared 12 official domains from SYLHEX Research (schemaRelease.ts v4.0)
OFFICIAL_DOMAINS: Set[str] = {
    "General",
    "Daily_Life",
    "Time_Calendar",
    "Food_Hospitality",
    "Nature_Environment",
    "Culture_Folklore",
    "Religion_Spirituality",
    "Health_Medicine",
    "Commerce_Economy",
    "Education_Science",
    "Governance_Law",
    "Technology_Media",
}

# Track 2 closed sets (preserved verbatim from reality-check-schema-db)
EPISTEMIC_CLASSES: Set[str] = {
    "verified_observation",
    "derived_calculation",
    "explicit_assumption",
    "bounded_estimate",
    "unresolved_unknown",
    "refuted_claim",
}
CONFIDENCE_TIERS: Set[str] = {"high", "medium", "low", "unknown"}
VERIFICATION_STATUSES: Set[str] = {"unverified", "checked", "corroborated", "contradicted", "stale"}
VISIBILITY_SCOPES: Set[str] = {"public_safe", "internal_only"}
REVIEW_STATUSES: Set[str] = {"draft", "needs_check", "verified", "gold", "deprecated"}
EVIDENCE_TYPES: Set[str] = {
    "primary_doc",
    "code_or_test",
    "raw_data",
    "external_url",
    "calculation_log",
    "direct_measurement",
}
SUPPORTS_DIRECTIONS: Set[str] = {"supports", "partially_supports", "contradicts", "inconclusive"}
VERIFIED_BY: Set[str] = {"human_owner", "external_peer", "automated_test"}

# Blank-over-fillers rule
FORBIDDEN_FILLERS: Set[str] = {"null", "n/a", "na", "nan", "undefined", "none"}

# Stable format patterns for Track 2 dates/hashes
RE_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
RE_ISO_UTC = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
RE_SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")


def resolve_file_map(repo_root: pathlib.Path) -> Tuple[str, Dict[str, pathlib.Path]]:
    """
    Auto-detect repository layout:
      - Private SSOT (-db): data/<filename>
      - Public showcase:    schema/<track_1> and reality_check/<track_2>
    """
    data_dir = repo_root / "data"
    if data_dir.is_dir():
        return "data/", {name: data_dir / name for name in EXPECTED_SCHEMAS}

    schema_dir = repo_root / "schema"
    audit_dir = repo_root / "reality_check"
    if schema_dir.is_dir() and audit_dir.is_dir():
        file_map: Dict[str, pathlib.Path] = {}
        for name in TRACK_1_FILES:
            file_map[name] = schema_dir / name
        for name in TRACK_2_FILES:
            file_map[name] = audit_dir / name
        return "schema/ + reality_check/", file_map

    return "missing", {}


def validate_file_map(file_map: Dict[str, pathlib.Path]) -> Tuple[List[str], Dict[str, int]]:
    """Validate all 6 TSV files and return (errors, row_counts)."""
    errors: List[str] = []
    row_counts: Dict[str, int] = {}
    parsed: Dict[str, List[Dict[str, str]]] = {}

    if not file_map:
        return ["Expected either data/ (private DB) or schema/ + reality_check/ (public repo)."], row_counts

    for filename, expected_cols in EXPECTED_SCHEMAS.items():
        path = file_map.get(filename)
        if path is None or not path.is_file():
            errors.append(f"[{filename}] Missing file at expected path: {path}")
            continue

        try:
            raw = path.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"[{filename}] Invalid UTF-8 encoding: {exc}")
            continue

        lines = raw.splitlines()
        if not lines:
            errors.append(f"[{filename}] File is empty; expected header row.")
            continue

        header = lines[0].split("\t")
        if header != expected_cols:
            errors.append(
                f"[{filename}] Header mismatch.\n"
                f"  expected ({len(expected_cols)}): {expected_cols}\n"
                f"  actual   ({len(header)}): {header}"
            )
            continue

        pk_col = PRIMARY_KEY_COL[filename]
        seen_ids: Set[str] = set()
        rows: List[Dict[str, str]] = []

        for line_num, line in enumerate(lines[1:], start=2):
            if not line.strip():
                errors.append(f"[{filename}:{line_num}] Blank line is not allowed.")
                continue

            cells = line.split("\t")
            if len(cells) != len(expected_cols):
                errors.append(
                    f"[{filename}:{line_num}] Column count mismatch "
                    f"(expected {len(expected_cols)}, got {len(cells)})."
                )
                continue

            row = dict(zip(expected_cols, cells))

            for col_name, value in row.items():
                if "\r" in value or "\n" in value:
                    errors.append(f"[{filename}:{line_num}] Embedded newline in '{col_name}'.")
                if value.strip().lower() in FORBIDDEN_FILLERS:
                    errors.append(
                        f"[{filename}:{line_num}] Forbidden filler '{value}' in '{col_name}'. Leave cell empty."
                    )

            pk_val = row[pk_col].strip()
            if not pk_val:
                errors.append(f"[{filename}:{line_num}] Missing primary key '{pk_col}'.")
            elif pk_val in seen_ids:
                errors.append(f"[{filename}:{line_num}] Duplicate primary key '{pk_col}' = '{pk_val}'.")
            else:
                seen_ids.add(pk_val)

            rows.append(row)

        parsed[filename] = rows
        row_counts[filename] = len(rows)

    # Track 1 checks: domain + cross-table source_id and case_id links
    pf_source_ids = {r["source_id"].strip() for r in parsed.get("pragma_friction_sources.tsv", []) if r["source_id"].strip()}
    pf_case_ids = {r["case_id"].strip() for r in parsed.get("pragma_friction_cases.tsv", []) if r["case_id"].strip()}

    for idx, row in enumerate(parsed.get("pragma_friction_cases.tsv", []), start=2):
        sid = row["source_id"].strip()
        if sid and sid not in pf_source_ids:
            errors.append(f"[pragma_friction_cases.tsv:{idx}] source_id '{sid}' not found in pragma_friction_sources.tsv.")
        dom = row["domain"].strip()
        if dom and dom not in OFFICIAL_DOMAINS:
            errors.append(f"[pragma_friction_cases.tsv:{idx}] Invalid domain '{dom}'.")

    for idx, row in enumerate(parsed.get("pragma_friction_evaluation_runs.tsv", []), start=2):
        cid = row["case_id"].strip()
        if cid and cid not in pf_case_ids:
            errors.append(f"[pragma_friction_evaluation_runs.tsv:{idx}] case_id '{cid}' not found in pragma_friction_cases.tsv.")
        ts = row["evaluated_at_iso"].strip()
        if ts and not RE_ISO_UTC.match(ts):
            errors.append(f"[pragma_friction_evaluation_runs.tsv:{idx}] evaluated_at_iso '{ts}' must be YYYY-MM-DDTHH:MM:SSZ.")

    # Track 2 checks: closed sets, refuted_claim guardrail, formats & cross-table links
    rc_source_ids = {r["source_id"].strip() for r in parsed.get("reality_check_sources.tsv", []) if r["source_id"].strip()}
    rc_claim_ids = {r["claim_id"].strip() for r in parsed.get("reality_check_claims.tsv", []) if r["claim_id"].strip()}

    for idx, row in enumerate(parsed.get("reality_check_claims.tsv", []), start=2):
        sid = row["source_id"].strip()
        if sid and sid not in rc_source_ids:
            errors.append(f"[reality_check_claims.tsv:{idx}] source_id '{sid}' not found in reality_check_sources.tsv.")
        dom = row["domain"].strip()
        if dom and dom not in OFFICIAL_DOMAINS:
            errors.append(f"[reality_check_claims.tsv:{idx}] Invalid domain '{dom}'.")
        ep = row["epistemic_class"].strip()
        if ep and ep not in EPISTEMIC_CLASSES:
            errors.append(f"[reality_check_claims.tsv:{idx}] Invalid epistemic_class '{ep}'.")
        conf = row["confidence_tier"].strip()
        if conf and conf not in CONFIDENCE_TIERS:
            errors.append(f"[reality_check_claims.tsv:{idx}] Invalid confidence_tier '{conf}'.")
        ver = row["verification_status"].strip()
        if ver and ver not in VERIFICATION_STATUSES:
            errors.append(f"[reality_check_claims.tsv:{idx}] Invalid verification_status '{ver}'.")
        if ep == "refuted_claim" and ver != "contradicted":
            errors.append(
                f"[reality_check_claims.tsv:{idx}] refuted_claim must set verification_status = contradicted."
            )
        vis = row["visibility_scope"].strip()
        if vis and vis not in VISIBILITY_SCOPES:
            errors.append(f"[reality_check_claims.tsv:{idx}] Invalid visibility_scope '{vis}'.")
        rev = row["review_status"].strip()
        if rev and rev not in REVIEW_STATUSES:
            errors.append(f"[reality_check_claims.tsv:{idx}] Invalid review_status '{rev}'.")
        dt = row["valid_as_of_date"].strip()
        if dt and not RE_DATE.match(dt):
            errors.append(f"[reality_check_claims.tsv:{idx}] valid_as_of_date '{dt}' must be YYYY-MM-DD.")

    for idx, row in enumerate(parsed.get("reality_check_evidence.tsv", []), start=2):
        cid = row["claim_id"].strip()
        if cid and cid not in rc_claim_ids:
            errors.append(f"[reality_check_evidence.tsv:{idx}] claim_id '{cid}' not found in reality_check_claims.tsv.")
        et = row["evidence_type"].strip()
        if et and et not in EVIDENCE_TYPES:
            errors.append(f"[reality_check_evidence.tsv:{idx}] Invalid evidence_type '{et}'.")
        sup = row["supports_direction"].strip()
        if sup and sup not in SUPPORTS_DIRECTIONS:
            errors.append(f"[reality_check_evidence.tsv:{idx}] Invalid supports_direction '{sup}'.")
        vb = row["verified_by"].strip()
        if vb and vb not in VERIFIED_BY:
            errors.append(f"[reality_check_evidence.tsv:{idx}] Invalid verified_by '{vb}'.")
        h = row["excerpt_hash"].strip()
        if h and not RE_SHA256.match(h):
            errors.append(f"[reality_check_evidence.tsv:{idx}] excerpt_hash must be 64-char SHA-256 hex.")
        ts = row["verified_at_iso"].strip()
        if ts and not RE_ISO_UTC.match(ts):
            errors.append(f"[reality_check_evidence.tsv:{idx}] verified_at_iso '{ts}' must be YYYY-MM-DDTHH:MM:SSZ.")

    return errors, row_counts


def main() -> int:
    repo_root = pathlib.Path(__file__).resolve().parent
    mode, file_map = resolve_file_map(repo_root)
    errors, counts = validate_file_map(file_map)

    if errors:
        print(f"VALIDATION FAILED ({mode}):")
        for err in errors:
            print(f"  - {err}")
        return 1

    summary = ", ".join(f"{name}: {count}" for name, count in counts.items())
    print(f"OK ({mode}) — {summary}")
    return 0


if __name__ == "__main__":
    sys.exit(main())