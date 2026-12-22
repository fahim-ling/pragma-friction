# PragmaFriction: Reality-Check Schemas (`reality_check/`)

This directory is **Track 2** of **PragmaFriction** (`pragma-friction`). It defines a domain-agnostic schema for separating observations, calculations, assumptions, bounded estimates, open unknowns, and refuted claims.

Track 1 (`schema/`) uses `CC BY-NC 4.0`. Everything inside `reality_check/` is licensed under **Apache License 2.0**, so researchers and engineers can reuse it directly with attribution and patent clarity.

## Files in This Directory

| File | Columns | Purpose |
| :--- | :---: | :--- |
| `reality_check_claims.tsv` | 13 | Core claim registry with `epistemic_class`, `confidence_tier`, `verification_status`, `formula_or_basis`, `uncertainty_note`, and `falsification_condition`. |
| `reality_check_evidence.tsv` | 9 | Backing evidence linked to `claim_id` with `evidence_type`, `locator_ref`, `excerpt_hash`, `supports_direction`, and `verified_by`. |
| `reality_check_sources.tsv` | 6 | Source registry tracking `source_id`, `title`, `uri_or_path`, `source_kind`, and `reliability_tier`. |
| `LICENSE` | — | Apache License 2.0 covering all files inside `reality_check/`. |

## Key Guardrail

Any claim tagged `epistemic_class = refuted_claim` must set `verification_status = contradicted`. When using `validate_tsv.py`, this rule is checked automatically.

## Standalone Extraction

Because `reality_check/` carries its own `LICENSE` and `README.md`, it can be split into a standalone repository later without losing commit history:

```bash
git subtree split -P reality_check -b reality-check-standalone
```

## Links & Contact

Website: https://sylhex.pages.dev/  
Portfolio: https://fahim-ling.github.io  
Repository: https://github.com/fahim-ling/pragma-friction  
ORCID: https://orcid.org/0009-0001-5383-1081  
Contact: contact.fahim.ling@gmail.com

Copyright 2026 Fahim Ahmed (`fahim-ling`). Licensed under the Apache License, Version 2.0.
