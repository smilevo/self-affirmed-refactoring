# Datasets and replication material

This folder holds the data, scripts, and supporting files behind the papers
listed in the [top-level README](../README.md). The tables below say what each
file is, which paper uses it, and (for CSV files) what the columns are.

Row counts exclude the header. File sizes are approximate.

> **Status:** this document was drafted from the file contents, their headers,
> and the links on each paper's page. Items marked **TODO(authors)** need
> confirmation or detail from the authors (how the data was collected,
> exactly what a label means, and so on).

## Quick index

| Paper | Files |
|---|---|
| IWoR 2019 | [Commit message sets](#iwor-2019--commit-message-sets) |
| ESEM 2019 | [Before/after commits, quality-attribute commits, metrics](#esem-2019--refactoring-and-design-metrics) |
| JSS 2021 | [SAR and quality-issue classification](#jss-2021--sar-classification) |
| ICSR 2020 / ISSE 2022 | [Reusability refactorings](#icsr-2020--isse-2022--reusability-refactorings) |
| ESWA 2021 | [Manual classification, projects, JUnit refactorings](#eswa-2021--classification-of-refactoring-documentation) |
| ASE Journal 2022 | [Refactoring-type prediction](#ase-journal-2022--refactoring-types) |
| SCP 2022 | [SATD datasets](#scp-2022--self-admitted-technical-debt) |
| CHI 2021 | [Accessibility reviews](#chi-2021--accessibility-reviews) |
| MSR 2022 / IST 2025 (Qt) / IST 2025 | [Code review studies](#code-review-studies-msr-2022-and-both-ist-papers) |
| ICSE 2023 | [PMD classroom study](#icse-2023--pmd-in-the-classroom) |
| (various) | [Top-level CSV files](#top-level-csv-files), [Examples and figures](#examples-and-figures) |
| (various) | [Notes on duplicates and data quirks](#notes-on-duplicates-and-data-quirks) |

Datasets for the MSR 2024 and CASCON 2025 ChatGPT studies are described on
their own pages ([`MSR24_index.html`](../MSR24_index.html),
[`GPT-refactoring/`](../GPT-refactoring/)); the CASCON page links the data
extracted from DevGPT as an external SQLite download. The MSR 2022 Mining
Challenge dataset is hosted externally; see
[`MSR22MC_index.html`](../MSR22MC_index.html).

---

## IWoR 2019 — commit message sets

Page: [`IWoR19_index.html`](../IWoR19_index.html). All files are CSV with two
columns, `CommitID` and `Commit Message`.

| File | Rows | Description |
|---|---:|---|
| `commit_with_refactor_keyword_update.csv` | 33,301 | Commits whose message contains the keyword "refactor" |
| `commit_without_keyword_refactor_update.csv` | 400,532 | Commits whose message does not contain the keyword "refactor" (about 44 MB) |
| `commit_InternalQA_update.csv` | 2,356 | Commits whose messages mention internal quality attributes |
| `commit_ExternalQA_update.csv` | 6,776 | Commits whose messages mention external quality attributes |
| `commit_CodeSmell_update.csv` | 471 | Commits whose messages mention code smells |

**How the sets were built.** The study used the Allamanis benchmark of GitHub
Java projects. Refactoring Miner identified 1,208,970 refactoring operations
across 3,795 projects. For pattern extraction, the authors searched commit
messages for `refactor*` (including forms such as "refactoring"), then manually
grouped semantically similar words and phrases and iteratively searched for
additional patterns without "refactor". They report reading 58,131 commit
messages and identifying 87 patterns. The first `refactor*` search returned
33,301 messages, which matches the "refactor" keyword CSV above. The paper does
not specify every implementation detail of the matching, such as case
sensitivity or token boundaries.

**Data quality note.** Some messages in these files were replaced by the
placeholder `#NAME?`, which looks like a spreadsheet formula error: 465 rows in
`commit_with_refactor_keyword_update.csv`, 89 in `commit_ExternalQA_update.csv`
and 6 in `commit_CodeSmell_update.csv`. The same placeholder appears in the
matching root-level files (see [Top-level CSV files](#top-level-csv-files)).

## ESEM 2019 — refactoring and design metrics

Page: [`ESEM19_index.html`](../ESEM19_index.html).

| File | Description |
|---|---|
| `Commit_Before_After_Refactorings.csv` (2,412 rows) | Columns: `AppURL`, `RefCommitID`, `PrevCommitID`, `isAfterRefacotring` (sic; `Yes`/`No`, 1,206 each). Pairs commits with their preceding commits for before/after metric comparison |
| `Commit_InternalQA_Filtered.sql` | MySQL dump (phpMyAdmin) with table `iqa(URL, CommitID, IQA)`: commits containing internal quality attributes |
| `Commits_InternalQA_Refactorings.sql` | MySQL dump with the same table layout: refactoring operations per commit |
| `Metrics_Values_IQA.xlsx` | One sheet per quality attribute and metric (for example `Coupling-CBO`, `Complexity-WMC`, `Inheritance-DIT`, `Size-LOC`), each with `Before Refactoring` and `After Refactoring` columns |
| `Script-dr.zip` | Scripts used in this study (`remaining_commits.py`, `remaining_refactoring_unique.py`, `remaining_code_entity_and_metric.py`, `remaining_vcs_systems_and_projects.py`). `dr` stands for "directory" |
| `StatisticalTest-dr.zip` | `StatisticalTest.csv` and Wilcoxon test material for this study. Identical to `StatisticalTest.zip` |

The metric values were computed with the [CK tool](https://github.com/mauricioaniche/ck)
by checking out the commits before and after each refactoring.

Related file in the repo root: [`commit_InternalQA_Refactorings.csv`](../commit_InternalQA_Refactorings.csv)
(4,850 rows; columns `AppURL`, `RefCommitID`, `Quality Attribute`,
`Refactoring`). Most common quality attributes: inheritance (1,587),
abstraction (1,334), coupling (554), complexity (524), size (328). Some rows
carry two attributes (for example `complexity & coupling`).

The two SQL files have the same schema and the same row data. After removing
the phpMyAdmin `Generation Time` line, their contents are byte-for-byte
identical. Their dump dates differ (`Commits_InternalQA_Refactorings.sql`:
April 11, 2019; `Commit_InternalQA_Filtered.sql`: June 14, 2019), and the ESEM
page describes them differently, but they hold the same dataset in this
snapshot.

## JSS 2021 — SAR classification

Page: [`JSS19_index.html`](../JSS19_index.html).

| File | Rows | Description |
|---|---:|---|
| `SARClassification.csv` | 1,823 | Columns `Commit message`, `Class`. Labels: `SAR` (912), `nonSAR` (911). Training data for two-class SAR classification |
| `QualityIssuesClassification.csv` | 1,044 | Columns `Commit message`, `Class`. Labels: `internal` (348), `external` (348), `code smell` (347), plus one row with an empty class |
| `SAR_Classification_WebService.xlsx` | about 360,000 | Output of the classifier web service: commit message, `Scored Labels`, `Scored Probabilities` (about 19 MB). A second sheet holds about 150,000 rows of issue text |
| `Quality_Issues_WebService.xlsx` | 364 | Classifier output for quality issues: commit message, scored probabilities per class, `Scored Labels` |

The two labeled files add up to 2,867 messages, which matches the number of
commit messages reported in the paper.

## ICSR 2020 / ISSE 2022 — reusability refactorings

Pages: [`ICSR20_index.html`](../ICSR20_index.html),
[`ISSE21_index.html`](../ISSE21_index.html).

| File | Description |
|---|---|
| `Project_CommitId.csv` (1,975 rows) | Project URL and commit ID. **No header row**: the first line is data |
| `MetricValues_Reusability.zip` (about 12 MB) | `AllDataBefore.csv` and `AllDataAfter.csv`: structural metric values (for example `AvgCyclomatic`, `CountClassCoupled`) per file before and after the refactoring commits. Metric names appear to follow the Understand tool's naming |
| `MetricGeneration_Reusability.zip` | Scripts to compute and align the metrics: `CommitAnalysisBenchmark.sh`, `equalize_before_and_after_csv_files.py`, `run.py` |

## ESWA 2021 — classification of refactoring documentation

Pages: [`ESWA20_index.html`](../ESWA20_index.html),
[`ESWA20_dataset.html`](../ESWA20_dataset.html) and the related ESWA20 pages.

| File | Rows | Description |
|---|---:|---|
| `ESWA20_manualclassification.csv` | 1,740 | Columns `Commit Message`, `Category`. Five balanced categories of 348 each: `functional`, `bugfix`, `code smell`, `external`, `internal` |
| `manualclassification.csv` | 1,740 | Byte-for-byte copy of the file above (see [duplicates](#notes-on-duplicates-and-data-quirks)) |
| `projectctt.csv` | 800 | Columns `Project Name`, `URL`: the 800 projects studied. `projectctt.xlsx` is a spreadsheet version |
| `JUnitTestFile.csv` | 28,705 | Columns `Name`, `CommitId`, `FileName`, `RefactoringType`: refactorings applied to JUnit test files (most common: Rename Method, Rename Variable, Extract Method) |
| `defaultNLPstopwords.txt` | n/a | Stop-word list used for text processing |

## ASE Journal 2022 — refactoring types

Page: [`ASE20_index.html`](../ASE20_index.html).

| File | Rows | Description |
|---|---:|---|
| `RefactoringTypes.csv` | 5,004 | Columns `Commit message`, `Class`. Six balanced classes of 834 each: `extract`, `move`, `inline`, `pull up`, `push down`, `rename` |
| `Refactoring_Types_WebService.xlsx` | 7 | Output of the refactoring-type prediction web service |
| `Inconsistency Types.zip` | 3 files | `Case1.xlsx` to `Case3.xlsx`: cases of inconsistency between commit message and code change |

## SCP 2022 — self-admitted technical debt

Page: [`SCP20_index.html`](../SCP20_index.html).

| File | Description |
|---|---|
| `SCP_large-scale-dataset.zip` (about 69 MB; about 475 MB unzipped) | `all-satd.sql`, `projects_results.sql`, `schema.sql`: the large-scale SATD dataset |
| `satd_dataset.sql` (about 33 MB) | MySQL dump of the `satd_master` database (the SATDBailiff dataset) |
| `satd_sample.xlsx` | Validation sample: sheets `SATD_CHANGED` and `SATD_REMOVED` with `Comment Before`, `Comment After`, `Project ID`, `Resolution Commit`, `Resolution` |
| `ExternalValidation.csv` (120 rows) | Columns `Original project`, `Forked project`, `Commits Identifying the issue`, `Commits fixing the issue` (header typo: "fixng") |
| `Maldonado Study Replication.zip` | `maldonado-replication.csv`, `.xlsx`, and `.zip`: replication of the Maldonado et al. SATD study |

## CHI 2021 — accessibility reviews

Page: [`CHI21_index.html`](../CHI21_index.html).

| File | Description |
|---|---|
| `Dataset_5326_deployed.csv` (5,326 rows) | Columns `desc_id`, `source_name`, `review_text`, `is_accessibility`. Manually labeled app reviews: `Accessibility Review` (2,663) and `Non-Accessibility Review` (2,663) |
| `Automating Detection of Accessibility Reviews [Predictive Exp.]-12_16_2020 18_11_58.xlsx` | Sample output of the detection web service (`review_text`, `Scored Labels`) |
| `CHI_webservice.py` | Python code for calling the web service |
| `CHI_Preview_Video.mp4` (about 7 MB) | Preview video |

## Code review studies (MSR 2022 and both IST papers)

Pages: [`refactoring-review/`](../refactoring-review/) (MSR 2022, OpenStack),
[`IST24_dataset.html`](../IST24_dataset.html) (IST 2025 (Qt), Qt),
[`IST25_index.html`](../IST25_index.html) (IST 2025, duplication-aware
refactoring).

| File | Used by | Description |
|---|---|---|
| `RQ1.xlsx` | IST 2025 (Qt) | Sheet `Metrics Definition` (code review metrics, for example number of reviewers, review comments, inline comments) and sheet `Statistical Difference` (comparison results). The MSR 2022 package has its own, different `RQ1.xlsx` in `refactoring-review/Data/` |
| `RQ2_RQ3.xlsx` | IST 2025 (Qt) | Word counts of terms in commit documentation, for the refactor branch versus the keyword "refactor" in non-refactor branches |
| `RQ4.xlsx` | IST 2025 (Qt) | List of 1,000 Qt code review URLs (`codereview.qt-project.org`) |
| `refactoring-review/Data/RQ2.csv` | MSR 2022 | Columns `index`, `id`, `url`, `Category`: 1,000 OpenStack reviews with their qualitative category labels |
| `Script.zip` | MSR 2022, IST 2025 (Qt), IST 2025 | (identical copy in `refactoring-review/Data/`) Python scripts and notebooks for mining repositories and code reviews (`code_review_miner.py`, `repository_miner.py`, analysis notebooks, `README.txt` with run instructions) |
| `StatisticalTest.zip` | IST 2025 | `StatisticalTest.csv` and Wilcoxon test material |
| `refactoring-review/Data/` | MSR 2022 | Also holds `Survey.pdf`, `Transcript.pdf`, the taxonomy PDFs, and figures |

The IST 2025 refactoring commits and metric values are hosted externally
(SQLite, linked from `IST25_index.html`).

## ICSE 2023 — PMD in the classroom

| File | Description |
|---|---|
| `PMD.pdf` | Study material linked from the main page |

## Top-level CSV files

These sit in the repository root, not in `Data/`.

| File | Rows | Description |
|---|---:|---|
| `commit_CodeSmell.csv` | 471 | Commit messages only (column `Commit message`); same rows, same order as `Data/commit_CodeSmell_update.csv` without the `CommitID` |
| `commit_ExternalQA.csv` | 6,776 | Same, matching `Data/commit_ExternalQA_update.csv` |
| `commit_InternalQA.csv` | 2,356 | Same, matching `Data/commit_InternalQA_update.csv` |
| `commit_with_refactor_keyword.csv` | 33,301 | Commit messages only. Same row count as the `_update` file; 454 messages are the placeholder `#NAME?` here versus 465 in the `_update` file, and otherwise the rows match in order |
| `commit_without_keyword_refactor.csv` | 397,184 | Commit messages only. A subset of the `_update` file (400,532 rows): every message here is also in the `_update` file, which has 3,348 additional rows, and the row order differs |
| `commit_InternalQA_Refactorings.csv` | 4,850 | See [ESEM 2019](#esem-2019--refactoring-and-design-metrics) |
| `pattern.csv` | 90 | Columns `id`, `value`. The textual patterns of refactoring keywords found in commit messages, organized as a hierarchy (for example `pattern.RefactoringMotivation-RelatedPattern.UseBetterName`); many rows carry a number that appears to be a pattern occurrence count (the paper ranks patterns by their occurrences in commit messages, but neither the paper nor the figure defines the exact counting unit; **TODO(authors):** confirm). [`pattern.PNG`](../pattern.PNG) shows the pattern tree |

The IWoR page links the `_update.csv` files, so those are the page-designated
versions. The root-level InternalQA, ExternalQA, and CodeSmell files contain the
same messages in the same order as their `_update` versions, without the commit
IDs. This document treats the `_update` files as the linked release and makes
no claim beyond that.

## Examples and figures

- `Data/1.html` to `Data/8.html`: example pages for the ISSE 2022 reusability
  categories (design patterns, duplicate code removal, API management,
  feature updates, bug fix, extract reusable component, test code management,
  visibility changes), linked from `ISSE21_Example.html`.
- `Data/CaseStudy_*.PNG`: screenshots for the case study pages
  (`CaseStudy1.html` to `CaseStudy5.html`).
- `Data/IST_extensionpackage.pdf`: extension package linked from
  [`index2.html`](../index2.html).
- `CommitDate.xlsx`: for each of the 800 projects, the latest commit date
  (author date) in its development history. Sheet 1 gives the difference in
  days to 2019-12-31; sheet 2 checks whether the date falls within
  2016-01-01 to 2019-12-31 (597 projects inside, 203 outside). The 800 project
  names match `projectctt.csv`, the ESWA 2021 project list, so ESWA 2021 is the
  likely associated paper, though the workbook is not linked from its page.

## Notes on duplicates and data quirks

- `Data/manualclassification.csv` and `Data/ESWA20_manualclassification.csv`
  are identical. The pages link the `ESWA20_` name.
- `Data/StatisticalTest.zip` and `Data/StatisticalTest-dr.zip` are identical
  files. `Script.zip` and `Script-dr.zip` are not.
- `Data/Commit_InternalQA_Filtered.sql` and
  `Data/Commits_InternalQA_Refactorings.sql` differ only in the phpMyAdmin
  dump timestamp; the data is identical.
- Several commit-message files contain the literal placeholder `#NAME?` in
  place of some messages (see [IWoR 2019](#iwor-2019--commit-message-sets)).
  Filter these out before text analysis.
- `Data/Project_CommitId.csv` has no header row.
- `Data/Commit_Before_After_Refactorings.csv` has a misspelled column
  (`isAfterRefacotring`) and a trailing space in `AppURL `. Keep this in mind
  when joining on column names.
- Some labeled files are class-balanced by construction (equal counts per
  class), so class proportions in them do not reflect real-world frequencies.
- Commit messages are taken from public open-source repositories and remain
  subject to those projects' own licenses. The datasets are released under
  [CC BY 4.0](../LICENSE-DATA.md).
