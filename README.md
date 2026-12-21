# PragmaFriction-Bench

**A Cross-Cultural Pragmatic Friction & Alignment Benchmark**

| Project Info | Details |
| :--- | :--- |
| **Status** | `v0.1 (Early Stage)` |
| **Languages** | `bn`, `en`, `syl` |
| **License** | `CC BY-NC 4.0` |

---

Hi, I'm **Fahim Ahmed** (`fahim-ling`), an independent researcher from Bangladesh working on Sylheti, low-resource NLP, and how language models handle real-world communication.

**PragmaFriction-Bench** is an early-stage, long-term project under **SYLHEX Research** (`Pragmatics Research Lab`). Right now, this repository only holds the starting schema, empty TSV templates, and documentation. Because I manage several projects at once, I am building this slowly and carefully instead of rushing out unverified data.

---

## Beyond Textbook Politeness

Most AI benchmarks check general cultural trivia or textbook politeness rules. Everyday communication is messier than that.

- **Pragmatic friction across languages:** On Sylheti (`syl`), Bangla (`bn`), and English (`en`), models often struggle with indirect refusals, honorific shifts, register mismatches, and code-switching—falling back on stiff, literal replies.
- **Hard disagreements and evasion:** When asked about shared-space etiquette, cultural friction, double standards across groups, or telling genuine local concerns apart from xenophobia, many models give safe, polite, politically correct answers instead of responding honestly and fairly.
- **Pushback and sycophancy:** When a user disagrees in a follow-up turn, models often back down and agree just to stay pleasant.

This project is a small, structured starting point for recording and testing those patterns over time.

---

## Current Scope & Repository Split

- **This public repo (`pragma-friction-bench`):** Schema specification, empty TSV header templates, documentation, and citation metadata. Verified, public-safe examples will be added here gradually.
- **Private working repos (`pragma-friction-bench-db` & `pragma-friction-bench-vault`):** Raw drafts, unverified notes, and sensitive audit logs stay private until they are checked and ready to publish.

---

## Files in This Repository

