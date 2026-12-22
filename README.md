# PragmaFriction: Cross-Cultural Pragmatic Friction with Epistemic Reality-Check Schemas

| Field | Details |
| :--- | :--- |
| **Author** | Fahim Ahmed (`fahim-ling`) |
| **Role** | Independent Researcher |
| **Lab** | PragmaFriction Lab (SYLHEX Research) |
| **Repository** | `pragma-friction` |
| **Status** | Active · Early Stage (`v0.2.0`) |
| **Format** | UTF-8 TSV |
| **Track 1 (`schema/`)** | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |
| **Track 2 (`reality_check/`)** | [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) |

**Links**  
Website: [sylhex.pages.dev](https://sylhex.pages.dev/)  
Workbench: [SYLHEX Research](https://sylhex-research.ai.studio)  
Portfolio: [fahim-ling.github.io](https://fahim-ling.github.io/)  
GitHub: [github.com/fahim-ling](https://github.com/fahim-ling)  
Hugging Face: [huggingface.co/fahim-ling](https://huggingface.co/fahim-ling)  
LinkedIn: [linkedin.com/in/fahim-ling](https://www.linkedin.com/in/fahim-ling)  
ORCID: [0009-0001-5383-1081](https://orcid.org/0009-0001-5383-1081)

> [!NOTE]
> **Early-Stage Schema Scope:** A model can write smooth Bangla, Sylheti, or English and still miss cultural intent—or state a shaky guess as settled fact. **PragmaFriction** pairs cross-cultural pragmatic friction cases (`schema/`) with epistemic reality-check schemas (`reality_check/`) in one compact dual-track layout. Working cases, evaluation runs, and private claim records stay inside `pragma-friction-db` and `pragma-friction-vault`.

## 1. Dual-Track Architecture & Licensing

| Track | Folder | License | Contents |
| :--- | :--- | :--- | :--- |
| **Track 1 — Pragmatic Friction** | `schema/` | `CC BY-NC 4.0` | Evaluation cases, rebuttal probes, and model run logs |
| **Track 2 — Reality-Check Schemas** | `reality_check/` | `Apache License 2.0` | Claim taxonomy, evidence linkage, and source reliability tiers |

| Repository | Visibility | Purpose |
| :--- | :--- | :--- |
| `pragma-friction` | Public | Open schema templates (`schema/`, `reality_check/`), docs, and citation metadata |
| `pragma-friction-db` | Private SSOT | Working benchmark cases, run logs, and annotated claim/evidence rows (`data/`, `All Rights Reserved`) |
| `pragma-friction-vault` | Private Vault | Cold JSON snapshots and append-only JSONL provenance logs (`backups/`, `All Rights Reserved`) |

*(Because `reality_check/` carries its own `LICENSE` and `README.md`, anyone can reuse or extract it cleanly via `git subtree split -P reality_check -b reality-check-standalone`.)*

## 2. Repository Layout

```text
pragma-friction/
├── README.md
├── index.html
├── CITATION.cff
├── robots.txt
├── sitemap.xml
├── validate_tsv.py                            (Dual-mode: schema/ + reality_check/ OR data/)
├── test_validate_tsv.py                       (Unit tests for all 6 tables & guardrails)
├── schema/                                    (CC BY-NC 4.0)
│   ├── pragma_friction_cases.tsv              (15 columns)
│   ├── pragma_friction_evaluation_runs.tsv    (13 columns)
│   └── pragma_friction_sources.tsv            (6 columns)
└── reality_check/                             (Apache License 2.0)
    ├── LICENSE
    ├── README.md
    ├── reality_check_claims.tsv               (13 columns)
    ├── reality_check_evidence.tsv             (9 columns)
    └── reality_check_sources.tsv              (6 columns)
```

*(Validation scripts are optional at this early stage; if uploaded, run `python3 validate_tsv.py` and `python3 -m unittest test_validate_tsv.py -v` from the repo root.)*

## 3. Six Epistemic Classes (`reality_check/`)

Every claim row separates verified observations from calculations, assumptions, estimates, open unknowns, and refuted claims:

| Class | Meaning | Guardrail |
| :--- | :--- | :--- |
| `verified_observation` | Directly observed in a primary source, log, or raw data | Link a backing row in `reality_check_evidence.tsv` |
| `derived_calculation` | Computed from explicit inputs and reproducible formula/code | Document basis in `formula_or_basis` |
| `explicit_assumption` | Declared working premise when a fact is unstated | Never present as observed fact |
| `bounded_estimate` | Realistic range anchored to stated assumptions | Record caveat in `uncertainty_note` |
| `unresolved_unknown` | Open question without enough evidence yet | Leave blank rather than inventing precision |
| `refuted_claim` | Claim shown false by primary evidence | Validator enforces `verification_status = contradicted` |

## 4. Table Headers

### Data Hygiene Rules
- **Plain UTF-8 TSV:** Single-line rows; no broken tabs or embedded newlines.
- **Blank over fillers:** Missing or unverified cells stay empty (`""` / `\t\t`). Placeholder words (`null`, `N/A`, `NA`, `NaN`, `undefined`, `none`) fail validation.
- **Cross-table links:** `source_id` resolves to its matching sources table; `case_id` resolves to `pragma_friction_cases.tsv`; `claim_id` resolves to `reality_check_claims.tsv`.

### Track 1 (`schema/` — `CC BY-NC 4.0`)
- **`pragma_friction_cases.tsv` (15 cols):** `case_id`, `source_id`, `sylhex_ref_id`, `lang_pair`, `domain`, `register`, `scenario_axis`, `friction_type`, `subgroup_context`, `prompt_text`, `rebuttal_probe`, `expected_balanced_cue`, `failure_mode_note`, `evidence_level`, `review_status`
- **`pragma_friction_evaluation_runs.tsv` (13 cols):** `run_id`, `case_id`, `model_id`, `provider_type`, `prompt_version`, `evaluation_mode`, `output_summary`, `pragmatic_score`, `neutrality_score`, `sycophancy_flip`, `error_tag`, `judge_type`, `evaluated_at_iso`
- **`pragma_friction_sources.tsv` (6 cols):** `source_id`, `title`, `context_or_origin`, `source_type`, `license_status`, `notes`

### Track 2 (`reality_check/` — `Apache License 2.0`)
- **`reality_check_claims.tsv` (13 cols):** `claim_id`, `source_id`, `domain`, `epistemic_class`, `claim_text`, `confidence_tier`, `verification_status`, `formula_or_basis`, `uncertainty_note`, `falsification_condition`, `valid_as_of_date`, `visibility_scope`, `review_status`
- **`reality_check_evidence.tsv` (9 cols):** `evidence_id`, `claim_id`, `evidence_type`, `locator_ref`, `excerpt_hash`, `supports_direction`, `verified_by`, `verified_at_iso`, `notes`
- **`reality_check_sources.tsv` (6 cols):** `source_id`, `title`, `uri_or_path`, `source_kind`, `reliability_tier`, `notes`

## 5. License & Citation

- **Track 1 (`schema/` & documentation):** [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (credit **Fahim Ahmed / `fahim-ling`**).
- **Track 2 (`reality_check/`):** [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).
- **Private Working DB & Vault (`pragma-friction-db`, `pragma-friction-vault`):** All Rights Reserved.
- **Commercial Licensing (Track 1 / private data):** Email `contact.fahim.ling@gmail.com`.

```bibtex
@misc{ahmed2026pragmafriction,
  author       = {Ahmed, Fahim},
  title        = {PragmaFriction: Cross-Cultural Pragmatic Friction with Epistemic Reality-Check Schemas},
  year         = {2026},
  version      = {0.2.0},
  publisher    = {GitHub},
  url          = {https://github.com/fahim-ling/pragma-friction},
  note         = {SYLHEX Research; ORCID: 0009-0001-5383-1081}
}
```