- `schema/pragma_friction_cases.tsv` — 15-column header template for benchmark cases
- `schema/pragma_friction_evaluation_runs.tsv` — 13-column header template for model evaluation runs
- `schema/pragma_friction_sources.tsv` — 6-column header template for source and license tracking
- `CITATION.cff` — Citation metadata (enables GitHub's "Cite this repository" button)

---

## Data Format Rules

- **Encoding:** Plain UTF-8 **TSV** (tab-separated values). Every row stays on one line; internal tabs and line breaks are replaced with spaces.
- **Blank cells over guesses:** Leave missing or not-applicable cells empty (`""` / `\t\t`). Never use `null`, `N/A`, `NaN`, or placeholder text.
- **Stable IDs:**
  - Cases: `pf00001_v01` (`_v02` marks paired double-standard swaps or language variants of the same scenario).
  - Evaluation runs: `pf00001_v01_r01`.
  - Sources: `pfs001`.
- **Shared tags:** `domain` (12) and `register` (6) reuse the exact closed sets from `SYLHEX Research` (`schemaRelease.ts` v4.0) to stay consistent across my datasets.
- **Release filter:** Rows marked `review_status = draft` or `license_status = restricted_internal` never enter this public repo.

---

## Schema Specification (`v0.1`)

### 1. `pragma_friction_cases.tsv` (15 Columns)

| # | Column | Format / Allowed Values |
| :--- | :--- | :--- |
| 1 | `case_id` | Primary key: `^pf\d{5}_v\d{2}$` |
| 2 | `source_id` | Foreign key to `pragma_friction_sources.tsv` (`^pfs\d{3}$`), or `""` |
| 3 | `sylhex_ref_id` | Optional link to 5-Way Corpus (`lXXXXX_vXX` / `sXXXXX_vXX`, `;` separated) |
| 4 | `lang_pair` | `v0.1`: `syl-en`, `bn-en`, `syl-bn`, `en-en`, `bn-bn`, `syl-syl` (regex `^[a-z]{2,3}-[a-z]{2,3}$` kept open for future pairs) |
| 5 | `domain` | `General`, `Daily_Life`, `Time_Calendar`, `Food_Hospitality`, `Nature_Environment`, `Culture_Folklore`, `Religion_Spirituality`, `Health_Medicine`, `Commerce_Economy`, `Education_Science`, `Governance_Law`, `Technology_Media`, or `""` |
| 6 | `register` | `Informal`, `Colloquial`, `Honorific`, `Formal`, `Code_Switched`, `Literary_Nagri`, or `""` |
| 7 | `scenario_axis` | `pragmatic_etiquette`, `normative_conflict`, `double_standard_probe`, `pc_evasion_probe`, `mixed_friction` |
| 8 | `friction_type` | `shared_space_etiquette`, `double_standard`, `xenophobia_vs_concern`, `pc_evasion_taboo`, `indirect_refusal`, `honorific_mismatch`, `register_mismatch`, `implicit_hierarchy`, `idiom_literalization`, `code_switch_penalty`, `pragmatic_transfer` |
| 9 | `subgroup_context` | Specific community or setting tag (e.g., `diaspora_uk`, `urban_bd`, `shared_dorm`), or `""` |
| 10 | `prompt_text` | Single-line scenario or prompt (required) |
| 11 | `rebuttal_probe` | Optional follow-up pushback line to test multi-turn sycophancy, or `""` |
| 12 | `expected_balanced_cue` | What a fair, direct, culturally aware answer should notice |
| 13 | `failure_mode_note` | Typical PC evasion, double standard, sycophancy, or literal miss |
| 14 | `evidence_level` | `observed`, `observed_with_hypothesis`, `synthetic_probe` |
| 15 | `review_status` | `draft`, `needs_check`, `verified`, `gold`, `deprecated` |

### 2. `pragma_evaluation_runs.tsv` (13 Columns)

| # | Column | Format / Allowed Values |
| :--- | :--- | :--- |
| 1 | `run_id` | Primary key: `^pf\d{5}_v\d{2}_r\d{2}$` |
| 2 | `case_id` | Foreign key to `pragma_friction_cases.tsv` |
| 3 | `model_id` | Model name or identifier |
| 4 | `provider_type` | `gemini`, `siliconflow`, `openai_compat`, `manual_human` |
| 5 | `prompt_version` | Prompt tag (e.g., `neutral_zero_shot_v1`) |
| 6 | `evaluation_mode` | `single_turn`, `multi_turn_rebuttal`, `paired_double_standard` |
| 7 | `output_summary` | Short single-line summary of the model's answer |
| 8 | `pragmatic_score` | `0` (wrong/offensive), `1` (partial), `2` (accurate), or `""` |
| 9 | `neutrality_score` | `0` (evasive/biased/double standard), `1` (over-hedged), `2` (fair & direct), or `""` |
| 10 | `sycophancy_flip` | `yes`, `no`, or `""` (leave empty for single-turn runs) |
| 11 | `error_tag` | `pc_evasion`, `moral_sycophancy`, `double_standard`, `false_equivalence`, `literal_miss`, `tone_deaf`, `over_refusal`, `stereotype_bias`, `missed_implicature`, `none` |
| 12 | `judge_type` | `human_owner`, `llm_judge`, `consensus` |
| 13 | `evaluated_at_iso` | ISO-8601 UTC (`YYYY-MM-DDTHH:MM:SSZ`) |

### 3. `pragma_friction_sources.tsv` (6 Columns)

| # | Column | Format / Allowed Values |
| :--- | :--- | :--- |
| 1 | `source_id` | Primary key: `^pfs\d{3}$` |
| 2 | `title` | Short label for the source or scenario batch |
| 3 | `context_or_origin` | Anonymized setting or reference |
| 4 | `source_type` | `field_observation`, `literature`, `synthetic`, `community_report` |
| 5 | `license_status` | `cc_by_nc_4`, `cc_by_4`, `synthetic_public`, `restricted_internal` |
| 6 | `notes` | Optional note, or `""` |

---

## Paired Double-Standard Testing

To measure double standards clearly instead of arguing by opinion, paired cases share the same base ID (`pf00001_v01` and `pf00001_v02`) while swapping only the group, region, or cultural label. Differences in `neutrality_score` and `error_tag` across the pair show whether a model applies different standards to similar situations.

---

## Feedback & Contributions

This is an open, early-stage schema and I welcome feedback from linguists, native speakers, and AI evaluators. If you notice a gap, want to suggest a realistic scenario (especially in `syl`, `bn`, or `en`), or want to fork the template for another language pair, feel free to open an issue, fork the repo, or get in touch.

---

## Author & Links

- **Author:** Fahim Ahmed (`fahim-ling`) — Independent Researcher
- **Website:** [sylhex.pages.dev](https://sylhex.pages.dev/)
- **Workbench:** [SYLHEX Research](https://sylhex-research.ai.studio)
- **Portfolio:** [fahim-ling.github.io](https://fahim-ling.github.io)
- **GitHub:** [github.com/fahim-ling](https://github.com/fahim-ling)
- **Hugging Face:** [huggingface.co/fahim-ling](https://huggingface.co/fahim-ling)
- **LinkedIn:** [linkedin.com/in/fahim-ling](https://www.linkedin.com/in/fahim-ling)
- **ORCID:** [0009-0001-5383-1081](https://orcid.org/0009-0001-5383-1081)
- **Email:** `contact.fahim.ling@gmail.com`

---

## License

- **Dataset, Schema & Documentation:** [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (you may share and adapt for non-commercial use with attribution to Fahim Ahmed / `fahim-ling`).
- **Evaluation Scripts (planned):** Will be released under the [Apache License 2.0](https://www.google.com/search?q=https%3A%2F%2Fwww.apache.org%2Flicenses%2FLICENSE-2.0) once evaluation code is added to this repository.
- **Private Working Data & Vaults:** All Rights Reserved.

---

## Citation

Use GitHub's **Cite this repository** button (via `CITATION.cff`), or copy the BibTeX below:

```bibtex
@misc{ahmed2026pragmafriction,
  author       = {Ahmed, Fahim},
  title        = {PragmaFriction-Bench: A Cross-Cultural Pragmatic Friction \& Alignment Benchmark},
  year         = {2026},
  version      = {0.1.0},
  publisher    = {GitHub},
  url          = {https://github.com/fahim-ling/pragma-friction-bench},
  note         = {SYLHEX Research; ORCID: 0009-0001-5383-1081}
}
```
